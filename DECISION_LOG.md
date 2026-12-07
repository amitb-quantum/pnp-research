# Initial decisions

| ID | Decision | Reason |
|---|---|---|
| D001 | Work only in `~/projects/pnp-research` on Ubuntu-26.04 | The directory did not already exist. Native Linux filesystem, not `/mnt/c` |
| D002 | Conda environment `pnp-research`, Python 3.12, conda-forge | Isolated from the existing environments. System Python 3.14 is not used |
| D003 | Remove PyEDA from the required set | PyEDA 0.29.0 failed to compile: GCC 15 rejected a `qsort` callback type in `thirdparty/espresso/src/cofactor.c`. Recorded in `optional-pip.txt`. SAT work uses python-sat and Z3 |
| D004 | Do not run `elan default` | Toolchains v4.30.0 and v4.34.0-rc2 are already installed and no global default is set. The formal project pins v4.30.0 locally, matching Mathlib tag v4.30.0 |
| D005 | No GPU work | An RTX 5090 is visible to `nvidia-smi`. It is documented and unused |
| D006 | One worker in the initial campaign | The cap is four. One worker keeps the run reproducible and inside the memory cap |
| D007 | Per-solver timeout in the preregistration is 10 seconds | The charter cap is 60 seconds. The preregistered value is stricter |
| D008 | Do not import a third-party P versus NP Lean development | Mathlib may be used for background definitions after an audit. A complete formalization of P and NP is not assumed to exist there |
| D009 | H002 is the selected first investigation | It is a precise, local claim about unit propagation and pure literals. It can be falsified by a finite formula. It is not a disguised attempt to settle P versus NP |
| D010 | No remote, no publication, no CMI submission | The rules page says CMI does not accept direct submissions. None will be made |

Entries below this line are added only after the corresponding action.
