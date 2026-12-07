"""Finite check of one chain formula. Not an asymptotic theorem.

For chain length 2, 3, and 4, every subset smaller than that length fails as
a strong unit-propagation backdoor, and the payload variables succeed.
Lengths this small do not separate linear backdoor size from O(log N).
"""

from __future__ import annotations

from itertools import combinations

from pnp_research.constraints.cnf import CNF
from pnp_research.solvers.dpll import MODE_UNIT_ONLY, solve_dpll


def chain(length: int) -> CNF:
    clauses: list[tuple[int, ...]] = []
    p = 2 * length
    q = p + 1
    clauses.extend([(p, 1), (-p, 1), (q, -length), (-q, -length)])
    for index in range(1, length):
        guard = length + index
        clauses.append((-index, guard, index + 1))
        clauses.append((-index, -guard, index + 1))
    return CNF(num_vars=q, clauses=clauses)


def restrict_assign(cnf: CNF, assignment: dict[int, bool]) -> CNF:
    clauses = list(cnf.clauses)
    for variable, value in assignment.items():
        literal = variable if value else -variable
        reduced: list[tuple[int, ...]] = []
        for clause in clauses:
            if literal in clause:
                continue
            reduced.append(tuple(item for item in clause if item != -literal))
        clauses = reduced
    return CNF(num_vars=cnf.num_vars, clauses=clauses)


def up_outcome(cnf: CNF) -> str:
    return solve_dpll(cnf, mode=MODE_UNIT_ONLY, timeout_s=5).outcome.value


def is_strong(cnf: CNF, backdoor: tuple[int, ...]) -> bool:
    for mask in range(2 ** len(backdoor)):
        assignment = {backdoor[index]: bool(mask >> index & 1) for index in range(len(backdoor))}
        if up_outcome(restrict_assign(cnf, assignment)) == "UNKNOWN":
            return False
    return True


def minimum_size(cnf: CNF, cap: int) -> int | None:
    variables = range(1, cnf.num_vars + 1)
    for size in range(cap + 1):
        for subset in combinations(variables, size):
            if is_strong(cnf, subset):
                return size
    return None


def main() -> None:
    for length in (2, 3, 4):
        formula = chain(length)
        payloads = tuple(range(1, length + 1))
        print(
            f"length={length} initial={up_outcome(formula)} "
            f"payloads_strong={is_strong(formula, payloads)} "
            f"minimum={minimum_size(formula, length)}"
        )


if __name__ == "__main__":
    main()
