"""Bounded initial campaign.

The instance lists and timeouts are read from the preregistration files.
Results are empirical. TIMEOUT and UNKNOWN are preserved.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import psutil
import yaml

from pnp_research.algebra.gf2 import enumerate_solutions, random_full_rank, solve_gf2
from pnp_research.analysis.structure import (
    connected_components,
    exact_treewidth,
    primal_edges,
)
from pnp_research.circuits.toy import evaluate_and_xor, inversion_cnf
from pnp_research.complexity.outcomes import Outcome
from pnp_research.constraints.cnf import CNF, to_dimacs, verification_steps, verify_assignment
from pnp_research.generators import (
    contradictory_pair,
    disjoint_union,
    implication_chain,
    pigeonhole,
    planted_k_sat,
    propagation_resistant_sat,
    propagation_resistant_unsat,
    random_horn,
    random_k_sat,
    random_two_sat,
)
from pnp_research.reductions.search_decision import search_via_decision
from pnp_research.solvers.base import SolveResult
from pnp_research.solvers.dpll import (
    MODE_BRANCH_ONLY,
    MODE_FULL,
    MODE_UNIT_AND_PURE,
    MODE_UNIT_ONLY,
    solve_dpll,
)
from pnp_research.solvers.exhaustive import solve_exhaustive
from pnp_research.solvers.horn import solve_horn
from pnp_research.solvers.pysat_adapter import available_pysat_backends, solve_pysat
from pnp_research.solvers.two_sat import solve_two_sat
from pnp_research.solvers.z3_adapter import solve_z3

ROOT = Path(__file__).resolve().parents[3]
CAMPAIGN_STARTED = time.monotonic()
OUTPUT_ROOT: Path | None = None


def reproduction_directory(run_id: str | None = None) -> Path:
    """Directory for a new run. Never the historical results tree."""
    chosen = run_id if run_id is not None else os.environ.get("PNP_REPRODUCTION_ID", "")
    if not chosen:
        chosen = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    if chosen in {".", ".."} or any(separator in chosen for separator in ("/", "\\")) or chosen.strip() != chosen:
        raise ValueError("PNP_REPRODUCTION_ID must be a single path segment")
    destination = (ROOT / "results" / "reproductions" / chosen).resolve()
    reproductions = (ROOT / "results" / "reproductions").resolve()
    if destination.parent != reproductions:
        raise ValueError("reproduction directory must stay under results/reproductions")
    _assert_not_historical(destination)
    return destination


def _historical_directories() -> list[Path]:
    return [
        (ROOT / "results" / "raw").resolve(),
        (ROOT / "results" / "manifests").resolve(),
        (ROOT / "results" / "processed").resolve(),
        (ROOT / "benchmarks" / "results").resolve(),
        (ROOT / "benchmarks" / "instances").resolve(),
    ]


def _assert_not_historical(path: Path) -> None:
    resolved = path.resolve()
    checksums = (ROOT / "reproducibility" / "checksums.sha256").resolve()
    if resolved == checksums:
        raise RuntimeError(f"refusing to write historical evidence: {path}")
    for directory in _historical_directories():
        if resolved == directory or resolved.is_relative_to(directory):
            raise RuntimeError(f"refusing to write historical evidence: {path}")


def _load(path: Path) -> dict[str, Any]:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _git_commit() -> str:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "NO-COMMIT"
    commit = result.stdout.strip()
    status = subprocess.run(["git", "status", "--porcelain"], cwd=ROOT, capture_output=True, text=True)
    if status.stdout.strip():
        return f"{commit}-DIRTY"
    return commit


def _budget(limits: dict[str, Any]) -> None:
    elapsed = time.monotonic() - CAMPAIGN_STARTED
    if elapsed > float(limits["max_campaign_seconds"]):
        raise RuntimeError(f"campaign exceeded {limits['max_campaign_seconds']} seconds")


def _memory_mb() -> float:
    return psutil.Process(os.getpid()).memory_info().rss / (1024 * 1024)


def _result_payload(result: SolveResult, cnf: CNF) -> dict[str, Any]:
    verified = None
    steps = None
    if result.outcome is Outcome.SAT and result.assignment is not None:
        verified = verify_assignment(cnf, result.assignment)
        steps = verification_steps(cnf, result.assignment)
    return {
        "outcome": result.outcome.value,
        "backend": result.backend,
        "assignments_examined": result.assignments_examined,
        "operations": result.operations,
        "seconds": round(result.seconds, 6),
        "unsat_evidence": result.unsat_evidence,
        "detail": result.detail,
        "witness_verified": verified,
        "verification_steps": steps,
        "encoding_size": cnf.encoding_size(),
    }


def _build_instance(spec: dict[str, Any]) -> tuple[CNF, dict[str, Any]]:
    kind = spec["kind"]
    meta: dict[str, Any] = {"id": spec["id"], "kind": kind}
    if kind == "random_k_sat":
        cnf = random_k_sat(spec["num_vars"], spec["num_clauses"], spec["width"], spec["seed"])
        meta["seed"] = spec["seed"]
    elif kind == "planted_k_sat":
        cnf, hidden = planted_k_sat(spec["num_vars"], spec["num_clauses"], spec["width"], spec["seed"])
        meta["seed"] = spec["seed"]
        meta["planted_verified"] = verify_assignment(cnf, hidden)
    elif kind == "pigeonhole":
        cnf = pigeonhole(spec["holes"])
    elif kind == "contradictory_pair":
        cnf = contradictory_pair()
    elif kind == "propagation_resistant_unsat":
        cnf = propagation_resistant_unsat()
    elif kind == "propagation_resistant_sat":
        cnf = propagation_resistant_sat()
    elif kind == "implication_chain":
        cnf = implication_chain(spec["length"])
    elif kind == "random_two_sat":
        cnf = random_two_sat(spec["num_vars"], spec["num_clauses"], spec["seed"])
        meta["seed"] = spec["seed"]
    elif kind == "random_horn":
        cnf = random_horn(spec["num_vars"], spec["num_clauses"], spec["seed"])
        meta["seed"] = spec["seed"]
    elif kind == "disjoint_union":
        left = random_k_sat(spec["part_vars"], spec["part_clauses"], 3, spec["seed"])
        right = random_k_sat(spec["part_vars"], spec["part_clauses"], 3, spec["seed"] + 1)
        cnf = disjoint_union(left, right)
        meta["part_exhaustive_examined"] = (
            solve_exhaustive(left, timeout_s=10).assignments_examined
            + solve_exhaustive(right, timeout_s=10).assignments_examined
        )
    else:
        raise ValueError(f"unknown instance kind {kind}")
    meta["num_vars"] = cnf.num_vars
    meta["num_clauses"] = cnf.num_clauses
    return cnf, meta


def _solve(name: str, cnf: CNF, timeout_s: float) -> SolveResult:
    if name == "exhaustive":
        return solve_exhaustive(cnf, timeout_s=timeout_s)
    if name == "dpll":
        return solve_dpll(cnf, timeout_s=timeout_s, mode=MODE_FULL)
    if name == "dpll_branch_only":
        return solve_dpll(cnf, timeout_s=timeout_s, mode=MODE_BRANCH_ONLY)
    if name == "dpll_unit_only":
        return solve_dpll(cnf, timeout_s=timeout_s, mode=MODE_UNIT_ONLY)
    if name == "dpll_unit_and_pure":
        return solve_dpll(cnf, timeout_s=timeout_s, mode=MODE_UNIT_AND_PURE)
    if name == "two_sat":
        return solve_two_sat(cnf, timeout_s=timeout_s)
    if name == "horn":
        return solve_horn(cnf, timeout_s=timeout_s)
    if name == "horn_unguarded":
        return solve_horn(cnf, timeout_s=timeout_s, require_horn=False)
    if name == "z3":
        return solve_z3(cnf, timeout_s=timeout_s)
    if name.startswith("pysat:"):
        return solve_pysat(cnf, name.split(":", 1)[1], timeout_s=timeout_s)
    raise ValueError(name)


def _write(experiment_id: str, prereg: Path, payload: dict[str, Any]) -> None:
    if OUTPUT_ROOT is None:
        raise RuntimeError("campaign output directory was not set")
    encoded = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    for relative in (
        OUTPUT_ROOT / "raw" / f"{experiment_id}.json",
        OUTPUT_ROOT / "benchmarks" / "results" / f"{experiment_id}.json",
    ):
        _assert_not_historical(relative)
        relative.parent.mkdir(parents=True, exist_ok=True)
        relative.write_text(encoded, encoding="utf-8")
    digest = hashlib.sha256(encoded.encode()).hexdigest()
    checksum_path = OUTPUT_ROOT / "checksums.sha256"
    _assert_not_historical(checksum_path)
    with checksum_path.open("a", encoding="utf-8") as handle:
        handle.write(f"{digest}  raw/{experiment_id}.json\n")
    manifest = {
        "experiment_id": experiment_id,
        "preregistration_sha256": _sha256(prereg),
        "result_sha256": digest,
        "git_commit": payload["git_commit"],
        "record_kind": "reproduction",
    }
    manifest_path = OUTPUT_ROOT / "manifests" / f"{experiment_id}.json"
    _assert_not_historical(manifest_path)
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def _base(experiment_id: str, prereg: Path, limits: dict[str, Any]) -> dict[str, Any]:
    return {
        "experiment_id": experiment_id,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "git_commit": _git_commit(),
        "preregistration_sha256": _sha256(prereg),
        "resource_limits": limits,
        "workers_used": 1,
        "peak_rss_mb_at_record": round(_memory_mb(), 3),
        "records": [],
        "non_claims": [
            "Finite runtimes are not asymptotic bounds.",
            "Solver-reported UNSAT is a cross-check unless unsat_evidence names an exhaustive or structural check.",
            "No statement in this file asserts P = NP or P ≠ NP.",
        ],
    }


def _save_instance(experiment_id: str, instance_id: str, cnf: CNF) -> None:
    if OUTPUT_ROOT is None:
        raise RuntimeError("campaign output directory was not set")
    path = OUTPUT_ROOT / "benchmarks" / "instances" / experiment_id / f"{instance_id}.cnf"
    _assert_not_historical(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(to_dimacs(cnf), encoding="utf-8")


def run_solver_experiment(filename: str, limits: dict[str, Any]) -> None:
    prereg_path = ROOT / "experiments" / filename / "preregistration.yaml"
    spec = _load(prereg_path)
    timeout_s = min(float(spec["solver_timeout_seconds"]), float(limits["max_seconds_per_solver"]))
    payload = _base(spec["experiment_id"], prereg_path, limits)
    backends = available_pysat_backends()
    payload["pysat_backends_discovered"] = backends
    for instance in spec["instances"]:
        _budget(limits)
        cnf, meta = _build_instance(instance)
        _save_instance(spec["experiment_id"], instance["id"], cnf)
        record = dict(meta)
        record["solvers"] = []
        for solver_name in spec["solvers"]:
            _budget(limits)
            if solver_name == "pysat":
                chosen = backends[: int(spec.get("pysat_backend_count", 2))]
                if len(chosen) < 2:
                    record["solvers"].append(
                        {"solver": "pysat", "outcome": "ERROR", "detail": f"fewer than two backends: {backends}"}
                    )
                    continue
                for backend in chosen:
                    result = _solve(f"pysat:{backend}", cnf, timeout_s)
                    record["solvers"].append({"solver": f"pysat:{backend}", **_result_payload(result, cnf)})
                continue
            result = _solve(solver_name, cnf, timeout_s)
            entry = {"solver": solver_name, **_result_payload(result, cnf)}
            if solver_name == "exhaustive" and result.outcome is Outcome.SAT and result.assignment is not None:
                witness_result, calls = search_via_decision(
                    cnf,
                    lambda formula: solve_exhaustive(formula, timeout_s=timeout_s),
                )
                entry["search_via_decision_calls"] = calls
                entry["search_via_decision_outcome"] = witness_result.outcome.value
                entry["search_via_decision_verified"] = (
                    witness_result.assignment is not None and verify_assignment(cnf, witness_result.assignment)
                )
            record["solvers"].append(entry)
        payload["records"].append(record)
    _write(spec["experiment_id"], prereg_path, payload)


def run_e004(limits: dict[str, Any]) -> None:
    prereg_path = ROOT / "experiments" / "E004_structural_decomposition" / "preregistration.yaml"
    spec = _load(prereg_path)
    payload = _base("E004", prereg_path, limits)
    cnf, meta = _build_instance(spec["disjoint_instance"])
    _save_instance("E004", spec["disjoint_instance"]["id"], cnf)
    exhaustive = solve_exhaustive(cnf, timeout_s=float(spec["solver_timeout_seconds"]))
    payload["disjoint"] = {
        **meta,
        "components": connected_components(cnf),
        "exhaustive": _result_payload(exhaustive, cnf),
        "search_space_union": 2 ** cnf.num_vars,
        "search_space_separate_sum": 2 * (2 ** spec["disjoint_instance"]["part_vars"]),
        "note": (
            "The union has a Cartesian assignment space of size 2^{n1+n2}. "
            "The two blocks together have assignment spaces of size 2^{n1} and 2^{n2}. "
            "Early exit means the implemented exhaustive counts need not realize those worst-case sizes. "
            "Separating the blocks uses the absence of cross-clauses. "
            "It does not decide unrestricted SAT."
        ),
    }
    widths = []
    for seed in range(int(spec["treewidth_seeds"])):
        _budget(limits)
        sample = random_k_sat(spec["treewidth_vars"], spec["treewidth_clauses"], 3, seed)
        edges = primal_edges(sample)
        width = exact_treewidth(sample.num_vars, edges)
        widths.append(
            {
                "seed": seed,
                "treewidth": width,
                "edges": len(edges),
                "components": len(connected_components(sample)),
            }
        )
    payload["treewidth_samples"] = widths
    payload["treewidth_claim"] = spec["finite_treewidth_claim"]
    payload["treewidth_claim_holds_on_sample"] = all(
        item["treewidth"] <= int(spec["finite_treewidth_claim"]["maximum"]) for item in widths
    )
    _write("E004", prereg_path, payload)


def run_e005(limits: dict[str, Any]) -> None:
    prereg_path = ROOT / "experiments" / "E005_restricted_sat" / "preregistration.yaml"
    spec = _load(prereg_path)
    payload = _base("E005", prereg_path, limits)
    timeout_s = float(spec["solver_timeout_seconds"])
    for family, generator in (("two_sat", random_two_sat), ("horn", random_horn)):
        rows = []
        solver = solve_two_sat if family == "two_sat" else solve_horn
        for seed in range(int(spec["agreement_seeds"])):
            cnf = generator(spec["agreement_vars"], spec["agreement_clauses"], seed)
            exhaustive = solve_exhaustive(cnf, timeout_s=timeout_s)
            restricted = solver(cnf, timeout_s=timeout_s)
            rows.append(
                {
                    "seed": seed,
                    "exhaustive": exhaustive.outcome.value,
                    "restricted": restricted.outcome.value,
                    "agree": exhaustive.outcome is restricted.outcome,
                    "witness_ok": restricted.outcome is not Outcome.SAT
                    or (
                        restricted.assignment is not None and verify_assignment(cnf, restricted.assignment)
                    ),
                }
            )
        payload[family] = {"agreement": rows, "all_agree": all(row["agree"] and row["witness_ok"] for row in rows)}
    scaling = []
    for size in spec["scaling_sizes"]:
        _budget(limits)
        two = random_two_sat(size, 4 * size, seed=1)
        horn = random_horn(size, 4 * size, seed=1)
        two_result = solve_two_sat(two, timeout_s=timeout_s)
        horn_result = solve_horn(horn, timeout_s=timeout_s)
        scaling.append(
            {
                "variables": size,
                "two_sat_seconds": round(two_result.seconds, 6),
                "two_sat_outcome": two_result.outcome.value,
                "horn_seconds": round(horn_result.seconds, 6),
                "horn_outcome": horn_result.outcome.value,
            }
        )
    payload["scaling"] = scaling
    payload["scaling_note"] = "Observed times on these sizes are not a polynomial-time proof."
    ternary = solve_two_sat(CNF(3, ((1, 2, 3),)))
    non_horn = CNF(2, ((1, 2), (-1,)))
    payload["boundary"] = {
        "two_sat_on_ternary_clause": _result_payload(ternary, CNF(3, ((1, 2, 3),))),
        "horn_guard_on_non_horn": _result_payload(solve_horn(non_horn), non_horn),
        "unguarded_chaining_on_non_horn": _result_payload(solve_horn(non_horn, require_horn=False), non_horn),
        "exhaustive_on_non_horn": _result_payload(solve_exhaustive(non_horn), non_horn),
    }
    _write("E005", prereg_path, payload)


def run_e006(limits: dict[str, Any]) -> None:
    prereg_path = ROOT / "experiments" / "E006_information_constraints" / "preregistration.yaml"
    spec = _load(prereg_path)
    payload = _base("E006", prereg_path, limits)
    rows, rhs, hidden = random_full_rank(spec["linear_width"], spec["linear_seed"])
    solution, operations, rank = solve_gf2(rows, rhs)
    examined, satisfying = enumerate_solutions(rows, rhs)
    payload["linear_gf2"] = {
        "width": spec["linear_width"],
        "seed": spec["linear_seed"],
        "rank": rank,
        "gaussian_matches_hidden": solution == hidden,
        "gaussian_bit_operations": operations,
        "enumeration_assignments_examined": examined,
        "enumeration_solutions": satisfying,
        "statement": (
            "Full-rank linear equations over GF(2) are solved here by Gaussian elimination. "
            "Enumeration examines 2^n assignments of the same system. "
            "The gap is caused by using the linear structure. "
            "It is not evidence about unrestricted SAT."
        ),
    }
    import random

    rng = random.Random(spec["nonlinear_seed"])
    bits = [rng.randrange(2) for _ in range(spec["nonlinear_width"])]
    target = evaluate_and_xor(bits)
    formula = inversion_cnf(target)
    _save_instance("E006", "nonlinear-preimage", formula)
    exhaustive = solve_exhaustive(formula, timeout_s=float(spec["solver_timeout_seconds"]))
    z3_result = solve_z3(formula, timeout_s=float(spec["solver_timeout_seconds"]))
    preimages = 0
    width = spec["nonlinear_width"]
    for mask in range(1 << width):
        candidate = [(mask >> index) & 1 for index in range(width)]
        if evaluate_and_xor(candidate) == target:
            preimages += 1
    payload["nonlinear_toy"] = {
        "width": width,
        "seed": spec["nonlinear_seed"],
        "preimages_by_enumeration_of_the_function": preimages,
        "cnf_variables": formula.num_vars,
        "exhaustive": _result_payload(exhaustive, formula),
        "z3": _result_payload(z3_result, formula),
        "statement": (
            "A preimage exists because the target was produced by the function. "
            "Existence supplied the output, not an algorithm. "
            "The CNF encoding was then solved by search on a six-bit toy. "
            "That is not a general inversion theorem and not a cryptographic attack."
        ),
    }
    _write("E006", prereg_path, payload)


def run_h002(limits: dict[str, Any]) -> None:
    prereg_path = ROOT / "hypotheses" / "under_review" / "H002.yaml"
    spec = _load(prereg_path)
    payload = _base("H002", prereg_path, limits)
    rows = []
    for instance in spec["instances"]:
        cnf, meta = _build_instance(instance)
        propagation = solve_dpll(cnf, timeout_s=float(spec["solver_timeout_seconds"]), mode=MODE_UNIT_AND_PURE)
        exhaustive = solve_exhaustive(cnf, timeout_s=float(spec["solver_timeout_seconds"]))
        rows.append(
            {
                **meta,
                "propagation": _result_payload(propagation, cnf),
                "exhaustive": _result_payload(exhaustive, cnf),
                "falsifying": propagation.outcome is Outcome.UNKNOWN
                and exhaustive.outcome in {Outcome.SAT, Outcome.UNSAT},
            }
        )
    payload["trials"] = rows
    payload["hypothesis"] = spec["statement"]
    payload["falsified"] = any(row["falsifying"] for row in rows)
    payload["status_rule"] = spec["falsification_rule"]
    _write("H002", prereg_path, payload)


def main() -> None:
    global OUTPUT_ROOT
    OUTPUT_ROOT = reproduction_directory()
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    (OUTPUT_ROOT / "REPRODUCTION.txt").write_text(
        "This directory is a later reproduction.\n"
        "It does not replace the original campaign.\n"
        "Original raw results remain in results/raw.\n"
        "The original summary remains in results/processed/campaign_summary.json.\n",
        encoding="utf-8",
    )
    limits = _load(ROOT / "config" / "resource_limits.yaml")
    if int(limits["max_worker_processes"]) < 1:
        raise RuntimeError("invalid worker cap")
    run_solver_experiment("E001_brute_force", limits)
    run_solver_experiment("E002_sat_baseline", limits)
    run_solver_experiment("E003_constraint_propagation", limits)
    run_e004(limits)
    run_e005(limits)
    run_e006(limits)
    run_h002(limits)
    summary = {
        "campaign_seconds": round(time.monotonic() - CAMPAIGN_STARTED, 3),
        "peak_rss_mb": round(_memory_mb(), 3),
        "git_commit": _git_commit(),
        "completed_utc": datetime.now(timezone.utc).isoformat(),
    }
    if OUTPUT_ROOT is None:
        raise RuntimeError("campaign output directory was not set")
    path = OUTPUT_ROOT / "processed" / "campaign_summary.json"
    _assert_not_historical(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print(f"reproduction_directory={OUTPUT_ROOT}")


if __name__ == "__main__":
    main()
