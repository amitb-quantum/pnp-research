"""Synthetic Boolean circuit used only by the information experiment.

The function is defined by the research code. It is not a hash, a cipher, or a
stand-in for a deployed system.
"""

from __future__ import annotations

from pnp_research.constraints.cnf import CNF


def evaluate_and_xor(bits: list[int]) -> list[int]:
    size = len(bits)
    outputs = []
    for index in range(size):
        left = bits[index]
        middle = bits[(index + 1) % size]
        right = bits[(index + 2) % size]
        outputs.append((left & middle) ^ right)
    return outputs


def inversion_cnf(target: list[int]) -> CNF:
    """CNF whose satisfying assignments encode preimages of ``target``."""
    size = len(target)
    clauses: list[tuple[int, ...]] = []
    for index in range(size):
        left = index + 1
        middle = (index + 1) % size + 1
        right = (index + 2) % size + 1
        gate = size + index + 1
        clauses.append((-left, -middle, gate))
        clauses.append((left, -gate))
        clauses.append((middle, -gate))
        if target[index] == 0:
            clauses.append((-gate, right))
            clauses.append((gate, -right))
        else:
            clauses.append((gate, right))
            clauses.append((-gate, -right))
    return CNF(2 * size, tuple(clauses))
