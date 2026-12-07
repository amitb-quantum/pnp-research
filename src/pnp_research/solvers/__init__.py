"""Reference solvers and adapters.

Every SAT answer is rechecked by the independent verifier. UNSAT answers name
the kind of evidence that produced them. TIMEOUT is never rewritten to UNSAT.
"""

from pnp_research.solvers.base import SolveResult

__all__ = ["SolveResult"]
