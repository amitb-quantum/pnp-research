"""Deterministic CNF generators.

Every generator takes an explicit integer seed. Outputs are research instances
only.
"""

from __future__ import annotations

import random

from pnp_research.constraints.cnf import CNF


def random_k_sat(num_vars: int, num_clauses: int, width: int, seed: int) -> CNF:
    if width > num_vars:
        raise ValueError("clause width exceeds the number of variables")
    rng = random.Random(seed)
    clauses = []
    for _ in range(num_clauses):
        chosen = rng.sample(range(1, num_vars + 1), width)
        clauses.append(tuple(variable if rng.randrange(2) == 0 else -variable for variable in chosen))
    return CNF(num_vars, tuple(clauses))


def planted_k_sat(num_vars: int, num_clauses: int, width: int, seed: int) -> tuple[CNF, dict[int, bool]]:
    if width > num_vars:
        raise ValueError("clause width exceeds the number of variables")
    rng = random.Random(seed)
    hidden = {variable: bool(rng.randrange(2)) for variable in range(1, num_vars + 1)}
    clauses = []
    for _ in range(num_clauses):
        chosen = rng.sample(range(1, num_vars + 1), width)
        literals = [variable if rng.randrange(2) == 0 else -variable for variable in chosen]
        if not _satisfied(literals, hidden):
            variable = abs(literals[0])
            literals[0] = variable if hidden[variable] else -variable
        clauses.append(tuple(literals))
    return CNF(num_vars, tuple(clauses)), hidden


def _satisfied(literals: list[int], assignment: dict[int, bool]) -> bool:
    for lit in literals:
        value = assignment[abs(lit)]
        if lit < 0:
            value = not value
        if value:
            return True
    return False


def pigeonhole(holes: int) -> CNF:
    """UNSAT pigeonhole formula: holes+1 pigeons into ``holes`` holes."""
    if holes < 1:
        raise ValueError("holes must be positive")
    pigeons = holes + 1

    def variable(pigeon: int, hole: int) -> int:
        return (pigeon - 1) * holes + hole

    clauses: list[tuple[int, ...]] = []
    for pigeon in range(1, pigeons + 1):
        clauses.append(tuple(variable(pigeon, hole) for hole in range(1, holes + 1)))
    for hole in range(1, holes + 1):
        for left in range(1, pigeons + 1):
            for right in range(left + 1, pigeons + 1):
                clauses.append((-variable(left, hole), -variable(right, hole)))
    return CNF(pigeons * holes, tuple(clauses))


def random_two_sat(num_vars: int, num_clauses: int, seed: int) -> CNF:
    rng = random.Random(seed)
    clauses = []
    for _ in range(num_clauses):
        width = 1 if rng.randrange(5) == 0 else 2
        chosen = rng.sample(range(1, num_vars + 1), width)
        clauses.append(tuple(variable if rng.randrange(2) == 0 else -variable for variable in chosen))
    return CNF(num_vars, tuple(clauses))


def random_horn(num_vars: int, num_clauses: int, seed: int, max_width: int = 4) -> CNF:
    rng = random.Random(seed)
    clauses = []
    width_cap = min(max_width, num_vars)
    for _ in range(num_clauses):
        width = rng.randint(1, width_cap)
        chosen = rng.sample(range(1, num_vars + 1), width)
        literals = [-variable for variable in chosen]
        if rng.randrange(5) != 0:
            index = rng.randrange(len(literals))
            literals[index] = abs(literals[index])
        clauses.append(tuple(literals))
    return CNF(num_vars, tuple(clauses))


def contradictory_pair() -> CNF:
    """(x) and (not x). No branching is required."""
    return CNF(1, ((1,), (-1,)))


def propagation_resistant_unsat() -> CNF:
    """UNSAT 2-CNF with no unit clause and no pure literal."""
    return CNF(2, ((1, 2), (-1, 2), (1, -2), (-1, -2)))


def propagation_resistant_sat() -> CNF:
    """SAT 2-CNF with no unit clause and no pure literal."""
    return CNF(2, ((1, 2), (-1, 2), (1, -2)))


def disjoint_union(left: CNF, right: CNF) -> CNF:
    shifted = tuple(
        tuple(lit + left.num_vars if lit > 0 else lit - left.num_vars for lit in clause)
        for clause in right.clauses
    )
    return CNF(left.num_vars + right.num_vars, left.clauses + shifted)


def implication_chain(length: int) -> CNF:
    """Unit literal followed by length-1 binary implications. Unit propagation decides it."""
    if length < 1:
        raise ValueError("length must be positive")
    clauses: list[tuple[int, ...]] = [(1,)]
    for variable in range(1, length):
        clauses.append((-variable, variable + 1))
    return CNF(length, tuple(tuple(clause) for clause in clauses))
