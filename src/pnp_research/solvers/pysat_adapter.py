"""Adapters for solvers shipped with python-sat.

Backend names are discovered at runtime. A name that fails to construct or to
solve a one-literal formula is recorded as unavailable and is not reported as
a result.
"""

from __future__ import annotations

import threading
import time

from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF
from pnp_research.solvers.base import SolveResult

CANDIDATE_BACKENDS: tuple[str, ...] = (
    "minisat22",
    "glucose3",
    "glucose4",
    "cadical103",
    "cadical153",
    "cadical195",
    "maplechrono",
    "maplecm",
    "maplesat",
    "mergesat3",
    "lingeling",
    "minisat-gh",
)


def available_pysat_backends() -> list[str]:
    try:
        from pysat.solvers import Solver
    except Exception:
        return []
    found: list[str] = []
    for name in CANDIDATE_BACKENDS:
        try:
            with Solver(name=name, bootstrap_with=[[1]]) as solver:
                if solver.solve() is True:
                    found.append(name)
        except Exception:
            continue
    return found


def solve_pysat(cnf: CNF, backend: str, *, timeout_s: float = 60.0) -> SolveResult:
    start = time.perf_counter()
    label = f"pysat:{backend}"
    try:
        from pysat.solvers import Solver
    except Exception as exc:
        return SolveResult(Outcome.ERROR, None, 0, 0, time.perf_counter() - start, label, "none", str(exc))

    try:
        solver = Solver(name=backend)
    except Exception as exc:
        return SolveResult(
            Outcome.ERROR,
            None,
            0,
            0,
            time.perf_counter() - start,
            label,
            "none",
            f"backend unavailable: {exc}",
        )

    try:
        for clause in cnf.clauses:
            solver.add_clause(list(clause))
        box: dict[str, object] = {}
        finished = threading.Event()

        def _run() -> None:
            try:
                box["status"] = solver.solve()
            except Exception as exc:  # pragma: no cover - solver-specific
                box["error"] = exc
            finally:
                finished.set()

        worker = threading.Thread(target=_run, daemon=True)
        worker.start()
        if not finished.wait(timeout_s):
            solver.interrupt()
            finished.wait(5)
            solver.delete()
            return SolveResult(
                Outcome.TIMEOUT,
                None,
                0,
                cnf.num_clauses,
                time.perf_counter() - start,
                label,
                "none",
                "solver interrupted at the time limit; its status was discarded",
            )
        if "error" in box:
            solver.delete()
            return SolveResult(
                Outcome.ERROR,
                None,
                0,
                cnf.num_clauses,
                time.perf_counter() - start,
                label,
                "none",
                str(box["error"]),
            )
        status = box["status"]
        seconds = time.perf_counter() - start
        if status is True:
            model = solver.get_model() or []
            assignment = {variable: False for variable in range(1, cnf.num_vars + 1)}
            for lit in model:
                variable = abs(lit)
                if 1 <= variable <= cnf.num_vars:
                    assignment[variable] = lit > 0
            solver.delete()
            return SolveResult(
                Outcome.SAT,
                assignment,
                1,
                cnf.num_clauses,
                seconds,
                label,
                "none",
            ).with_independent_check(cnf)
        solver.delete()
        return SolveResult(
            Outcome.UNSAT,
            None,
            1,
            cnf.num_clauses,
            seconds,
            label,
            "solver-reported-unsat",
            "PySAT reported unsatisfiable. This is a cross-check, not an independently checked proof.",
        )
    except Exception as exc:
        try:
            solver.delete()
        except Exception:
            pass
        return SolveResult(Outcome.ERROR, None, 0, 0, time.perf_counter() - start, label, "none", str(exc))
