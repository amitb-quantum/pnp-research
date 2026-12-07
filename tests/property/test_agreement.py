"""Property checks against exhaustive search on tiny formulas."""

from __future__ import annotations

from hypothesis import given, settings
from hypothesis import strategies as st

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF, parse_dimacs, to_dimacs, verify_assignment
from pnp_research.solvers.dpll import solve_dpll
from pnp_research.solvers.exhaustive import solve_exhaustive


def _formulas():
    return st.integers(min_value=0, max_value=5).flatmap(
        lambda num_vars: st.lists(
            st.lists(
                st.integers(min_value=-num_vars, max_value=num_vars).filter(lambda lit: lit != 0),
                min_size=0,
                max_size=3,
            ),
            min_size=0,
            max_size=8,
        ).map(lambda clauses: CNF(num_vars, tuple(tuple(clause) for clause in clauses)))
    )


@settings(max_examples=40, deadline=None)
@given(_formulas())
def test_dpll_agrees_with_exhaustive(cnf: CNF) -> None:
    exhaustive = solve_exhaustive(cnf)
    dpll = solve_dpll(cnf)
    assert dpll.outcome is exhaustive.outcome
    if dpll.outcome is Outcome.SAT:
        assert dpll.assignment is not None
        assert verify_assignment(cnf, dpll.assignment)


@settings(max_examples=20, deadline=None)
@given(_formulas())
def test_dimacs_roundtrip(cnf: CNF) -> None:
    assert parse_dimacs(to_dimacs(cnf)) == cnf
