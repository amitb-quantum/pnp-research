#!/usr/bin/env bash
# Record the execution environment and import the essential packages.
set -euo pipefail
cd "$(dirname "$0")/.."
# shellcheck disable=SC1091
. "${HOME}/miniforge3/etc/profile.d/conda.sh"
mkdir -p reproducibility
{
  echo "timestamp_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "distro=${WSL_DISTRO_NAME:-unset}"
  echo "user=$(whoami)"
  echo "host=$(hostname)"
  echo "nproc=$(nproc)"
  free -h
  df -h "$HOME"
  echo "--- compilers ---"
  gcc --version | head -n 1
  if command -v clang >/dev/null 2>&1; then clang --version | head -n 1; else echo "clang=absent"; fi
  git --version
  echo "--- lean ---"
  if command -v elan >/dev/null 2>&1; then elan --version; elan toolchain list || true; else echo "elan=absent"; fi
  echo "global_lean_default_was_not_changed=true"
  echo "--- gpu (documentation only; no workload) ---"
  if command -v nvidia-smi >/dev/null 2>&1; then nvidia-smi -L; else echo "nvidia-smi=absent"; fi
} > reproducibility/system_info.txt

conda run -n pnp-research python - << 'PY'
import importlib
modules = [
    "numpy", "scipy", "sympy", "mpmath", "pandas", "networkx", "gmpy2",
    "matplotlib", "seaborn", "pytest", "hypothesis", "yaml", "pydantic",
    "rich", "tqdm", "psutil", "requests", "jsonschema", "joblib",
    "z3", "pysat", "bitarray", "pycryptosat",
]
failed = []
for name in modules:
    try:
        importlib.import_module(name)
        print(f"import-ok {name}")
    except Exception as exc:
        failed.append(f"{name}: {exc}")
        print(f"import-fail {name}: {exc}")
try:
    importlib.import_module("pyeda")
    print("import-ok pyeda")
except Exception as exc:
    print(f"import-fail pyeda (optional): {exc}")
if failed:
    raise SystemExit("essential import failed: " + "; ".join(failed))
from pnp_research.solvers.pysat_adapter import available_pysat_backends
from pnp_research.constraints.cnf import CNF
from pnp_research.solvers.z3_adapter import solve_z3
from pnp_research.complexity.outcomes import Outcome
backends = available_pysat_backends()
print("pysat-backends", ",".join(backends))
if len(backends) < 2:
    raise SystemExit(f"expected at least two PySAT backends, found {backends}")
result = solve_z3(CNF(1, ((1,),)), timeout_s=10)
print("z3-smoke", result.outcome.value)
if result.outcome is not Outcome.SAT:
    raise SystemExit("z3 smoke test failed")
PY

conda env export -n pnp-research > reproducibility/environment-resolved.yml
conda list -n pnp-research --explicit > reproducibility/conda-explicit.txt
conda run -n pnp-research python -m pip freeze > reproducibility/pip-freeze.txt
echo "environment verification complete"
