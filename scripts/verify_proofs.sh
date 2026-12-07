#!/usr/bin/env bash
# Build the project-local Lean development and print axioms.
# Does not change the global elan default.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/formal/PNPFormal"
export PATH="${HOME}/.elan/bin:${PATH}"
if [[ ! -f lean-toolchain ]]; then
  echo "formal/PNPFormal/lean-toolchain is missing" >&2
  exit 1
fi
lake build
lake env lean PNPFormal/PrintAxioms.lean > "$ROOT/verification/axiom_audits/print_axioms.txt"
echo "axiom audit written to verification/axiom_audits/print_axioms.txt"
