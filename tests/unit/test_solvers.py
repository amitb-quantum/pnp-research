"""Unit tests for formula representation and reference solvers."""

from __future__ import annotations

import pytest

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF, DimacsError, parse_dimacs, to_dimacs, verify_assignment
from pnp_research.generators import (
    contradictory_pair,
    planted_k_sat,
    propagation_resistant_sat,
    propagation_resistant_unsat,
    random_horn,
    random_k_sat,
    random_two_sat,
)
from pnp_research.reductions.search_decision import search_via_decision
from pnp_research.reductions.three_cnf import project_assignment, split_to_3cnf
from pnp_research.solvers.dpll import MODE_UNIT_AND_PURE, solve_dpll
from pnp_research.solvers.exhaustive import solve_exhaustive
from pnp_research.solvers.horn import solve_horn
from pnp_research.solvers.two_sat import solve_two_sat


def test_empty_formula_is_satisfiable() -> None:
    cnf = CNF(0, ())
    result = solve_exhaustive(cnf)
    assert result.outcome is Outcome.SAT
    assert result.assignment == {}
    assert verify_assignment(cnf, {})


def test_empty_clause_is_unsatisfiable() -> None:
    cnf = CNF(1, ((),))
    result = solve_exhaustive(cnf)
    assert result.outcome is Outcome.UNSAT
    assert result.unsat_evidence == "empty-clause"
    assert verify_assignment(cnf, {1: True}) is False


def test_partial_assignment_is_rejected() -> None:
    cnf = CNF(2, ((1, 2),))
    assert verify_assignment(cnf, {1: True}) is False


def test_dimacs_roundtrip_and_malformed_inputs() -> None:
    cnf = CNF(3, ((1, -2, 3), (-1,)))
    assert parse_dimacs(to_dimacs(cnf)) == cnf
    with pytest.raises(DimacsError):
        parse_dimacs("this is not dimacs")
    with pytest.raises(DimacsError):
        parse_dimacs("p cnf 1 1\n1 2 0\n")
    with pytest.raises(DimacsError):
        parse_dimacs("p cnf 1 1\n1\n")


def test_contradictory_units() -> None:
    result = solve_exhaustive(contradictory_pair())
    assert result.outcome is Outcome.UNSAT
    assert result.assignments_examined == 2


def test_planted_witness_is_independently_valid() -> None:
    cnf, hidden = planted_k_sat(8, 20, 3, seed=4)
    assert verify_assignment(cnf, hidden)
    result = solve_exhaustive(cnf)
    assert result.outcome is Outcome.SAT
    assert result.assignment is not None
    assert verify_assignment(cnf, result.assignment)


def test_dpll_and_exhaustive_agree_on_small_random_instances() -> None:
    for seed in range(12):
        cnf = random_k_sat(6, 18, 3, seed)
        exhaustive = solve_exhaustive(cnf)
        dpll = solve_dpll(cnf)
        assert dpll.outcome is exhaustive.outcome
        if exhaustive.outcome is Outcome.SAT:
            assert dpll.assignment is not None
            assert verify_assignment(cnf, dpll.assignment)


def test_timeout_is_not_unsat() -> None:
    cnf = random_k_sat(8, 20, 3, seed=1)
    result = solve_exhaustive(cnf, timeout_s=0)
    assert result.outcome is Outcome.TIMEOUT
    assert result.outcome is not Outcome.UNSAT


def test_exhaustive_cap_is_unknown_not_unsat() -> None:
    cnf = CNF(21, ((1, 2, 3),))
    result = solve_exhaustive(cnf)
    assert result.outcome is Outcome.UNKNOWN


def test_propagation_does_not_decide_branching_instances() -> None:
    unsat = solve_dpll(propagation_resistant_unsat(), mode=MODE_UNIT_AND_PURE)
    sat = solve_dpll(propagation_resistant_sat(), mode=MODE_UNIT_AND_PURE)
    assert unsat.outcome is Outcome.UNKNOWN
    assert sat.outcome is Outcome.UNKNOWN
    assert solve_exhaustive(propagation_resistant_unsat()).outcome is Outcome.UNSAT
    assert solve_exhaustive(propagation_resistant_sat()).outcome is Outcome.SAT


def test_two_sat_matches_exhaustive() -> None:
    for seed in range(20):
        cnf = random_two_sat(8, 20, seed)
        exhaustive = solve_exhaustive(cnf)
        restricted = solve_two_sat(cnf)
        assert restricted.outcome is exhaustive.outcome
        if restricted.outcome is Outcome.SAT:
            assert restricted.assignment is not None
            assert verify_assignment(cnf, restricted.assignment)


def test_two_sat_rejects_a_ternary_clause() -> None:
    result = solve_two_sat(CNF(3, ((1, 2, 3),)))
    assert result.outcome is Outcome.ERROR


def test_horn_matches_exhaustive_and_rejects_non_horn() -> None:
    for seed in range(20):
        cnf = random_horn(8, 20, seed)
        exhaustive = solve_exhaustive(cnf)
        restricted = solve_horn(cnf)
        assert restricted.outcome is exhaustive.outcome
        if restricted.outcome is Outcome.SAT:
            assert restricted.assignment is not None
            assert verify_assignment(cnf, restricted.assignment)
    non_horn = CNF(2, ((1, 2), (-1,)))
    assert solve_exhaustive(non_horn).outcome is Outcome.SAT
    assert solve_horn(non_horn).outcome is Outcome.ERROR
    unguarded = solve_horn(non_horn, require_horn=False)
    assert unguarded.outcome is Outcome.UNSAT


def test_three_cnf_split_preserves_satisfiability() -> None:
    cnf = CNF(4, ((1, 2, 3, -4), (-1, -2, 3, 4)))
    reduced = split_to_3cnf(cnf)
    assert all(len(clause) <= 3 for clause in reduced.clauses)
    original = solve_exhaustive(cnf)
    image = solve_exhaustive(reduced)
    assert original.outcome is image.outcome
    if image.outcome is Outcome.SAT:
        assert image.assignment is not None
        projected = project_assignment(cnf, image.assignment)
        assert verify_assignment(cnf, projected)


def test_search_reduces_to_decision_on_a_small_formula() -> None:
    cnf = random_k_sat(5, 14, 3, seed=7)

    def decide(formula: CNF):
        return solve_exhaustive(formula)

    found, calls = search_via_decision(cnf, decide)
    direct = solve_exhaustive(cnf)
    assert found.outcome is direct.outcome
    assert calls == (1 if direct.outcome is Outcome.UNSAT else cnf.num_vars + 1)
    if found.outcome is Outcome.SAT:
        assert found.assignment is not None
        assert verify_assignment(cnf, found.assignment)
