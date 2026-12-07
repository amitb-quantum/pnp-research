# Research status

Updated after Phase 2, 2026-12-06.

Code commit for the campaign: `ae05a2de49b8d786e94fc05359b233bec984c93b`.
E001 recorded that commit. Later result files were written during the run, so their `git_commit` field ends in `-DIRTY`. The dirty flag is the appearance of those output files, not an edit to the solvers.
Phase 2 began from `5ec26e633262a62cdbc81b6b622c5c826de19977`. Both objects are commits.

| Milestone | Status | Note |
|---|---|---|
| M0 Environment | PASS | Conda `pnp-research`, Python 3.12, SAT/SMT smoke checks, local git, reproducibility files, caps in `config/resource_limits.yaml` |
| M1 Foundations | PARTIAL | Cook 1971 (author scan, OCR limits), Karp 1972 (CMU course PDF, OCR limits), Cook–Reckhow 1979, and the Razborov–Rudich preprint were read. Levin 1973, Baker–Gill–Solovay 1975, and Aaronson–Wigderson 2008 were not opened |
| M2 Baseline | PASS | Tests passed again (25). The original campaign finished in 0.535 seconds and about 65 MB, one worker. Results are empirical. No new campaign was run |
| M3 Hypothesis discovery | PASS | Five hypotheses were written before the run. H002, H003, and H005 were falsified. They are not discoveries. H001 is untouched. H004 remains a finite observation and is not the Lean bound |
| M4 Formal development | PASS for the verifier and a source-level quadratic bound | `verify_iff_satisfies` and `verifyWork_quadratic` build. A Turing-machine proof was not obtained. See C020 |
| M5 Breakthrough assessment | NOT STARTED | No candidate proof exists. Phase 2 does not change that |

P versus NP is open in this repository.

No credible new mathematical insight beyond established results was produced. The falsified hypotheses are failures of restricted procedures. The new Lean theorems check a verifier and an operation count. They are not a separation or a collapse.
