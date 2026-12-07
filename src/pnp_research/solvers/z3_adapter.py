"""Z3 SMT adapter for CNF.

A Z3 unknown result, including a timeout, stays UNKNOWN. It is not UNSAT.
An unsat result is solver-reported and is not a proof certificate.
"""

from __future__ import annotations

import time

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF
from pnp_research.solvers.base import SolveResult


def solve_z3(cnf: CNF, *, timeout_s: float = 60.0) -> SolveResult:
    start = time.perf_counter()
    backend = "z3"
    try:
        from z3 import Bool, BoolVal, Not, Or, Solver, is_true, sat, unsat
    except Exception as exc:
        return SolveResult(Outcome.ERROR, None, 0, 0, time.perf_counter() - start, backend, "none", str(exc))

    solver = Solver()
    solver.set("timeout", max(1, int(timeout_s * 1000)))
    variables = {index: Bool(f"x{index}") for index in range(1, cnf.num_vars + 1)}
    for clause in cnf.clauses:
        if not clause:
            solver.add(BoolVal(False))
            continue
        terms = []
        for lit in clause:
            term = variables[abs(lit)]
            terms.append(term if lit > 0 else Not(term))
        solver.add(Or(terms) if len(terms) > 1 else terms[0])
    status = solver.check()
    seconds = time.perf_counter() - start
    if status == sat:
        model = solver.model()
        assignment = {
            index: is_true(model.eval(variable, model_completion=True))
            for index, variable in variables.items()
        }
        return SolveResult(
            Outcome.SAT,
            assignment,
            1,
            cnf.num_clauses,
            seconds,
            backend,
            "none",
        ).with_independent_check(cnf)
    if status == unsat:
        return SolveResult(
            Outcome.UNSAT,
            None,
            1,
            cnf.num_clauses,
            seconds,
            backend,
            "solver-reported-unsat",
            "Z3 reported unsatisfiable. This is a cross-check, not an independently checked proof.",
        )
    return SolveResult(
        Outcome.UNKNOWN,
        None,
        0,
        cnf.num_clauses,
        seconds,
        backend,
        "none",
        f"Z3 returned {status}",
    )
