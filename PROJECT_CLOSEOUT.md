# Project closeout

Date: 2026-12-07. Status: **DORMANT — AVAILABLE FOR FUTURE RESEARCH.**

The SAT-backdoor research direction is closed. Phase 4 was not started. P versus NP is unresolved. No novel mathematical contribution is claimed.

This file is the closeout record. It does not replace the claims ledger. A statement below is only as strong as the ledger row it cites.

## Original research motivation

The laboratory was opened to study P versus NP under a neutrality constraint: neither P = NP nor P ≠ NP was assumed, and a faster or slower SAT solver on a finite sample was not to be treated as a resolution of either statement. The concrete path was the verification-to-discovery gap. Checking a candidate assignment to a CNF formula is polynomial. Finding an assignment, or proving that none exists, is the open problem.

The work stayed inside Boolean satisfiability. It built an isolated environment, a witness checker, a small set of classical solvers, a bounded experiment campaign, and one Lean development whose theorems are about that checker. It then asked whether published structural tractability results, in particular backdoors into polynomial-time classes, left a precise question that this laboratory could pursue. They did not, in the sense recorded in Phases 3 and 3B.

## Completed milestones and commits

The repository is local. `git remote -v` prints nothing. History is the five commits below, oldest first. `git fsck --no-progress` reported no problems on 2026-12-07, before this closeout commit.

| Commit | Subject | Role |
|---|---|---|
| `ac44d6b9e3cee36348ace8cf3ac4969552b6c01e` | Establish the isolated P versus NP research workspace | Environment, solvers, preregistration, Lean pin |
| `82563db422c5c25dad718c379c38811961608114` | Record the initial campaign, falsifications, and Lean axiom audit | E001–E006, H002, H003, H005 |
| `36a69961d2673fe954a137375fc9381147b2793c` | Record a machine-checked SAT verifier and its source-level quadratic bound | Phase 2 |
| `75640a5395f68a48b39575c96d2dc0993cfabe40` | Record the backdoor literature boundary and the elementary controls | Phase 3, NO-GO on R001–R005 |
| `b0d7e853ad0219a7cc5d5365c13481d9bdf21b16` | Record the logarithmic UP promise boundary and close that direction | Phase 3B, NO-GO accepted |

E001’s recorded `git_commit` field ends in `-DIRTY`. Those result files appeared during the run. The dirty flag is that appearance, not an edit to the solvers.

| Milestone | Closeout reading |
|---|---|
| M0 Environment | PASS. Conda environment `pnp-research` is present and was not modified at closeout. Lean is pinned to `leanprover/lean4:v4.30.0`. Mathlib is pinned at `c5ea00351c28e24afc9f0f84379aa41082b1188f`. No global `elan default` was set. |
| M1 Foundations | PARTIAL. Cook 1971, Karp 1972, Cook–Reckhow 1979, and the Razborov–Rudich preprint were read, with the OCR and collation limits in `literature/SOURCE_REGISTER.md`. Levin 1973, Baker–Gill–Solovay 1975, and Aaronson–Wigderson 2008 were not opened. |
| M2 Baseline | PASS. The preregistered campaign finished in 0.535 seconds and about 65 MB, one worker, no timeout. Results are empirical. |
| M3 Hypothesis discovery | PASS as a falsification exercise. H002, H003, and H005 were falsified. They are not discoveries. |
| M4 Formal development | PASS for the verifier equivalence and the source-level quadratic bound. C020 was not obtained. |
| M5 Breakthrough assessment | Not started. No candidate proof of P = NP or P ≠ NP existed. The campaign ends on the NO-GO decisions D018 and D019. |
| Phase 3 | CLOSED, NO-GO, accepted. |
| Phase 3B | CLOSED, NO-GO, accepted as commit `b0d7e853ad0219a7cc5d5365c13481d9bdf21b16`. |

## Established mathematical results

These are published theorems that were read, or direct substitutions into those theorems. They were not proved in this repository.

- P ⊆ NP, and SAT in P implies P = NP (C001, C002). SAT is NP-complete under the reductions that were read (C003).
- Relativization and the natural-proofs barrier, in the forms recorded as C004–C006. The unread papers named in those rows were not opened.
- 2-SAT and Horn-SAT are polynomial on their syntactic classes (C007, C008). The classical algorithm papers were not re-opened. The implementations are tests, not proofs.
- A satisfying assignment can be recovered with O(n) correct SAT decision queries, and those queries are not a polynomial-time algorithm (C021).
- A supplied strong backdoor of size `k` into a polynomial class evaluates in `2^k p(N)` (C024). Strong Horn detection is `O(2^k N)` and strong 2-CNF detection is `O(3^k N)`, so the slice `k = O(log N)` is polynomial for those two classes (C025). Weak Horn and weak 2-CNF detection are W[2]-hard.
- Strong and weak detection for unit propagation, pure literals, and both are W[P]-complete, with brute force `O(2^k n^{k+α})` (C026). On the promise that the strong unit-propagation backdoor has size at most `c log₂ N`, that bound is deterministic quasipolynomial time (C027).
- That promise problem has polynomial yes-witnesses and polynomial no-witnesses in the sense defined in `theory/complexity/BACKDOOR_CERTIFICATE_COMPLEXITY.md` (C028). Unrestricted SAT is not placed in NP ∩ coNP.
- An unsatisfiable CNF with a strong unit-propagation backdoor of size `k` has a tree-like resolution refutation of size `O(2^k N)` (C029). The converse was not proved.
- A polynomial-time many-one reduction from SAT into that promise class would put NP in quasipolynomial time (C030). Hemaspaandra and Narváez, Theorems 3.5 and 3.6 in the inspected arXiv HTML, are the published size thresholds for the related easy-finder statements.

