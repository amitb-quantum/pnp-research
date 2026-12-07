"""Graph and linear-algebra checks used by the structural experiments."""

from __future__ import annotations

from pnp_research.algebra.gf2 import solve_gf2
from pnp_research.analysis.structure import connected_components, exact_treewidth
from pnp_research.constraints.cnf import CNF
from pnp_research.generators import disjoint_union, random_k_sat


def test_known_treewidths() -> None:
    assert exact_treewidth(1, []) == 0
    assert exact_treewidth(2, [(0, 1)]) == 1
    assert exact_treewidth(3, [(0, 1), (1, 2), (0, 2)]) == 2
    clique = [(left, right) for left in range(4) for right in range(left + 1, 4)]
    assert exact_treewidth(4, clique) == 3


def test_disjoint_union_has_separate_components() -> None:
    left = random_k_sat(4, 8, 3, seed=1)
    right = random_k_sat(4, 8, 3, seed=2)
    combined = disjoint_union(left, right)
    groups = connected_components(combined)
    for group in groups:
        lows = [variable for variable in group if variable <= left.num_vars]
        highs = [variable for variable in group if variable > left.num_vars]
        assert not lows or not highs
    assert sum(len(group) for group in groups) == combined.num_vars


def test_full_rank_system_matches_the_hidden_solution() -> None:
    rows = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    hidden = [1, 0, 1]
    rhs = []
    for row in rows:
        bit = 0
        for coefficient, value in zip(row, hidden, strict=True):
            bit ^= coefficient & value
        rhs.append(bit)
    solution, _operations, rank = solve_gf2(rows, rhs)
    assert rank == 3
    assert solution == hidden


def test_inconsistent_system_has_no_solution() -> None:
    solution, _operations, _rank = solve_gf2([[1, 0], [0, 0]], [0, 1])
    assert solution is None


def test_cnf_constructor_rejects_a_bad_literal() -> None:
    try:
        CNF(1, ((2,),))
    except ValueError:
        return
    raise AssertionError("expected ValueError")
