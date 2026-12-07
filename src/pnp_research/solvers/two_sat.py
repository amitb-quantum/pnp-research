"""Polynomial-time 2-SAT via implication graphs and strongly connected components.

The algorithm refuses formulas that contain a clause of width greater than 2.
Refusal is ERROR, not a claim that the formula is unsatisfiable.
"""

from __future__ import annotations

import time

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF, verify_assignment
from pnp_research.solvers.base import SolveResult


def _kosaraju(count: int, adjacency: list[list[int]]) -> list[int]:
    seen = [False] * count
    order: list[int] = []

    def visit(start: int) -> None:
        stack = [start]
        seen[start] = True
        while stack:
            node = stack[-1]
            advanced = False
            for nxt in adjacency[node]:
                if not seen[nxt]:
                    seen[nxt] = True
                    stack.append(nxt)
                    advanced = True
                    break
            if not advanced:
                order.append(stack.pop())

    for start in range(count):
        if not seen[start]:
            visit(start)

    transpose: list[list[int]] = [[] for _ in range(count)]
    for source, targets in enumerate(adjacency):
        for target in targets:
            transpose[target].append(source)

    component = [-1] * count
    component_id = 0
    for start in reversed(order):
        if component[start] != -1:
            continue
        stack = [start]
        component[start] = component_id
        while stack:
            node = stack.pop()
            for nxt in transpose[node]:
                if component[nxt] == -1:
                    component[nxt] = component_id
                    stack.append(nxt)
        component_id += 1
    return component


def solve_two_sat(cnf: CNF, *, timeout_s: float = 60.0) -> SolveResult:
    start = time.perf_counter()
    backend = "two-sat-scc"
    for clause in cnf.clauses:
        if len(clause) > 2:
            return SolveResult(
                Outcome.ERROR,
                None,
                0,
                0,
                time.perf_counter() - start,
                backend,
                "none",
                "not a 2-CNF: a clause has more than two literals",
            )
    if any(len(clause) == 0 for clause in cnf.clauses):
        return SolveResult(
            Outcome.UNSAT,
            None,
            0,
            1,
            time.perf_counter() - start,
            backend,
            "empty-clause",
            "a clause contains no literals",
        )
    if time.perf_counter() - start > timeout_s:
        return SolveResult(Outcome.TIMEOUT, None, 0, 0, time.perf_counter() - start, backend, "none", "")

    count = cnf.num_vars
    adjacency: list[list[int]] = [[] for _ in range(2 * count)]

    def node(lit: int) -> int:
        variable = abs(lit) - 1
        return 2 * variable + (0 if lit > 0 else 1)

    operations = 0
    for clause in cnf.clauses:
        operations += 1
        if len(clause) == 1:
            literal = node(clause[0])
            adjacency[literal ^ 1].append(literal)
        else:
            left = node(clause[0])
            right = node(clause[1])
            adjacency[left ^ 1].append(right)
            adjacency[right ^ 1].append(left)

    if count == 0:
        return SolveResult(Outcome.SAT, {}, 1, operations, time.perf_counter() - start, backend, "none", "")

    component = _kosaraju(2 * count, adjacency)
    operations += 2 * count
    for variable in range(count):
        if component[2 * variable] == component[2 * variable + 1]:
            return SolveResult(
                Outcome.UNSAT,
                None,
                1,
                operations,
                time.perf_counter() - start,
                backend,
                "implication-scc",
                "a variable and its negation lie in the same strong component",
            )
    assignment = {
        variable + 1: component[2 * variable] > component[2 * variable + 1]
        for variable in range(count)
    }
    if not verify_assignment(cnf, assignment):
        return SolveResult(
            Outcome.ERROR,
            assignment,
            1,
            operations,
            time.perf_counter() - start,
            backend,
            "none",
            "SCC assignment failed independent verification",
        )
    return SolveResult(
        Outcome.SAT,
        assignment,
        1,
        operations,
        time.perf_counter() - start,
        backend,
        "none",
        "one satisfying assignment recovered from the condensation order",
    ).with_independent_check(cnf)
