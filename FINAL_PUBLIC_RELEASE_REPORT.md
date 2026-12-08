# Final public release report

Date of this check: 2026-12-07. The private research master was not modified. No remote was configured. Nothing was pushed. Phase 4 was not started. P versus NP remains unresolved.

## Conclusion

**PUBLIC RELEASE BLOCKED**

The blocker is the Git author identity. Machine-identifier sanitization, licensing, reproduction safety, tests, and the Lean rebuild are otherwise in place in the public candidate.

## Private master repository integrity

Path: `~/projects/pnp-research`.

HEAD remains `b4df695f544168f519d299da793929236515b873`. The working tree was clean. `git fsck` passed before the public clone was made. No remote is configured. History was not rewritten. No commit in that repository was changed.

The private audit copy of the commit map is outside both repositories, under `~/projects/pnp-research-release-audit/`.

## Public candidate repository integrity

Path: `~/projects/pnp-research-public`.

The clone used `git clone --no-local --no-hardlinks`. Object files were not hard-linked. There is no alternates file. There is no remote, no tag, no note, and no branch other than `master`.

After `git filter-repo`, and before the release-engineering commit, HEAD was `501569708645759352429af7f82f37467b6b31e7`. `git fsck` passed. The release-engineering commit is the child of that commit. Its hash is the tip after the commit that adds this report. Because the hash cannot be written into the commit that creates it, the private audit file `public-candidate-head.txt` is written after the commit.

## History sanitization summary

`git filter-repo` was installed in a temporary virtual environment, not in the research Conda environment. Replacements removed:

- absolute paths under the local home directory, rewritten to `$HOME`
- conda-forge build URLs that used `file:///home/conda/feedstock_root/build_artifacts/`, rewritten to `conda-forge-build/`
- the local username field in the recorded system note
- the hostname
- the GPU UUID
- the filesystem device name

A search of every public commit found none of those leftover values. The string `GPU-` remains only inside the ordinary word "GPU-accelerated".

Kept: 24 processors, 19 GiB memory, Ubuntu 26.04, GCC 15.2.0, Git 2.53.0, Python 3.12, Lean 4.30.0, the unused second toolchain Lean 4.34.0-rc2, Mathlib revision `c5ea00351c28e24afc9f0f84379aa41082b1188f`, dependency versions, resource limits, and the GPU model name NVIDIA GeForce RTX 5090. The GPU was not used.

The sanitized environment files are not byte-for-byte identical to the private copies. Versions were preserved. See `reproducibility/PORTABLE_ENVIRONMENT.md`.

## Original-to-public provenance

`PUBLIC_RELEASE_PROVENANCE.md` records the eight-commit map. Raw JSON under `results/raw/` was compared by SHA-256 with the private repository: 8 files, no mismatches. `results/processed/campaign_summary.json` is byte-identical. Those files still store the private `git_commit` string. That string is evidence of the run. It is not a commit in the public repository. Manifests were not regenerated.

## Licensing decisions

Adopted in this candidate, for the scopes in `LICENSING.md`:

- MIT for original Python, tests, scripts, Lean sources, the Lake file, the Makefile, and `pyproject.toml`. Text: `LICENSE`.
- CC BY 4.0 for original documentation and the named research artifacts. The controlling legal code is https://creativecommons.org/licenses/by/4.0/legalcode. Notice: `LICENSE-DOCUMENTATION`.

Mathlib, third-party packages, and cited papers are not relicensed. `THIRD_PARTY_NOTICES.md` says so. The files in `publication/` now point at the adopted texts.

## Privacy audit findings

No credentials, private keys, or paper PDFs were found.

Author and committer email: **BLOCKED**.

The emails API requires the `user` scope, which the authenticated token does not have, so GitHub did not return a stored noreply address. Two accounts are authenticated:

