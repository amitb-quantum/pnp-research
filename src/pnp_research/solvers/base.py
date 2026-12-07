"""Shared solver result."""

from __future__ import annotations

from dataclasses import dataclass, replace

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF, verify_assignment


@dataclass(frozen=True, slots=True)
class SolveResult:
    outcome: Outcome
    assignment: dict[int, bool] | None
    assignments_examined: int
    operations: int
    seconds: float
    backend: str
    unsat_evidence: str
    detail: str = ""

    def with_independent_check(self, cnf: CNF) -> SolveResult:
        if self.outcome is not Outcome.SAT:
            return self
        if self.assignment is None or not verify_assignment(cnf, self.assignment):
            return replace(
                self,
                outcome=Outcome.ERROR,
                assignment=self.assignment,
                unsat_evidence="none",
                detail="claimed SAT witness failed independent verification",
            )
        return self
