# Hypotheses

These statements were written before the baseline campaign. Status lines that say "not yet run" must be updated from the raw JSON, not from expectation.

## H001 — unrestricted polynomial time

Statement. There exists a constant k and a uniform deterministic Turing machine that decides 3-SAT in at most n^k + k steps on every encoded formula of length n.

Status. UNRESOLVED after the initial campaign. No candidate algorithm was proposed or run. The campaign does not bear on this statement.

Barrier note. Any eventual proof would have to be checked against relativization, natural proofs, and algebrization. This repository does not contain such a proof.

This is not the selected investigation. It is recorded so the open problem stays visible and is not replaced by an easier problem.

## H002 — propagation decides every CNF

Statement. Unit propagation and pure-literal elimination, with no branching, return SAT or UNSAT on every CNF.

Domain. Every CNF, including 2-CNF.

Falsification, fixed before the run. A preregistered formula on which the propagation-only procedure returns UNKNOWN, while exhaustive search returns SAT or UNSAT.

Status. FALSIFIED by the run recorded in `results/raw/H002.json`. See `proofs/counterexamples/H002_propagation.md`.

If it fails, the failure shows only that this procedure is not a decision method for every CNF. It does not separate P from NP. The procedure can still decide some formulas, including implication chains and contradictory units.

## H003 — a finite treewidth claim

Statement. Every formula from `random_k_sat(n=8, m=34, width=3)` with seed in {0,1,2,3,4,5,6,7} has primal-graph treewidth at most 2.

Domain. Those eight formulas only.

Status. FALSIFIED. E004 computed elimination widths 7, 6, 7, 7, 6, 7, 7, 7. See `proofs/counterexamples/H003_treewidth.md`. The failure is only for these eight seeds.

## H004 — verification versus enumeration

Statement. On each satisfiable instance in the E001 preregistration, the verifier's literal inspections are at most the encoding size, and the exhaustive solver's assignment count is recorded separately.

Status. EMPIRICAL and RESTRICTED to the E001 instances and to this verifier and this enumerator. On the four satisfiable instances the verifier inspected 30, 46, 67, and 49 literals, while exhaustive search stopped after 35, 24, 17, and 289 assignments. Those search counts are early exits, not 2^n. The two unsatisfiable instances were fully enumerated (2 and 4 assignments). This does not prove that every search algorithm is slower than verification. The Phase 2 Lean bound is a separate statement about `verifyWork` only. It does not upgrade this row.

## H005 — forward chaining without the Horn restriction

Statement. The forward-chaining procedure remains correct for every CNF if the Horn-clause guard is removed.

Status. FALSIFIED. On `(x ∨ y) ∧ (¬x)`, exhaustive search returned SAT and unguarded chaining returned UNSAT. See `proofs/counterexamples/H005_horn_guard.md`.

A spurious UNSAT answer would falsify H005 and would still say nothing about whether some other algorithm decides SAT in polynomial time.