| Account | Numeric id | Created | Documented noreply form, not applied |
|---|---|---|---|
| `amitb-gpu` (active CLI account) | 280818451 | 2026-04-30 | `280818451+amitb-gpu@users.noreply.github.com` |
| `amitb-quantum` | 213222756 | 2025-05-24 | `213222756+amitb-quantum@users.noreply.github.com` |

Both accounts were created after 18 July 2017, so GitHub's published noreply form is `ID+username@users.noreply.github.com`. Neither address was written into this history. Every public commit, including the release-engineering commit, still uses the existing personal author and committer email, because no replacement was selected and global Git configuration was not changed. Do not push until one address is chosen and the public history is rewritten to it.

## Environment portability findings

`environment.yml` remains the install specification and was not given a new dependency set. Resolved versions stay in `environment-resolved.yml` with a portable prefix. `pip-freeze.txt` no longer contains absolute build paths. No solver, Python, Lean, or Mathlib upgrade was performed.

## Non-destructive reproduction status

`python -m pnp_research.analysis.campaign` writes `results/reproductions/<run-id>/`. It refuses paths under `results/raw/`, `results/manifests/`, `results/processed/`, `benchmarks/results/`, `benchmarks/instances/`, and `reproducibility/checksums.sha256`. `PNP_REPRODUCTION_ID` selects the directory name. The original algorithms, preregistrations, and acceptance criteria were not changed. Three new tests cover that guard. The original campaign was not rerun, so the reported 0.535 seconds and 65.402 MB were not replaced.

## Regression test results

On the original Conda environment, with `PYTHONPATH` pointed at this candidate's `src` so the editable install of the private tree was not what ran:

`28 passed in 0.38s`.

That is the previous 25 tests plus `tests/unit/test_campaign_output.py`.

## Lean verification results

`bash scripts/verify_proofs.sh` in this candidate checked out Mathlib `c5ea00351c28e24afc9f0f84379aa41082b1188f` and completed the build. The axiom file did not change. `verify_iff_satisfies` and `verifyWork_quadratic` depend on `propext` and `Quot.sound`. The Lean sources contain no `sorry` and no `admit`. No project axiom was printed. C020 remains unresolved. The quadratic theorem remains a source-level operation count.

## README

About 6,400 words. The opening now has the status, an executive summary, principal findings, the unresolved-problem statement, quick-start commands, and a table of contents. The detailed sections A through Q remain. Relative links in the README resolved: none missing.

## Proposed repository URL

Not selected. The two authenticated possibilities are:

- `https://github.com/amitb-gpu/pnp-research`
- `https://github.com/amitb-quantum/pnp-research`

`CITATION.cff` does not contain a repository URL. The website `https://www.amit-brahmbhatt.dev/` is retained. The essay link is retained. The research closeout date is 2026-12-07. No public release date, DOI, ORCID, venue, or peer-review status was invented.

## Proposed release tag

`v1.0.0-research-closeout`

Title: PNP Research Lab — Computational Complexity Research Campaign Closeout

Notes: `RELEASE_NOTES.md`. The tag was not created, because the author email is unresolved and a tag would record that email. The GitHub release was not created.

## Final public candidate HEAD

The tip commit is the one that adds this report, on `master`, with parent `501569708645759352429af7f82f37467b6b31e7` if no other commit intervenes. The full tip hash is recorded after the commit in the private audit file.

## Outstanding blockers

1. Choose one GitHub account and its noreply address. Rewrite author and committer emails in this public repository only. Do not rewrite the private master.
2. After that rewrite, put the chosen repository URL in `CITATION.cff`.
3. Create the local tag `v1.0.0-research-closeout` only after the email rewrite.
4. A separate authorization is still required before any remote, push, or GitHub release.

GitHub Actions remains deferred.

## What is not a blocker

Private master integrity, public `git fsck` before the engineering commit, removal of machine identifiers from public blobs, unchanged raw results, licenses, the non-destructive campaign writer, 28 passing tests, and the rebuilt Lean proofs.
