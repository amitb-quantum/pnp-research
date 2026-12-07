"""Horn-SAT by forward chaining.

A clause is Horn when it contains at most one positive literal. The solver
refuses every other clause. Running the same chaining steps on a non-Horn
formula is available only through ``require_horn=False`` so that the failure
can be observed; that mode is not a SAT algorithm.
"""

from __future__ import annotations

import time

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF, verify_assignment
from pnp_research.solvers.base import SolveResult


def is_horn_clause(clause: tuple[int, ...]) -> bool:
    return sum(1 for lit in clause if lit > 0) <= 1


def is_horn(cnf: CNF) -> bool:
    return all(is_horn_clause(clause) for clause in cnf.clauses)


def solve_horn(cnf: CNF, *, timeout_s: float = 60.0, require_horn: bool = True) -> SolveResult:
    start = time.perf_counter()
    backend = "horn-forward-chaining"
    if require_horn and not is_horn(cnf):
        return SolveResult(
            Outcome.ERROR,
            None,
            0,
            0,
            time.perf_counter() - start,
            backend,
            "none",
            "not a Horn formula: a clause has two or more positive literals",
        )
    if any(len(clause) == 0 for clause in cnf.clauses):
        return SolveResult(
            Outcome.UNSAT,
            None,
            0,
            1,
            time.perf_counter() - start,
            backend,
            "empty-clause",
            "a clause contains no literals",
        )

    forced: set[int] = set()
    operations = 0
    changed = True
    while changed:
        if time.perf_counter() - start > timeout_s:
            return SolveResult(
                Outcome.TIMEOUT,
                None,
                0,
                operations,
                time.perf_counter() - start,
                backend,
                "none",
                "deadline reached during forward chaining",
            )
        changed = False
        for clause in cnf.clauses:
            operations += 1
            positive = [lit for lit in clause if lit > 0]
            antecedents = [-lit for lit in clause if lit < 0]
            if any(variable not in forced for variable in antecedents):
                continue
            if positive:
                variable = positive[0]
                if variable not in forced:
                    forced.add(variable)
                    changed = True
            else:
                return SolveResult(
                    Outcome.UNSAT,
                    None,
                    1,
                    operations,
                    time.perf_counter() - start,
                    backend,
                    "horn-negative-clause",
                    "every literal of a negative clause was falsified",
                )

    assignment = {variable: variable in forced for variable in range(1, cnf.num_vars + 1)}
    if not verify_assignment(cnf, assignment):
        return SolveResult(
            Outcome.ERROR,
            assignment,
            1,
            operations,
            time.perf_counter() - start,
            backend,
            "none",
            "forward chaining produced an assignment that does not satisfy the formula",
        )
    return SolveResult(
        Outcome.SAT,
        assignment,
        1,
        operations,
        time.perf_counter() - start,
        backend,
        "none",
        "minimal model",
    ).with_independent_check(cnf)
