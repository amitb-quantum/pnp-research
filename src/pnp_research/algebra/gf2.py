"""Gaussian elimination over GF(2).

Bit complexity is counted as row operations. A numeric entry is one bit, so
this does not treat arbitrary-precision arithmetic as unit cost.
"""

from __future__ import annotations


def solve_gf2(rows: list[list[int]], rhs: list[int]) -> tuple[list[int] | None, int, int]:
    """Solve Ax = b.

    Returns one solution or None, the number of bit operations, and the rank.
    Free variables in an underdetermined system are set to 0. That particular
    solution is not a claim that the solution is unique.
    """
    if not rows:
        return [], 0, 0
    width = len(rows[0])
    matrix = [list(row) + [bit & 1] for row, bit in zip(rows, rhs, strict=True)]
    operations = 0
    pivot_col: list[int] = []
    row_index = 0
    for column in range(width):
        pivot = None
        for candidate in range(row_index, len(matrix)):
            operations += 1
            if matrix[candidate][column] == 1:
                pivot = candidate
                break
        if pivot is None:
            continue
        matrix[row_index], matrix[pivot] = matrix[pivot], matrix[row_index]
        operations += width + 1
        for other in range(len(matrix)):
            if other != row_index and matrix[other][column] == 1:
                for cursor in range(column, width + 1):
                    matrix[other][cursor] ^= matrix[row_index][cursor]
                    operations += 1
        pivot_col.append(column)
        row_index += 1
    for row in matrix[row_index:]:
        operations += 1
        if row[-1] == 1:
            return None, operations, len(pivot_col)
    solution = [0] * width
    for row, column in zip(matrix, pivot_col, strict=False):
        solution[column] = row[-1]
        operations += 1
    return solution, operations, len(pivot_col)


def enumerate_solutions(rows: list[list[int]], rhs: list[int]) -> tuple[int, int]:
    """Count assignments examined and how many satisfy Ax = b."""
    width = len(rows[0]) if rows else 0
    examined = 0
    satisfying = 0
    total = 1 << width
    for mask in range(total):
        examined += 1
        good = True
        for row, bit in zip(rows, rhs, strict=True):
            acc = 0
            for column, coefficient in enumerate(row):
                if coefficient and (mask >> column) & 1:
                    acc ^= 1
            if acc != bit:
                good = False
                break
        if good:
            satisfying += 1
    return examined, satisfying


def random_full_rank(width: int, seed: int) -> tuple[list[list[int]], list[int], list[int]]:
    import random

    rng = random.Random(seed)
    while True:
        hidden = [rng.randrange(2) for _ in range(width)]
        rows = [[rng.randrange(2) for _ in range(width)] for _ in range(width)]
        _, _, rank = solve_gf2(rows, [0] * width)
        if rank == width:
            rhs = []
            for row in rows:
                bit = 0
                for coefficient, value in zip(row, hidden, strict=True):
                    bit ^= coefficient & value
                rhs.append(bit)
            return rows, rhs, hidden
