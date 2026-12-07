# Hypotheses

These statements were written before the baseline campaign. Status lines that say "not yet run" must be updated from the raw JSON, not from expectation.

## H001 — unrestricted polynomial time

Statement. There exists a constant k and a uniform deterministic Turing machine that decides 3-SAT in at most n^k + k steps on every encoded formula of length n.

Status. UNRESOLVED. No candidate algorithm is proposed. A finite solver benchmark cannot support or refute this statement.

Barrier note. Any eventual proof would have to be checked against relativization, natural proofs, and algebrization. This repository does not contain such a proof.

This is not the selected investigation. It is recorded so the open problem stays visible and is not replaced by an easier problem.

## H002 — propagation decides every CNF

Statement. Unit propagation and pure-literal elimination, with no branching, return SAT or UNSAT on every CNF.

Domain. Every CNF, including 2-CNF.

Falsification, fixed before the run. A preregistered formula on which the propagation-only procedure returns UNKNOWN, while exhaustive search returns SAT or UNSAT.

Status. Not yet run. Selected investigation. See `hypotheses/under_review/H002.yaml`.

If it fails, the failure shows only that this procedure is not a decision method for every CNF. It does not separate P from NP. The procedure can still decide some formulas, including implication chains and contradictory units.

## H003 — a finite treewidth claim

Statement. Every formula from `random_k_sat(n=8, m=34, width=3)` with seed in {0,1,2,3,4,5,6,7} has primal-graph treewidth at most 2.

Domain. Those eight formulas only.

Status. Not yet run. The claim is small enough to decide by computing elimination width for all eight graphs. A result on eight graphs does not extend to all 3-CNF formulas.

## H004 — verification versus enumeration

Statement. On each satisfiable instance in the E001 preregistration, the verifier's literal inspections are at most the encoding size, and the exhaustive solver's assignment count is recorded separately.

Status. Not yet run. The first half is a property of this verifier's implementation. The second half is a count for one algorithm. Together they do not prove that search is harder than verification for every algorithm.

## H005 — forward chaining without the Horn restriction

Statement. The forward-chaining procedure remains correct for every CNF if the Horn-clause guard is removed.

Status. Not yet run. E005 compares the unguarded procedure with exhaustive search on one non-Horn formula, `(x ∨ y) ∧ (¬x)`.

A spurious UNSAT answer would falsify H005 and would still say nothing about whether some other algorithm decides SAT in polynomial time.
