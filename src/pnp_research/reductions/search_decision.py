"""Search-to-decision reduction for SAT.

If a complete decision procedure for CNF-SAT is supplied, the witness can be
recovered with one call per variable. The reduction is polynomial in the
number of calls. It does not, by itself, put the search problem in P: each
call costs whatever the supplied decision procedure costs.
"""

from __future__ import annotations

from collections.abc import Callable

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF, verify_assignment
from pnp_research.solvers.base import SolveResult


def with_unit(cnf: CNF, literal: int) -> CNF:
    return CNF(cnf.num_vars, cnf.clauses + ((literal,),))


def search_via_decision(
    cnf: CNF,
    decide: Callable[[CNF], SolveResult],
) -> tuple[SolveResult, int]:
    calls = 0

    def ask(formula: CNF) -> SolveResult:
        nonlocal calls
        calls += 1
        return decide(formula)

    initial = ask(cnf)
    if initial.outcome is not Outcome.SAT:
        return initial, calls
    current = cnf
    assignment: dict[int, bool] = {}
    for variable in range(1, cnf.num_vars + 1):
        positive = ask(with_unit(current, variable))
        if positive.outcome is Outcome.SAT:
            assignment[variable] = True
            current = with_unit(current, variable)
            continue
        if positive.outcome is not Outcome.UNSAT:
            return positive, calls
        assignment[variable] = False
        current = with_unit(current, -variable)
    if not verify_assignment(cnf, assignment):
        failed = SolveResult(
            Outcome.ERROR,
            assignment,
            calls,
            calls,
            0.0,
            "search-via-decision",
            "none",
            "decision oracle produced an assignment that fails verification",
        )
        return failed, calls
    return (
        SolveResult(
            Outcome.SAT,
            assignment,
            calls,
            calls,
            0.0,
            "search-via-decision",
            "none",
            f"recovered by {calls} decision calls",
        ),
        calls,
    )
