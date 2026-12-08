# Publication readiness report

This file is the earlier preparation audit. The clearance decision is in `FINAL_PUBLIC_RELEASE_REPORT.md`.



Date: 2026-12-07. Scope: local publication preparation. The research campaign remains closed. No remote was created and nothing was pushed.

## Executive summary

The repository can be shown to the principal investigator as a publication candidate. The scientific record is intact: P versus NP is unresolved, Phase 4 was not started, and the status remains DORMANT — AVAILABLE FOR FUTURE RESEARCH.

It is not ready to push. Licenses are proposed and not adopted. The author website is included in the README subject to confirmation. Every research commit records a personal email address in its author field. Older commits still contain a machine record with a local username, a hostname, and a GPU device identifier. Removing those from history would change the seven research commit hashes and was not done.

**CONDITIONALLY READY — APPROVAL OR REMEDIATION REQUIRED**

## Publication audit findings

The audit covered the seven commits on `master`, the tracked tree, and a content search of those commits. It did not scan other repositories or home directories.

No API credentials, authentication tokens, passwords, private keys, or private correspondence were found by a pattern search of tracked text. No PDF papers or textbooks are tracked. No restricted third-party dataset is tracked. Lean build caches are gitignored. A search of the Lean sources found no `sorry` and no `admit`.

The following items are real and are not printed here:

- All seven commits use the author name Amit Brahmbhatt and one email address. That address does not appear in file contents. It will become public if the history is pushed. Confirm that this address is acceptable, or approve a history rewrite before any push.
- `reproducibility/system_info.txt` in the historical commits records a local username, a hostname, a filesystem summary, and a GPU UUID. The working copy of that file has been replaced with a redacted note. `scripts/verify_environment.sh` no longer writes those fields. The old blob remains reachable from the seven research commits.
- `reproducibility/pip-freeze.txt` contains an editable install path under the local home directory. `reproducibility/environment-resolved.yml` contains a Conda prefix under that home directory. Both also contain public conda-forge build paths. They were left unchanged because they are the original environment record.
- `results/raw/` files record `git_commit` values ending in `-DIRTY` for the reason already stated in `RESEARCH_STATUS.md`. That is not a secret.

`git fsck --no-progress` produced no output during this check. `git rev-list --count HEAD` was 7 before the publication commit. There is no remote.

## Proposed GitHub repository metadata

Do not create the repository until this report is approved.

| Field | Proposal |
|---|---|
| Name | `pnp-research` |
| Title | PNP Research Lab: An AI-Assisted Investigation into Computational Complexity |
| Description | Reproducible AI-assisted computational complexity research exploring P versus NP, SAT backdoors, machine-checked verification, and the limits of efficient solution discovery. |
| Author | Amit Brahmbhatt |
| Affiliation | Quantum Clarity LLC |
| Research status | DORMANT — AVAILABLE FOR FUTURE RESEARCH |
| Scientific status | P versus NP remains unresolved. No novel mathematical contribution is claimed. |

Suggested topics: `p-vs-np`, `computational-complexity`, `theoretical-computer-science`, `boolean-satisfiability`, `sat-solvers`, `formal-verification`, `lean4`, `mathlib`, `z3`, `proof-complexity`, `parameterized-complexity`, `ai-assisted-research`, `reproducible-research`, `negative-results`, `research-integrity`.

No badge was added. A useful later check, not added here, would be a GitHub Actions workflow on Ubuntu that creates the Conda environment from `environment.yml`, installs the package, and runs `python -m pytest`, plus a separate job that installs the pinned Lean toolchain and runs `scripts/verify_proofs.sh`. The Lean job needs a Mathlib cache and was not tested in CI. Do not advertise either job until it has gone green.

## README section inventory

`README.md` replaces the short laboratory note. A word count of the file is about 6,000 words. The required sections did not fit the 2,000–3,000 word band without dropping theorems, citations, or the NO-GO record.

| Section | Present |
|---|---|
| Opening and abstract, as specified | Yes |
| A. Research motivation, including the essay as context | Yes |
| B. Understanding P versus NP, with the Clay link | Yes |
| C. Research architecture, Mermaid diagram of implemented parts | Yes |
| D. Technology stack, installed versus benchmarked | Yes |
| E. Research methodology | Yes |
| F. Milestones, report links, seven commit ids | Yes |
| G. Experiments, scoped 0.535 s and 65 MB, three counterexamples | Yes |
| H. Lean statements and the operation-count limitation | Yes |
| I. Backdoors and the conditional evaluation bound | Yes |
| J. The promise problem and the unread 2026 survey | Yes |
| K. Closeout, D018–D020, reopen conditions | Yes |
| L. Reproduction commands that exist in the tree | Yes |
| M. Directory guide | Yes |
| N. Human and AI contributions | Yes |
| O. Limitations | Yes |
| P. References, inspected versus abstract-only | Yes |
| Q. Citation policy and proposed licenses | Yes |

Internal relative links in the README were checked: 50 links, 0 missing paths. External URLs were not fetched again during this pass.

