"""Explicit solver outcomes.

TIMEOUT and UNKNOWN are never aliases for UNSAT.
"""

from __future__ import annotations

from enum import Enum


class Outcome(str, Enum):
    SAT = "SAT"
    UNSAT = "UNSAT"
    UNKNOWN = "UNKNOWN"
    TIMEOUT = "TIMEOUT"
    ERROR = "ERROR"
