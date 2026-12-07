#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
# shellcheck disable=SC1091
. "${HOME}/miniforge3/etc/profile.d/conda.sh"
conda run -n pnp-research python -m pnp_research.analysis.campaign
