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

| D011 | Run the preregistered campaign as one worker, 10-second solver cap | Completed in 0.535 seconds and about 65 MB. No timeout occurred |
| D012 | Treat H002, H003, and H005 as falsified only after the JSON existed | Done. Counterexample notes cite the raw files |
| D013 | Pin Mathlib at the commit Lake resolved for tag `v4.30.0` | `c5ea00351c28e24afc9f0f84379aa41082b1188f` in `lake-manifest.json`. Global elan default unchanged |
| D014 | Do not promote the Boolean Lean lemmas to a statement about P or NP | `#print axioms` shows only `propext` for the Phase 1 lemmas. Scope written in `verification/axiom_audits/MATHLIB_AUDIT.md` |
| D015 | Proceed with Option A only | Machine-check the verifier and a source-level polynomial bound. Do not start Option B. Do not search for a polynomial-time 3-SAT algorithm |
| D016 | Classify `verifyWork_quadratic` as an operation count, not as a Turing-machine theorem | Mathlib's `TM2ComputableInPolyTime` needs a program, an encoding, and a simulation that this phase did not build. `Quot.sound` in the new printout is a kernel axiom, not a custom SAT axiom |
| D017 | Phase 3 is a literature and control review of backdoors. TM2 and pigeonhole formalization stay deferred | The authorized question is whether a small set of decisions leaves a residual formula in a known polynomial class. Unrestricted search for a 3-SAT algorithm stays unauthorized |
| D018 | NO-GO for Phase 4 on R001–R005 | Those directions are the published backdoor theorems for Horn, 2-CNF, heterogeneous unions, depth, and DNFs. The logarithmic unit-propagation slice is not adopted as a hypothesis |
| D019 | NO-GO for the logarithmic strong unit-propagation promise problem, and close the SAT-backdoor direction | Phase 3B. The slice is in deterministic quasipolynomial time by Szeider's bound. NP-hardness would put NP in quasipolynomial time. W[P]-completeness and resolution automatability do not transfer. No polynomial algorithm and no applicable conditional lower bound were found. The 2026 survey body was not obtained. That gap is not a research program. Phase 4 stays unauthorized |
| D020 | Formally close the campaign. Status is DORMANT — AVAILABLE FOR FUTURE RESEARCH | The Phase 3B NO-GO is accepted. `PROJECT_CLOSEOUT.md` is the record. Conda, Lean, sources, evidence, bibliography, and local history stay. No replacement hypothesis, no Phase 4, no publication. Reopening requires a new decision and the conditions in the closeout |
| D021 | Prepare a local publication candidate. Do not open a remote and do not push | The principal investigator authorized documentation, a public-release audit, and local files only. Research stays closed. Licenses stay proposed until a later decision. History is not rewritten in this step |
| D022 | Build the public candidate in a separate repository | The private master is not rewritten. Public history drops machine identifiers, so its commit ids differ. MIT and CC BY 4.0 are adopted for the scopes in `LICENSING.md`. Author email replacement is blocked until one GitHub noreply address is selected. No remote is configured |
| D023 | Use the GitHub account `amitb-quantum` for the public candidate | The approved noreply address is `213222756+amitb-quantum@users.noreply.github.com`. The intended URL is `https://github.com/amitb-quantum/pnp-research`. The repository is not created in this decision. No remote is configured |
| D024 | Revise the public presentation. No research change | Following an external AI review (Claude, Anthropic). The README is reframed around the workflow and the decision to stop. The record now states that `verifyWork` is not derived from `verify`, so C019 is an inequality about a hand-written cost model. H002, H003 and H005 are relabelled as pipeline sanity checks. Release audits moved to `docs/release/`. No experiment, result file, proof or conclusion changed. Status stays DORMANT |
