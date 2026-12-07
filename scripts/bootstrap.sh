#!/usr/bin/env bash
# Create the project environment if it is absent. Never overwrite an existing one.
set -euo pipefail
cd "$(dirname "$0")/.."
# shellcheck disable=SC1091
. "${HOME}/miniforge3/etc/profile.d/conda.sh"
if conda env list | awk '{print $1}' | grep -qx "pnp-research"; then
  echo "pnp-research already exists; not recreating it"
else
  conda env create -f environment.yml
fi
conda run -n pnp-research python -m pip install -e . --no-deps
conda run -n pnp-research python -m ipykernel install --user \
  --name pnp-research \
  --display-name "Python (PNP Research)"
echo "setup complete"