## Machine-checked theorems and their scope

The Lean 4.30.0 development is `formal/PNPFormal`. No `sorry` or `admit` is present in the Lean sources. The saved axiom printout is `verification/axiom_audits/print_axioms.txt`.

| Theorem | What it says | What it does not say |
|---|---|---|
| `empty_clause_unsat`, `contradictory_units_unsat` | An empty clause is false. The units `(x)` and `(¬x)` are not jointly true. Axiom: `propext`. | Nothing about complexity classes. |
| `verify_iff_satisfies`, and the empty-formula, empty-clause, wrong-length, and out-of-range consequences | `verify` accepts exactly the total in-range assignments that satisfy every clause under sequential lookup. Axioms: `propext`, `Quot.sound`. | Nothing about search, and nothing about P or NP. |
| `verifyWork_quadratic` | In the sequential bit-cost model of `theory/complexity/SAT_VERIFIER_COMPLEXITY.md`, `verifyWork ≤ (inputBits + 1)^2`. Axioms: `propext`, `Quot.sound`. | This is not Mathlib `TM2ComputableInPolyTime`. There is no TM2 program, no tape encoding of CNF, and no simulation. |

C017, C018, and C019 are these theorems. C020 remains unresolved.

## Negative results and rejected hypotheses

- H002, falsified. Unit propagation plus pure-literal elimination does not decide every CNF. The unsatisfiable example is the 2-CNF `(x ∨ y) ∧ (¬x ∨ y) ∧ (x ∨ ¬y) ∧ (¬x ∨ ¬y)`. Phase 3 did not change that falsification. The same formula is decided by the existing 2-SAT solver (C022).
- H003, falsified. The eight preregistered 8-variable random 3-CNFs do not have primal treewidth at most 2. The widths were 6 or 7.
- H005, falsified. Forward chaining without the Horn guard returns UNSAT on the satisfiable formula `(x ∨ y) ∧ (¬x)`.
- H001, a polynomial-time 3-SAT claim, was not pursued and was not established.
- H004 stays an empirical statement about the E001 sample. It is not the Lean bound.
- R001–R005 were rejected as research targets. Strong Horn and 2-CNF backdoors of size `O(log N)` are already polynomial. Heterogeneous Horn ∪ 2-CNF backdoors, backdoor depth at constant depth, and backdoor DNFs are published. Decision D018.
- The logarithmic strong unit-propagation promise problem was investigated in Phase 3B and closed by D019. The accepted NO-GO is this closeout. The direction is not reopened by renaming it.

Finite controls in `results/raw/phase3_controls.json` and `scripts/phase3b_chain_check.py` are checks of small formulas. They are not asymptotic theorems. The chain check shows that one explicit family has minimum strong unit-propagation backdoor size equal to its length for lengths 2, 3, and 4. Those lengths do not separate linear size from `O(log N)`, and the general lower bound was not proved.

## Unresolved questions

- C010. Whether P = NP.
- C011. Whether P ≠ NP.
- C020. Whether this verifier is polynomial-time in the sense of Mathlib `TM2ComputableInPolyTime`.
- Whether the promise problem “strong unit-propagation backdoor of size at most `c log₂ N`” is in deterministic polynomial time. Phase 3B classified this as not resolved by the literature that was obtained. That classification is not a proof that the question is open. It is also not a reason to keep the direction active. The known upper bound is quasipolynomial, and an NP-hardness proof of the usual kind would put NP in quasipolynomial time.
- The converse of C029: a polynomial tree-like resolution refutation does not, on the argument written here, imply a logarithmic unit-propagation backdoor. No infinite-family counterexample was proved.
- Several sources named in the register were not opened. Their absence is an access or scope limit, not a result.

## Literature access limitations

The source register is the inventory. In particular:

