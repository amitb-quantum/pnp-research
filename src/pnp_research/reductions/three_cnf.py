"""Textbook clause splitting from CNF to 3-CNF.

This is the standard polynomial reduction, recorded so it can be tested.
It is not a new algorithm and it does not place 3-SAT in P.
"""

from __future__ import annotations

from pnp_research.constraints.cnf import CNF


def split_to_3cnf(cnf: CNF) -> CNF:
    clauses: list[tuple[int, ...]] = []
    next_var = cnf.num_vars
    for clause in cnf.clauses:
        if len(clause) <= 3:
            clauses.append(clause)
            continue
        pending = list(clause)
        while len(pending) > 3:
            next_var += 1
            clauses.append((pending[0], pending[1], next_var))
            pending = [-next_var, *pending[2:]]
        clauses.append(tuple(pending))
    return CNF(next_var, tuple(clauses))


def project_assignment(cnf: CNF, assignment: dict[int, bool]) -> dict[int, bool]:
    return {variable: assignment[variable] for variable in range(1, cnf.num_vars + 1)}
