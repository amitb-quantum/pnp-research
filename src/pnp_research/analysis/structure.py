"""Exact elimination-width treewidth for tiny graphs, and CNF primal graphs."""

from __future__ import annotations

import itertools

from pnp_research.constraints.cnf import CNF

EXACT_TREEWIDTH_CAP = 8


def primal_edges(cnf: CNF) -> list[tuple[int, int]]:
    edges: set[tuple[int, int]] = set()
    for clause in cnf.clauses:
        variables = sorted({abs(lit) for lit in clause})
        for index, left in enumerate(variables):
            for right in variables[index + 1 :]:
                edges.add((left - 1, right - 1))
    return sorted(edges)


def connected_components(cnf: CNF) -> list[list[int]]:
    parent = list(range(cnf.num_vars + 1))

    def find(variable: int) -> int:
        while parent[variable] != variable:
            parent[variable] = parent[parent[variable]]
            variable = parent[variable]
        return variable

    def union(left: int, right: int) -> None:
        left_root = find(left)
        right_root = find(right)
        if left_root != right_root:
            parent[right_root] = left_root

    for clause in cnf.clauses:
        variables = [abs(lit) for lit in clause]
        for other in variables[1:]:
            union(variables[0], other)
    groups: dict[int, list[int]] = {}
    for variable in range(1, cnf.num_vars + 1):
        groups.setdefault(find(variable), []).append(variable)
    return [sorted(group) for group in groups.values()]


def exact_treewidth(num_vertices: int, edges: list[tuple[int, int]]) -> int:
    """Minimum elimination width. Equals treewidth. Refuses graphs above the cap."""
    if num_vertices > EXACT_TREEWIDTH_CAP:
        raise ValueError(f"exact treewidth is capped at {EXACT_TREEWIDTH_CAP} vertices in this campaign")
    if num_vertices == 0:
        return 0
    adjacency: list[set[int]] = [set() for _ in range(num_vertices)]
    for left, right in edges:
        if left == right:
            continue
        adjacency[left].add(right)
        adjacency[right].add(left)
    best = num_vertices
    for order in itertools.permutations(range(num_vertices)):
        graph = [set(neighbors) for neighbors in adjacency]
        eliminated = [False] * num_vertices
        width = 0
        too_wide = False
        for vertex in order:
            neighbors = [other for other in graph[vertex] if not eliminated[other]]
            width = max(width, len(neighbors))
            if width >= best:
                too_wide = True
                break
            for index, left in enumerate(neighbors):
                for right in neighbors[index + 1 :]:
                    graph[left].add(right)
                    graph[right].add(left)
            eliminated[vertex] = True
        if not too_wide:
            best = min(best, width)
    return best


def clique_number_lower_treewidth(num_vertices: int, edges: list[tuple[int, int]]) -> int:
    """Return omega(G) - 1, a lower bound on treewidth, for n <= 16."""
    if num_vertices > 16:
        raise ValueError("clique lower bound is capped at 16 vertices")
    if num_vertices == 0:
        return 0
    bit = [0] * num_vertices
    for left, right in edges:
        bit[left] |= 1 << right
        bit[right] |= 1 << left
    best = 1
    total = 1 << num_vertices
    for mask in range(total):
        size = mask.bit_count()
        if size <= best:
            continue
        clique = True
        subset = mask
        while subset:
            vertex = (subset & -subset).bit_length() - 1
            others = mask ^ (1 << vertex)
            if (bit[vertex] & others) != others:
                clique = False
                break
            subset ^= 1 << vertex
        if clique:
            best = size
    return best - 1
