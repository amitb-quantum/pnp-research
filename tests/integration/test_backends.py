"""SAT and SMT smoke tests. These call the installed solvers."""

from __future__ import annotations

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF, verify_assignment
from pnp_research.generators import contradictory_pair, propagation_resistant_sat
from pnp_research.solvers.pysat_adapter import available_pysat_backends, solve_pysat
from pnp_research.solvers.z3_adapter import solve_z3


def test_pysat_exposes_at_least_two_backends() -> None:
    backends = available_pysat_backends()
    assert len(backends) >= 2, backends


def test_pysat_and_z3_agree_on_known_instances() -> None:
    backends = available_pysat_backends()[:2]
    instances = [
        contradictory_pair(),
        propagation_resistant_sat(),
        CNF(1, ((1,),)),
        CNF(0, ()),
    ]
    for cnf in instances:
        z3_result = solve_z3(cnf, timeout_s=10)
        assert z3_result.outcome in {Outcome.SAT, Outcome.UNSAT}
        if z3_result.outcome is Outcome.SAT:
            assert z3_result.assignment is not None
            assert verify_assignment(cnf, z3_result.assignment)
        for backend in backends:
            result = solve_pysat(cnf, backend, timeout_s=10)
            assert result.outcome is z3_result.outcome
            if result.outcome is Outcome.SAT:
                assert result.assignment is not None
                assert verify_assignment(cnf, result.assignment)