## License recommendation

Adopt two licenses, and do not apply either to third-party material.

- MIT for original Python, original Lean, and original scripts, copyright Amit Brahmbhatt, 2026. Proposed text: `publication/PROPOSED_LICENSE_MIT.txt`.
- Creative Commons Attribution 4.0 International for original research documentation. The legal code stays at the Creative Commons URL. Proposed pointer: `publication/PROPOSED_LICENSE_CC-BY-4.0.txt`.

Exclusions: conda and pip packages, Lean, Mathlib, PySAT, Z3, and the papers cited in `literature/`. This repository does not vendor those sources. `THIRD_PARTY_NOTICES.md` says so. No root `LICENSE` file was added, because adoption is still a decision.

`CITATION.cff` names Amit Brahmbhatt, Quantum Clarity LLC, version 0.5.0, and date 2026-12-07, which is the campaign closeout date. It has no DOI, no ORCID, no venue, no peer-review flag, and no repository URL. The website is not in the citation file. It appears once in the README, marked as subject to confirmation.

## Third-party attribution assessment

Synthetic CNFs and the campaign JSON are original. Literature notes paraphrase and cite; they do not include paper PDFs. Mathlib is pinned, not committed. PyEDA is absent. Nothing in the tree should be described as a redistribution of a solver's source.

## Historical Git privacy assessment

History was not rewritten.

If the principal investigator accepts the author email and the historical machine record, the branch can be pushed as-is after the license decision. The redacted `system_info.txt` will be the file readers see at the tip. `git log -p` will still show the earlier version.

If that disclosure is not acceptable, the remediation is a history rewrite with a tool such as `git filter-repo`, replacing the historical system record and the local paths in the environment exports, then rewriting the commit table in the README to the new hashes. That rewrite needs a separate approval. It should be done before the first push. It should not be done by amending the research commits in place without that approval.

## Test and formal verification outcomes

On 2026-12-07, in the existing `pnp-research` environment on the original machine:

- `python -m pytest` reported `25 passed in 0.32s`.
- `bash scripts/verify_proofs.sh` reported `Build completed successfully` and rewrote the axiom audit in place. `git diff` showed no change to `verification/axiom_audits/print_axioms.txt`.
- Printed dependencies are unchanged: `propext` for the Phase 1 Boolean lemmas; `propext` and `Quot.sound` for `verify_iff_satisfies` and `verifyWork_quadratic`.
- C010 and C011 remain unresolved. C020 remains unresolved. D018, D019, and D020 are unchanged. D021 records this preparation and does not reopen the campaign.

The 0.32 second figure is the publication test run. The 0.535 second and 65.402 MB figures remain the original campaign summary. The baseline campaign was not rerun, because that command overwrites `results/raw/`.

## Reproducibility limitations

Commands were checked in the original environment, not from a clean checkout and not on another operating system. A cold `lake build` will download Mathlib at the pinned revision. `make baseline` is not a read-only check. `make test` assumes Miniforge at `$HOME/miniforge3`. Cross-platform behavior is untested.

## Files prepared for publication

- `README.md`
- `CITATION.cff`
- `THIRD_PARTY_NOTICES.md`
- `CONTRIBUTING.md`
- `PUBLICATION_READINESS_REPORT.md`
- `publication/PROPOSED_LICENSE_MIT.txt`
- `publication/PROPOSED_LICENSE_CC-BY-4.0.txt`
- `.gitignore` entries for `.env` files and private-key filenames
- Redacted `reproducibility/system_info.txt`
- `scripts/verify_environment.sh`, so a later environment check does not rewrite the machine identifiers
- Decision D021, changelog 0.6.0, and one status sentence stating that preparation does not reopen the work

## Files requiring exclusion or remediation

No tracked file needs to be deleted before a review by the principal investigator.

Before a public push, decide:

1. Whether to adopt the two proposed licenses.
2. Whether the website link stays in the README.
3. Whether the author email may be public.
4. Whether the historical machine record may remain in older commits.

Until those four decisions are recorded, do not push.

## Final Git status

At the time this report was written, the publication files were uncommitted local changes on `master`, parent `7422a68f6ae96e7068166ac473c0cdef9094576b`. There was no remote. The publication commit is the next local commit and is not itself one of the seven research commits.

## Proposed release commit

Subject: Prepare the dormant record for a possible public release.

The commit adds the reader-facing documents, the proposed license texts, and the redacted environment note. It does not change solvers, proofs, raw results, or the NO-GO.

## Outstanding principal investigator decisions

- Approve or reject the MIT and CC BY 4.0 split, and name any files that should stay unlicensed.
- Confirm or remove the website link.
- Accept the author email in history, or approve a rewrite.
- Accept the historical machine record, or approve a rewrite before the first push.
- Choose the public repository URL, then add it to `CITATION.cff`.
- Authorize creation of a remote and a push in a separate decision. This report does not authorize either.

## Conclusion

**CONDITIONALLY READY — APPROVAL OR REMEDIATION REQUIRED**
