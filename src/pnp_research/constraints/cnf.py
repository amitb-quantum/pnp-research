"""Conjunctive normal form, DIMACS, and assignment checks."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass


class DimacsError(ValueError):
    """Malformed DIMACS CNF input."""


@dataclass(frozen=True, slots=True)
class CNF:
    """A CNF formula.

    Variables are 1-indexed. A literal is a nonzero integer: the absolute value
    is the variable and the sign is the polarity.
    """

    num_vars: int
    clauses: tuple[tuple[int, ...], ...]

    def __post_init__(self) -> None:
        if self.num_vars < 0:
            raise ValueError("num_vars must be nonnegative")
        for clause in self.clauses:
            for lit in clause:
                if lit == 0 or abs(lit) > self.num_vars:
                    raise ValueError(f"literal {lit} is outside 1..{self.num_vars}")

    @property
    def num_clauses(self) -> int:
        return len(self.clauses)

    def encoding_size(self) -> int:
        """Literal occurrences plus one terminator per clause."""
        return sum(len(clause) + 1 for clause in self.clauses)


def clause_satisfied(clause: Iterable[int], assignment: Mapping[int, bool]) -> bool:
    for lit in clause:
        value = assignment[abs(lit)]
        if lit < 0:
            value = not value
        if value:
            return True
    return False


def assignment_is_total(cnf: CNF, assignment: Mapping[int, bool]) -> bool:
    return all(variable in assignment for variable in range(1, cnf.num_vars + 1))


def verify_assignment(cnf: CNF, assignment: Mapping[int, bool]) -> bool:
    """Return whether a total assignment satisfies every clause.

    This check does not call a solver. A partial assignment is rejected.
    An empty clause is unsatisfied. A formula with no clauses is satisfied.
    """
    if not assignment_is_total(cnf, assignment):
        return False
    return all(clause_satisfied(clause, assignment) for clause in cnf.clauses)


def verification_steps(cnf: CNF, assignment: Mapping[int, bool]) -> int:
    """Count literal inspections in one independent verification."""
    if not assignment_is_total(cnf, assignment):
        return cnf.num_vars
    steps = 0
    for clause in cnf.clauses:
        if not clause:
            return steps + 1
        for lit in clause:
            steps += 1
            value = assignment[abs(lit)]
            if lit < 0:
                value = not value
            if value:
                break
    return steps


def parse_dimacs(text: str) -> CNF:
    clauses: list[tuple[int, ...]] = []
    declared_vars: int | None = None
    declared_clauses: int | None = None
    current: list[int] = []
    for line_no, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("c"):
            continue
        if line == "%" or line == "0" and declared_clauses is not None and len(clauses) == declared_clauses:
            break
        if line.startswith("p"):
            parts = line.split()
            if len(parts) != 4 or parts[1] != "cnf":
                raise DimacsError(f"line {line_no}: expected 'p cnf <vars> <clauses>'")
            try:
                declared_vars = int(parts[2])
                declared_clauses = int(parts[3])
            except ValueError as exc:
                raise DimacsError(f"line {line_no}: invalid problem counts") from exc
            if declared_vars < 0 or declared_clauses < 0:
                raise DimacsError(f"line {line_no}: negative problem counts")
            continue
        try:
            numbers = [int(token) for token in line.split()]
        except ValueError as exc:
            raise DimacsError(f"line {line_no}: non-integer token") from exc
        for number in numbers:
            if number == 0:
                clauses.append(tuple(current))
                current = []
            else:
                current.append(number)
    if current:
        raise DimacsError("clause not terminated by 0")
    if declared_vars is None or declared_clauses is None:
        raise DimacsError("missing problem line")
    if declared_clauses != len(clauses):
        raise DimacsError(f"declared {declared_clauses} clauses but parsed {len(clauses)}")
    try:
        return CNF(declared_vars, tuple(clauses))
    except ValueError as exc:
        raise DimacsError(str(exc)) from exc


def to_dimacs(cnf: CNF) -> str:
    lines = [f"p cnf {cnf.num_vars} {cnf.num_clauses}"]
    for clause in cnf.clauses:
        if clause:
            lines.append(" ".join(str(lit) for lit in clause) + " 0")
        else:
            lines.append("0")
    return "\n".join(lines) + "\n"