- Gaspers and Szeider, “Backdoors to Satisfaction Continued”, Computer Science Review, volume 60, article 100868, 2026, DOI `10.1016/j.cosrev.2025.100868`. The abstract and the TU Wien repository record were read. The record describes a seven-page article. The article body was not retrieved. No theorem from that paper is used. A later reading could contain a statement about the logarithmic unit-propagation slice. Until that text is in hand, the slice is not resolved by the literature this laboratory obtained, and it is not declared open.
- Levin 1973, Baker–Gill–Solovay 1975, and Aaronson–Wigderson 2008 were not opened. C004 and C006 cite the surveys that cite them.
- Alekhnovich and Razborov 2008 was not opened. The W[P] consequence used in Phase 3B is de Rezende’s Theorem 1.1(iii), which she presents as a simpler proof of their result. Her publications page corrects the published ETH wording of the LAGOS paper; both the ECCC statement and that correction are recorded.
- Haken 1985 was not opened. No resolution lower bound was re-proved.
- Aspvall–Plass–Tarjan and Dowling–Gallier were not opened. Horn and 2-CNF linearity are cited from Nishimura, Ragde, and Szeider.
- The Buss–Nordström text that was read is a reviewer draft, `ProofComplexityChapter_June17.pdf`, not a finished journal edition.
- Cook 1971 and Karp 1972 were read from scans with OCR damage on some lines.

## Deferred claim C020

C020 asks for a Mathlib `TM2ComputableInPolyTime` theorem for the SAT witness verifier. It needs a TM2 program, a tape encoding of CNF, and a step-count simulation. The identity machine in Mathlib does not supply them. `verifyWork_quadratic` is a source-level operation count in an explicit sequential cost model. Decision D016 forbids treating that count as the Turing-machine theorem. C020 stays unresolved. A future TM2 proof would still be a statement about this checker, not a statement that P = NP.

The pigeonhole UNSAT formalization was also deferred, by D017, and was not started.

## Reasons for the final NO-GO

D018 and D019 are the decisions. The Principal Investigator accepted the Phase 3B NO-GO.

R001–R005 restate published detection theorems for Horn, 2-CNF, heterogeneous unions, depth, and backdoor DNFs. The logarithmic strong Horn and 2-CNF slices are already in P because the published dependence on `k` is single-exponential.

The remaining unit-propagation promise problem is in deterministic quasipolynomial time by Szeider’s bound. Polynomial certificates exist on both sides of the promise and do not decide it. W[P]-completeness does not settle the logarithmic slice. Resolution-automatability lower bounds quantify over all unsatisfiable formulas and were not shown to apply inside the promise class. A routine NP-hardness proof would put NP in quasipolynomial time. No polynomial algorithm was found, and no technique for producing one was identified. That gap is not a research program for this laboratory.

A faster SAT solver would not prove P = NP. A slower one would not prove P ≠ NP. Finite samples do not establish asymptotic complexity. Exponential work inside preprocessing remains exponential. A new name for a published technique is not a contribution. A machine-checked theorem still has to be read for what it says.

## Conditions under which research could legitimately be reopened

The environment, toolchain, sources, evidence, bibliography, and git history stay in place so that a later session can read them. Reopening requires a new decision-log entry. The following are the conditions. None of them is an authorization.

- The full text of Gaspers and Szeider, Computer Science Review 60 (2026), article 100868, is obtained, and that text contains a theorem that either places the logarithmic strong unit-propagation promise problem in deterministic polynomial time or proves a conditional lower bound that applies to that promise class rather than to unbounded-parameter detection or to all of tree-like resolution. The ledger would be updated. A polynomial algorithm in that paper would be recorded as prior art, not as a reason to reimplement it.
- A proposed question is stated precisely, the closest published theorem is identified from a text that has been read, and the question is not R001–R005, not the closed logarithmic unit-propagation promise problem, and not a change of vocabulary for either.
- C020 is authorized on its own, as a TM2 formalization of this verifier, with the understanding that success would not resolve P versus NP.
- The pigeonhole certificate deferred by D017 is separately authorized, with the same understanding.

Work that only writes another SAT solver, reruns E001–E006, or treats a finite timing as a complexity result does not meet these conditions.

## What was preserved

The Conda environment `pnp-research` was listed and not altered. Other Conda environments were not touched. The Lean pin, Mathlib pin, `src/`, tests, `results/raw/`, bibliography, source register, and git history were left in place. No package was installed. No experiment was run for this closeout. Nothing was published and no remote was added.

## Integrity check at closeout

Checked on 2026-12-07 before writing this file: five commits as listed; no remote; `git fsck --no-progress` silent; `formal/PNPFormal/lean-toolchain` contains `leanprover/lean4:v4.30.0`; Mathlib revision `c5ea00351c28e24afc9f0f84379aa41082b1188f`; Conda environment `pnp-research` present; raw results `E001` through `E006`, `H002`, and `phase3_controls.json` present; axiom printout present and limited to `propext` and `Quot.sound`; no `sorry` or `admit` in the Lean sources. The temporary integrity script used for that check is not part of the campaign record.
