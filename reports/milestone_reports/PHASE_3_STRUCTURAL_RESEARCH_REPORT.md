# Phase 3 — structural tractability

Date: 2026-12-07. Phase 2, commit `36a69961d2673fe954a137375fc9381147b2793c`, stays accepted on the terms already stated. Claim C020 is unresolved. The quadratic operation count is not a TM2 theorem. The TM2 verifier and the pigeonhole formalization stay deferred. No breakthrough claim is made. P versus NP stays open.

## Decision

NO-GO for a Phase 4 investigation of R001–R005.

The mathematical question in the charge, whether a small set of decisions can leave a residual formula in a polynomial-time class, is the backdoor question of Williams, Gomes, and Selman (2003). For Horn, 2-CNF, and the heterogeneous union Horn ∪ 2-CNF, detection and evaluation are already classified. The logarithmic-size slice of the strong Horn and strong 2-CNF problems is polynomial time because the published functions are `O(2^k N)` and `O(3^k N)`. Repeating that statement in new vocabulary would not be a result.

One gap is recorded and is not adopted as a hypothesis. The opened documents do not settle whether CNF formulas whose smallest strong unit-propagation backdoor has size `O(log N)` are decidable in polynomial time. Szeider's theorem is W[P]-completeness for general `k`, and his brute-force bound is quasipolynomial on that slice. W[P]-completeness does not answer the slice. A search that failed to find a later paper is not a proof that no such paper exists. The 2025 survey "Backdoors to satisfaction continued" was not opened. This laboratory should not start a campaign on the slice.

## What was read

Full text, for the definitions and theorems cited:

- Williams, Gomes, and Selman, IJCAI 2003.
- Nishimura, Ragde, and Szeider, SAT 2004.
- Szeider, DLL subsolvers, TU Wien PDF, DOI `10.1007/s10817-005-9007-9`.
- Dilkina, Gomes, and Sabharwal, Cornell PDF on backdoor detection, and the AMAI 2014 journal version on dynamic sub-solvers and learning.
- Gaspers, Misra, Ordyniak, Szeider, and Živný, AAAI 2014 text, including the heterogeneous example and the named theorems. The branching-set size 5 is a citation from the later DNF paper, not a re-derived proof.
- Dreier, Ordyniak, and Szeider, JCSS 2024, author manuscript of "SAT backdoors: Depth beats size".
- Ordyniak, Schidler, and Szeider, backdoor DNFs, journal text and the IJCAI 2021 text.
- Schaefer, STOC 1978, Theorem 2.1 and conditions (a)–(f). The proof was not rechecked.
- Cook and Reckhow 1979, already read in Phase 2.

Not opened: Haken 1985; the 2025 Computer Science Review survey beyond a search snippet; Dowling–Gallier; Aspvall–Plass–Tarjan.

The survey is `literature/STRUCTURAL_TRACTABILITY_SURVEY.md`. The comparison table is `literature/PRIOR_ART_MATRIX.md`. The runtime accounting is `theory/complexity/BACKDOOR_COMPLEXITY_FOUNDATIONS.md`.

## Controls

Original results were not edited. The new run is `scripts/phase3_controls.py`, output `results/raw/phase3_controls.json`.

The H002 unsatisfiable formula `(x ∨ y) ∧ (¬x ∨ y) ∧ (x ∨ ¬y) ∧ (¬x ∨ ¬y)` is a 2-CNF. Exhaustive search reports UNSAT after 4 assignments. The 2-SAT solver reports UNSAT. Unit propagation and pure-literal elimination report UNKNOWN, with no unit and no pure literal. Horn-SAT refuses the formula because `(x ∨ y)` has two positive literals. Resistance to propagation does not survive contact with the 2-SAT algorithm. The satisfiable three-clause variant is also a 2-CNF, and 2-SAT reports SAT.

The eight signed 3-literal clauses on three variables are unsatisfiable. Exhaustive search examines 8 assignments. There is no unit and no pure literal. The formula is neither Horn nor 2-CNF, and both specialized solvers return ERROR rather than a decision. The supplied set `{x}` is a strong 2-CNF-backdoor. Each of the two assignments leaves four binary clauses, and 2-SAT reports UNSAT on each, so the formula is unsatisfiable. The deletion search at parameter 1, which is the Nishimura branch on a clause of width 3, returns `{x}` after one variable trial. That trace is not a benchmark.

Deleting `(x ∨ y ∨ z)` leaves a satisfiable formula. Propagation still does nothing. The same supplied backdoor decides it. The branch `x = false` is 2-CNF and, on this particular residual, also Horn; 2-SAT returns SAT. The branch `x = true` is 2-CNF, not Horn, and 2-SAT returns UNSAT. The witness `x = y = z = false` passes the independent verifier. The first draft of the script overwrote `x` with a filler bit from the residual solver. That failure was a bug. The stored JSON is the corrected run.

These controls explain what H002 did not show. They do not show a new tractable family.

## Directions

| Direction | Classification |
|---|---|
| R001, polynomial simplification into Horn or 2-CNF | ALREADY SOLVED for strong backdoors of size `O(log N)`, by Nishimura, Ragde, and Szeider. FALSIFIED if read as "H002 resists every hybrid with 2-SAT" |
| R002, adaptive discovery | ALREADY SOLVED as the published search trees and backdoor DNFs. A SAT-oracle version is INSUFFICIENTLY DEFINED |
| R003, verifier structure yields search | ESTABLISHED negative for the Phase 2 checker |
| R004, superpolynomial cost of a named restricted procedure | ESTABLISHED that propagation is incomplete. A re-read resolution lower bound was not produced |
| R005, heterogeneous components | ALREADY SOLVED, both for components already in Schaefer classes and for strong backdoors into Horn ∪ 2-CNF |

The candidate file is `hypotheses/STRUCTURAL_RESEARCH_CANDIDATES.md`. The adversarial notes are `verification/red_team/PHASE_3_ADVERSARIAL_REVIEW.md`.

## External review prompt

The residual slice is not a Phase 4 proposal. The prompt is here so that an independent reader can check whether the gap is already filled.

> Let `F` be a CNF formula of length `N`. Let `k(F)` be the size of a smallest strong backdoor into the unit-propagation sub-solver of Szeider, "Backdoor Sets for DLL Subsolvers". Consider the promise problem: given `F` and a constant `c`, with the promise `k(F) ≤ c log_2 N`, decide whether `F` is satisfiable. Szeider proves W[P]-completeness of detection for unbounded `k`, and gives a brute-force bound `O(2^k n^{k+α})`. Does any published theorem put this promise problem in P, or prove it NP-hard? Please cite the theorem and separate it from W[P]-completeness, which does not by itself answer the logarithmic slice. Please also say if "Backdoors to satisfaction continued", Computer Science Review, DOI `10.1016/j.cosrev.2025.100868`, settles it. Do not treat a literature miss as a proof of openness.

## Resources

The existing Conda environment, Ubuntu distribution, Lean pin, and local git repository were kept. No package was installed. No GPU, paid API, remote repository, or publication was used. The only new computation was the control script on four formulas of at most three variables, plus the two backdoor evaluations. It finished in about a second, on one process, inside the memory cap.

Phase 4 is not started.
