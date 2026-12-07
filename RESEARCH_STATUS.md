# Research status

Updated after the initial campaign and the Lean build, 2026-12-06.

Code commit for the campaign: `ae05a2de49b8d786e94fc05359b233bec984c93b`.
E001 recorded that commit. Later result files were written during the run, so their `git_commit` field ends in `-DIRTY`. The dirty flag is the appearance of those output files, not an edit to the solvers.

| Milestone | Status | Note |
|---|---|---|
| M0 Environment | PASS | Conda `pnp-research`, Python 3.12, SAT/SMT smoke checks, local git, reproducibility files, caps in `config/resource_limits.yaml` |
| M1 Foundations | PARTIAL | Official Cook statement read and used. Three barriers summarized from that statement and from Aaronson's 2017 survey. Cook 1971, Karp 1972, Levin 1973, Baker–Gill–Solovay, and Razborov–Rudich were not opened |
| M2 Baseline | PASS | Tests passed (25). Campaign finished in 0.535 seconds and about 65 MB, one worker. Results are empirical |
| M3 Hypothesis discovery | PASS | Five hypotheses were written before the run. H002 was falsified. H003 and H005 were falsified by preregistered checks. H001 is untouched. H004 is a finite observation |
| M4 Formal development | PASS for a narrow lemma | Lean 4.30.0 project builds. Two Boolean theorems depend only on `propext`. They are not theorems about P or NP |
| M5 Breakthrough assessment | NOT STARTED | No candidate proof exists |

P versus NP is open in this repository.

No credible new mathematical insight beyond established results was produced. The falsified hypotheses are failures of restricted procedures, which is what those procedures were already expected to do by classical theory. Reproducing that on explicit formulas is a check of the code, not a new separation or collapse.
