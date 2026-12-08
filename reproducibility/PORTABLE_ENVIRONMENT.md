# Environment record

`environment.yml` is the portable installation specification. It names channels and package versions that the campaign requested. It does not contain a local install prefix.

`environment-resolved.yml` records the solved versions and build strings from the original environment. Its `prefix` line was rewritten from an absolute home-directory path to `$HOME/miniforge3/envs/pnp-research`. That file is not byte-for-byte identical to the private research copy. The version pins were kept.

`pip-freeze.txt` keeps package names. Direct `package==version` lines are unchanged in meaning. Conda-forge build paths that began with `file:///home/conda/feedstock_root/build_artifacts/` were rewritten to the relative token `conda-forge-build/`. The editable project line uses `$HOME/projects/pnp-research` instead of an absolute path. This file is not a portable installer and is not byte-identical to the private copy.

`conda-explicit.txt` still lists public conda-forge package URLs. Those URLs are dependency provenance and were left in place.

No Python, Lean, Mathlib, or solver dependency was upgraded for publication.
