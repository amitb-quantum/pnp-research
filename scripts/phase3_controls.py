"""Elementary Phase 3 controls.

These checks restate known facts on formulas small enough to enumerate.
They are not a backdoor solver and not a complexity result.
"""

from __future__ import annotations

import json
from pathlib import Path

from pnp_research.constraints.cnf import CNF, verify_assignment
from pnp_research.solvers.dpll import MODE_UNIT_AND_PURE, solve_dpll
from pnp_research.solvers.exhaustive import solve_exhaustive
from pnp_research.solvers.horn import is_horn, solve_horn
from pnp_research.solvers.two_sat import solve_two_sat


def formula(num_vars: int, clauses: list[tuple[int, ...]]) -> CNF:
    return CNF(num_vars, tuple(clauses))


def restrict(cnf: CNF, literal: int) -> CNF:
    kept: list[tuple[int, ...]] = []
    for clause in cnf.clauses:
        if literal in clause:
            continue
        if -literal in clause:
            kept.append(tuple(other for other in clause if other != -literal))
        else:
            kept.append(clause)
    return CNF(cnf.num_vars, tuple(kept))


def propagation_snapshot(cnf: CNF) -> dict[str, object]:
    units = [clause[0] for clause in cnf.clauses if len(clause) == 1]
    positive: set[int] = set()
    negative: set[int] = set()
    for clause in cnf.clauses:
        for lit in clause:
            (positive if lit > 0 else negative).add(abs(lit))
    pure = sorted(positive - negative) + [-variable for variable in sorted(negative - positive)]
    result = solve_dpll(cnf, mode=MODE_UNIT_AND_PURE, timeout_s=10.0)
    return {
        "unit_literals": units,
        "pure_literals": pure,
        "propagation_outcome": result.outcome.value,
        "propagation_operations": result.operations,
    }


def solver_row(cnf: CNF) -> dict[str, object]:
    exhaustive = solve_exhaustive(cnf, timeout_s=10.0)
    two = solve_two_sat(cnf, timeout_s=10.0)
    horn = solve_horn(cnf, timeout_s=10.0)
    row = {
        "num_vars": cnf.num_vars,
        "num_clauses": cnf.num_clauses,
        "clauses": [list(clause) for clause in cnf.clauses],
        "is_2cnf": all(len(clause) <= 2 for clause in cnf.clauses),
        "is_horn": is_horn(cnf),
        "exhaustive": exhaustive.outcome.value,
        "exhaustive_examined": exhaustive.assignments_examined,
        "two_sat": two.outcome.value,
        "two_sat_operations": two.operations,
        "horn_guard": horn.outcome.value,
        **propagation_snapshot(cnf),
    }
    if exhaustive.assignment is not None:
        row["exhaustive_verified"] = verify_assignment(cnf, exhaustive.assignment)
    return row


def evaluate_backdoor(cnf: CNF, backdoor: list[int]) -> dict[str, object]:
    branches = []
    satisfying: dict[int, bool] | None = None
    for mask in range(1 << len(backdoor)):
        residual = cnf
        assignment = {variable: False for variable in range(1, cnf.num_vars + 1)}
        for bit, variable in enumerate(backdoor):
            value = bool(mask & (1 << bit))
            assignment[variable] = value
            residual = restrict(residual, variable if value else -variable)
        two = solve_two_sat(residual, timeout_s=10.0)
        branch = {
            "assignment_on_backdoor": {str(variable): assignment[variable] for variable in backdoor},
            "residual_is_2cnf": all(len(clause) <= 2 for clause in residual.clauses),
            "residual_is_horn": is_horn(residual),
            "residual_clauses": [list(clause) for clause in residual.clauses],
            "two_sat": two.outcome.value,
            "two_sat_operations": two.operations,
        }
        if two.outcome.value == "SAT" and two.assignment is not None:
            combined = dict(two.assignment)
            for variable in backdoor:
                combined[variable] = assignment[variable]
            branch["reconstructed"] = {str(variable): value for variable, value in sorted(combined.items())}
            branch["reconstructed_verified"] = verify_assignment(cnf, combined)
            if branch["reconstructed_verified"]:
                satisfying = combined
        branches.append(branch)
    outcomes = {branch["two_sat"] for branch in branches}
    if outcomes == {"UNSAT"}:
        decision = "UNSAT"
    elif "SAT" in outcomes and satisfying is not None:
        decision = "SAT"
    else:
        decision = "NOT_DECIDED_BY_THESE_BRANCHES"
    return {
        "backdoor": backdoor,
        "branch_count": len(branches),
        "decision": decision,
        "branches": branches,
    }


def deletion_search(clauses: list[tuple[int, ...]], k: int, stats: dict[str, int]) -> list[int] | None:
    stats["nodes"] += 1
    if all(len(clause) <= 2 for clause in clauses):
        return []
    if k == 0:
        return None
    long_clause = next(clause for clause in clauses if len(clause) >= 3)
    for literal in long_clause[:3]:
        stats["variable_trials"] += 1
        variable = abs(literal)
        reduced = [tuple(item for item in clause if abs(item) != variable) for clause in clauses]
        found = deletion_search(reduced, k - 1, stats)
        if found is not None:
            return [variable, *found]
    return None


def main() -> None:
    signs = (-1, 1)
    all_eight = [
        (a * 1, b * 2, c * 3)
        for a in signs
        for b in signs
        for c in signs
    ]
    removed = [clause for clause in all_eight if clause != (1, 2, 3)]
    controls = {
        "h002_unsat_already_2cnf": formula(
            2, [(1, 2), (-1, 2), (1, -2), (-1, -2)]
        ),
        "h002_sat_already_2cnf": formula(2, [(1, 2), (-1, 2), (1, -2)]),
        "all_eight_signed_3clauses": formula(3, all_eight),
        "seven_clauses_drop_positive": formula(3, removed),
    }
    payload: dict[str, object] = {
        "purpose": "elementary controls for Phase 3; not a new algorithm",
        "formulas": {name: solver_row(cnf) for name, cnf in controls.items()},
        "supplied_backdoor_x_on_eight": evaluate_backdoor(controls["all_eight_signed_3clauses"], [1]),
        "supplied_backdoor_x_on_seven": evaluate_backdoor(controls["seven_clauses_drop_positive"], [1]),
    }
    for name in ("all_eight_signed_3clauses", "seven_clauses_drop_positive"):
        stats = {"nodes": 0, "variable_trials": 0}
        clauses = [tuple(clause) for clause in controls[name].clauses]
        found = deletion_search(clauses, k=1, stats=stats)
        payload[f"deletion_search_k1_{name}"] = {"found": found, **stats}

    out = Path(__file__).resolve().parents[1] / "results" / "raw" / "phase3_controls.json"
    out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
