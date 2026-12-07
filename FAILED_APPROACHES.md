# Failed approaches

## Refused before any timing data

- A finite SAT solve is not a proof that P = NP.
- A finite hard instance is not a proof that P ≠ NP.
- A Z3 or PySAT unsatisfiable answer is not, by itself, a checked proof certificate. In E002 the small pigeonhole formulas were also enumerated exhaustively, and that is the certificate those particular rows use. The solver rows are still labeled `solver-reported-unsat`.

## H002, falsified

Unit propagation and pure-literal elimination do not decide every CNF.

On `(x ∨ y) ∧ (¬x ∨ y) ∧ (x ∨ ¬y) ∧ (¬x ∨ ¬y)` the propagation-only solver returned UNKNOWN and exhaustive search returned UNSAT after checking 4 assignments.

On `(x ∨ y) ∧ (¬x ∨ y) ∧ (x ∨ ¬y)` propagation returned UNKNOWN and exhaustive search returned SAT.

DPLL with branching decided both. The failure is of this restricted procedure. Write-up: `proofs/counterexamples/H002_propagation.md`.

The same procedure did decide the length-12 implication chain and the contradictory unit pair. A procedure can be useful and still fail a universal claim.

## H005, falsified

Unguarded forward chaining returned UNSAT on `(x ∨ y) ∧ (¬x)`. Exhaustive search returned SAT. The Horn guard correctly refused the formula instead of answering. Write-up: `proofs/counterexamples/H005_horn_guard.md`.

## H003, falsified

The claim that eight specific random 3-CNFs have primal treewidth at most 2 is false. The widths were 6 or 7. Write-up: `proofs/counterexamples/H003_treewidth.md`.

## Not attempted

No polynomial-time algorithm for unrestricted 3-SAT was proposed. H001 was not "failed" by an experiment, because no experiment can finish that question. It remains unresolved.
