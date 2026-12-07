"""Exhaustive reference solver.

The variable cap is an engineering limit of this reference implementation.
Hitting the cap returns UNKNOWN. It is not a complexity lower bound.
"""

from __future__ import annotations

import time

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF, verify_assignment
from pnp_research.solvers.base import SolveResult

EXHAUSTIVE_VARIABLE_CAP = 20


def solve_exhaustive(cnf: CNF, *, timeout_s: float = 60.0) -> SolveResult:
    start = time.perf_counter()
    backend = "exhaustive"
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
    if cnf.num_vars > EXHAUSTIVE_VARIABLE_CAP:
        return SolveResult(
            Outcome.UNKNOWN,
            None,
            0,
            0,
            time.perf_counter() - start,
            backend,
            "none",
            f"refused: {cnf.num_vars} variables exceeds cap {EXHAUSTIVE_VARIABLE_CAP}",
        )
    deadline = start + timeout_s
    examined = 0
    total = 1 << cnf.num_vars
    for mask in range(total):
        if time.perf_counter() >= deadline:
            return SolveResult(
                Outcome.TIMEOUT,
                None,
                examined,
                examined,
                time.perf_counter() - start,
                backend,
                "none",
                "deadline reached before the search finished",
            )
        examined += 1
        assignment = {
            variable: bool(mask >> (variable - 1) & 1)
            for variable in range(1, cnf.num_vars + 1)
        }
        if verify_assignment(cnf, assignment):
            return SolveResult(
                Outcome.SAT,
                assignment,
                examined,
                examined,
                time.perf_counter() - start,
                backend,
                "none",
            ).with_independent_check(cnf)
    return SolveResult(
        Outcome.UNSAT,
        None,
        examined,
        examined,
        time.perf_counter() - start,
        backend,
        "exhaustive-enumeration",
        f"all {total} assignments were checked",
    )
