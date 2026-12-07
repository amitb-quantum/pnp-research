"""Witness checks that do not depend on the solver which proposed the witness."""

from pnp_research.constraints.cnf import verification_steps, verify_assignment

__all__ = ["verify_assignment", "verification_steps"]
