# Changelog

## 1.2.1-plain-language

- Added a plain-language summary at the top of the README: what P versus NP asks, why it matters and why it is hard, what this project did, and what it achieved. No research content changed.

## 1.2.0-step-count

- Added `formal/PNPFormal/PNPFormal/Steps.lean`: a step-counted copy of the verifier, `verifyC`, with three theorems. `verifyC_result` proves it returns exactly `verify`. `verifyC_steps_le_verifyWork` proves its step count is at most `verifyWork + clauses.length`. `verifyC_steps_quadratic` proves it is at most `(inputBits + 2)^2`. Recorded as C031 and D025.
- This closes the gap stated in 1.1.0 between the hand-written `verifyWork` and the verifier. C020, a Turing-machine theorem, remains unresolved.
- Updated the README, `theory/complexity/SAT_VERIFIER_COMPLEXITY.md`, the claims ledger, the research status, the Mathlib audit, the `Cost.lean` docstrings and the axiom printout.
- Developed with Lean 4.32.2. Confirmed on the pinned Lean 4.30.0 with `scripts/verify_proofs.sh`: the build succeeded and the axiom printout was unchanged (D026).

## 1.1.0-presentation

- Reframed the README around the research workflow and the decision to stop, with P versus NP as the motivating question. Replaced the executive summary, principal findings and abstract with two short sections.
- Stated in the README, the claims ledger (C019) and the `Cost.lean` docstrings that `verifyWork` is defined independently of `verify`, so `verifyWork_quadratic` is not by itself a running-time theorem for the verifier. Corrected the `encClauses` docstring, which described one bit per literal index instead of its binary length.
- Relabelled H002, H003 and H005 as pipeline sanity checks. Their records are unchanged.
- Moved the four publication and provenance reports to `docs/release/` with an index.
- Recorded the change as decision D024. No experiment, result file, proof or research conclusion changed.

## 1.0.0-research-closeout

- Replaced the README executive summary with the reviewed public wording.
- Corrected present-tense statements that a logarithmic strong unit-propagation backdoor plus a polynomial-time finder implies P = NP. That implication needs an NP-hard family. A restricted promise class alone does not establish it. Hemaspaandra and Narváez, Theorems 3.5 and 3.6 in the inspected arXiv HTML, were not renumbered and no new theorem was added.
- Stated the preregistered H002 hypothesis and its falsification rule, and named the recorded H003 numbers as primal graph treewidths. Described `inputBits` as the implemented binary encoding of each literal index. Qualified the enumeration off the promise: a missing small strong unit-propagation backdoor does not by itself force rejection.
- Recorded, as an elementary consequence of the existing promise-certificate definitions, that a polynomial-time promise-preserving many-one reduction from unrestricted SAT into the promise problem would yield NP = coNP as well as the already recorded quasipolynomial consequence. No such reduction is claimed.
- Prepared the public history. Machine identifiers were removed. Commit identifiers therefore differ from the private research repository.
- Directed campaign reproduction output to `results/reproductions/<run-id>/` so `results/raw/` is left unchanged.
- Adopted MIT for original code and CC BY 4.0 for original documentation and named research artifacts.

## 0.6.0

- Prepared a public-facing README, citation file, contribution note, and third-party notice. Research status is unchanged: dormant, NO-GO.
- Stopped the environment recorder from writing a local username, hostname, or GPU identifier. Older commits still contain the original record.
- Did not create a remote, apply a license, or start Phase 4.

## 0.5.0

- Closed the campaign. Status is DORMANT — AVAILABLE FOR FUTURE RESEARCH. The closeout record is `PROJECT_CLOSEOUT.md`.
- No new hypothesis, experiment, package, or publication.

## 0.4.0

- Reviewed the logarithmic strong unit-propagation promise problem against Hemaspaandra and Narváez, the restarts paper, Beame and Pitassi, de Rezende, and Carenini and de Rezende.
- Recorded a quasipolynomial decision procedure by substitution into Szeider's bound, polynomial certificates for both answers on the promise class, and a polynomial tree-like refutation for the unsatisfiable side.
- Classified the polynomial-time question as not resolved by the available literature, and closed the SAT-backdoor direction. The 2026 Gaspers–Szeider survey body was not obtained. Phase 4 was not started.

## 0.3.0

- Reviewed strong and weak backdoors, deletion backdoors, heterogeneous classes, backdoor depth, and backdoor DNFs against the papers that could be retrieved.
- Recorded the conditional bound `T_detect + 2^k p(N)` and the distinction between fixed-parameter tractability and the slice `k = O(log N)`.
- Re-checked the H002 formulas and the eight signed 3-clauses. The H002 unsatisfiable example is a 2-CNF. A supplied size-1 strong 2-CNF-backdoor decides the eight-clause formula.
- Classified R001–R005 as already solved, established, or insufficiently defined. No Phase 4 campaign was authorized.

## 0.2.0

- Machine-checked the SAT witness verifier: acceptance is equivalent to a total, in-range, satisfying assignment, including empty clauses, empty formulas, wrong lengths, and index boundaries.
- Proved a quadratic operation-count bound for that verifier in an explicit sequential bit-cost model. This is not a `TM2ComputableInPolyTime` theorem.
- Recorded SAT self-reducibility and a verification-to-discovery survey as literature, not as new results.
- Read Cook 1971, Karp 1972, Cook–Reckhow 1979, and the Razborov–Rudich preprint, with the source limits stated in the register. Levin 1973, Baker–Gill–Solovay, and Aaronson–Wigderson 2008 remain unread.
- Fixed `scripts/verify_proofs.sh` so the axiom audit path is the repository root after `lake` changes directory.

## 0.1.0

- Created the isolated project, Conda environment, and local git repository.
- PyEDA 0.29.0 was dropped from the required install after GCC 15 failed to compile its Espresso extension. See `optional-pip.txt`.
- Implemented CNF, an independent verifier, exhaustive search, DPLL, 2-SAT, Horn-SAT, and adapters.
- Preregistered E001–E006 and H002 before execution.
- Ran the campaign. H002, H003, and H005 were falsified. No timeout. No claim about P versus NP.
- Built `formal/PNPFormal` on Lean 4.30.0 against Mathlib `v4.30.0` at `c5ea003`. Two Boolean lemmas depend only on `propext`.
