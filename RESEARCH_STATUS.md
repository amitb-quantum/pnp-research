# Research status

**DORMANT — AVAILABLE FOR FUTURE RESEARCH.**

Updated at closeout, 2026-12-07. The SAT-backdoor direction is closed. The record is `PROJECT_CLOSEOUT.md`.

Code commit for the campaign, in this public history: `ac44d6b9e3cee36348ace8cf3ac4969552b6c01e`.
The `git_commit` field inside `results/raw/` still stores the private commit id written at campaign time. That private id is not an object in this repository. See `docs/release/PUBLIC_RELEASE_PROVENANCE.md`. Some result files append `-DIRTY` because result files appeared during the run, not because the solvers were edited.
Phase 2 began from `82563db422c5c25dad718c379c38811961608114`. Both objects are commits.

| Milestone | Status | Note |
|---|---|---|
| M0 Environment | PASS | Conda `pnp-research`, Python 3.12, SAT/SMT smoke checks, local git, reproducibility files, caps in `config/resource_limits.yaml` |
| M1 Foundations | PARTIAL | Cook 1971 (author scan, OCR limits), Karp 1972 (CMU course PDF, OCR limits), Cook–Reckhow 1979, and the Razborov–Rudich preprint were read. Levin 1973, Baker–Gill–Solovay 1975, and Aaronson–Wigderson 2008 were not opened |
| M2 Baseline | PASS | Tests passed again (25). The original campaign finished in 0.535 seconds and about 65 MB, one worker. Results are empirical. No new campaign was run |
| M3 Hypothesis discovery | PASS | Five hypotheses were written before the run. H002, H003, and H005 were falsified. They are not discoveries. H001 is untouched. H004 remains a finite observation and is not the Lean bound |
| M4 Formal development | PASS for the verifier and a quadratic step bound | `verify_iff_satisfies` and `verifyWork_quadratic` build. `Steps.lean` (D025, C031) proves a step-counted copy of `verify` computes `verify` in at most `(inputBits + 2)^2` steps; checked on Lean 4.32.2, pinned 4.30.0 rebuild pending. A Turing-machine proof was not obtained. See C020 |
| M5 Breakthrough assessment | NOT STARTED | No candidate proof exists. The campaign ends on the accepted NO-GO. M5 is not implied by dormancy |
| Phase 3 structural review | CLOSED, NO-GO | Backdoor literature read. Controls in `results/raw/phase3_controls.json`. No new tractable family |
| Phase 3B logarithmic UP promise | CLOSED, NO-GO, accepted | Quasipolynomial upper bound already published. Direction closed. Survey body of Gaspers and Szeider 2026 not obtained |
| Campaign | DORMANT — AVAILABLE FOR FUTURE RESEARCH | Closeout recorded. No Phase 4. No new hypothesis |

P versus NP is open in this repository.

No novel mathematical contribution is claimed. The falsified hypotheses are failures of restricted procedures. The Lean theorems check a verifier and an operation count. The Phase 3 and Phase 3B statements are theorems that were read, or substitutions into those theorems. They are not a separation or a collapse. Reopening requires a new decision-log entry and the conditions in `PROJECT_CLOSEOUT.md`. Decision D021 prepares a local publication candidate and does not reopen the campaign.
