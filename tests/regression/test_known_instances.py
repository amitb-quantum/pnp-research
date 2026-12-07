"""Regression instances whose outcomes are fixed by direct inspection."""

from __future__ import annotations

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import parse_dimacs
from pnp_research.solvers.exhaustive import solve_exhaustive

UNSAT_DIMACS = """c propagation-resistant unsat
p cnf 2 4
1 2 0
-1 2 0
1 -2 0
-1 -2 0
"""


def test_saved_unsat_instance() -> None:
    result = solve_exhaustive(parse_dimacs(UNSAT_DIMACS))
    assert result.outcome is Outcome.UNSAT
    assert result.assignments_examined == 4
    assert result.unsat_evidence == "exhaustive-enumeration"
