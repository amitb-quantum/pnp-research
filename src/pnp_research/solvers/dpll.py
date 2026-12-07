"""Deterministic DPLL and propagation-only variants.

Propagation-only modes return UNKNOWN when the residual formula is not decided.
That outcome is not UNSAT.
"""

from __future__ import annotations

import time
from dataclasses import dataclass

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF
from pnp_research.solvers.base import SolveResult

MODE_FULL = "full"
MODE_BRANCH_ONLY = "branch_only"
MODE_UNIT_ONLY = "unit_only"
MODE_UNIT_AND_PURE = "unit_and_pure"
PROPAGATION_MODES = {MODE_UNIT_ONLY, MODE_UNIT_AND_PURE}


@dataclass
class _Stats:
    operations: int = 0
    examined: int = 0
    decisions: int = 0


def _simplify(clauses: list[tuple[int, ...]], lit: int) -> list[tuple[int, ...]] | None:
    kept: list[tuple[int, ...]] = []
    for clause in clauses:
        if lit in clause:
            continue
        if -lit in clause:
            reduced = tuple(other for other in clause if other != -lit)
            kept.append(reduced)
        else:
            kept.append(clause)
    return kept


def solve_dpll(
    cnf: CNF,
    *,
    timeout_s: float = 60.0,
    mode: str = MODE_FULL,
) -> SolveResult:
    start = time.perf_counter()
    deadline = start + timeout_s
    stats = _Stats()
    backend = f"dpll:{mode}"

    def timed_out() -> bool:
        return time.perf_counter() >= deadline

    def finish(outcome: Outcome, assignment: dict[int, bool] | None, evidence: str, detail: str) -> SolveResult:
        return SolveResult(
            outcome,
            assignment,
            stats.examined,
            stats.operations,
            time.perf_counter() - start,
            backend,
            evidence,
            detail,
        )

    def search(
        clauses: list[tuple[int, ...]],
        assignment: dict[int, bool],
    ) -> SolveResult | None:
        if timed_out():
            return finish(Outcome.TIMEOUT, None, "none", "deadline reached before the search finished")
        stats.operations += 1

        if mode != MODE_BRANCH_ONLY:
            changed = True
            while changed:
                if timed_out():
                    return finish(Outcome.TIMEOUT, None, "none", "deadline reached during propagation")
                changed = False
                unit: int | None = None
                for clause in clauses:
                    stats.operations += 1
                    if len(clause) == 0:
                        return None
                    if len(clause) == 1:
                        unit = clause[0]
                        break
                if unit is None and mode in {MODE_FULL, MODE_UNIT_AND_PURE}:
                    positive: set[int] = set()
                    negative: set[int] = set()
                    for clause in clauses:
                        for lit in clause:
                            (positive if lit > 0 else negative).add(abs(lit))
                    pure = [variable for variable in positive - negative] + [
                        -variable for variable in negative - positive
                    ]
                    if pure:
                        unit = pure[0]
                if unit is None:
                    break
                variable = abs(unit)
                value = unit > 0
                if variable in assignment and assignment[variable] != value:
                    return None
                assignment = dict(assignment)
                assignment[variable] = value
                simplified = _simplify(clauses, unit)
                if simplified is None:
                    return None
                clauses = simplified
                changed = True
        else:
            for clause in clauses:
                stats.operations += 1
                if len(clause) == 0:
                    return None

        if mode != MODE_BRANCH_ONLY and not clauses:
            stats.examined += 1
            full = {variable: assignment.get(variable, False) for variable in range(1, cnf.num_vars + 1)}
            return finish(Outcome.SAT, full, "none", "propagation removed every clause")

        undecided = {
            abs(lit)
            for clause in clauses
            for lit in clause
            if abs(lit) not in assignment
        }
        if not undecided:
            stats.examined += 1
            full = {variable: assignment.get(variable, False) for variable in range(1, cnf.num_vars + 1)}
            from pnp_research.constraints.cnf import verify_assignment

            if verify_assignment(cnf, full):
                return finish(Outcome.SAT, full, "none", "leaf assignment satisfied the original formula")
            return None

        if mode in PROPAGATION_MODES:
            return finish(
                Outcome.UNKNOWN,
                None,
                "none",
                "unit propagation and pure-literal elimination did not decide the formula",
            )

        variable = min(undecided)
        stats.decisions += 1
        for value in (True, False):
            lit = variable if value else -variable
            trial = dict(assignment)
            trial[variable] = value
            if mode == MODE_BRANCH_ONLY:
                child = search(clauses, trial)
            else:
                simplified = _simplify(clauses, lit)
                if simplified is None:
                    child = None
                else:
                    child = search(simplified, trial)
            if child is not None:
                return child
        return None

    if any(len(clause) == 0 for clause in cnf.clauses):
        return finish(Outcome.UNSAT, None, "empty-clause", "a clause contains no literals")

    found = search(list(cnf.clauses), {})
    if found is None:
        evidence = "propagation" if mode in PROPAGATION_MODES else "dpll-search-tree"
        return finish(Outcome.UNSAT, None, evidence, f"decisions={stats.decisions}")
    if found.outcome is Outcome.SAT:
        return found.with_independent_check(cnf)
    return found
