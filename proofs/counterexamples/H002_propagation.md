# H002 falsified

Hypothesis. Unit propagation together with pure-literal elimination decides every CNF, with no branching.

Preregistered in `hypotheses/under_review/H002.yaml` before the run. Raw output: `results/raw/H002.json`. Code commit `ac44d6b9e3cee36348ace8cf3ac4969552b6c01e`.

## Counterexamples

Both formulas use variables `x = 1` and `y = 2`. Neither has a unit clause or a pure literal, so the propagation-only procedure cannot assign a variable.

Unsatisfiable:

```text
(x ∨ y) ∧ (¬x ∨ y) ∧ (x ∨ ¬y) ∧ (¬x ∨ ¬y)
```

Propagation returned UNKNOWN. Exhaustive search checked all 4 assignments and returned UNSAT.

Satisfiable:

```text
(x ∨ y) ∧ (¬x ∨ y) ∧ (x ∨ ¬y)
```

Propagation returned UNKNOWN. Exhaustive search returned SAT. One witness is `x = true`, `y = true`.

## What this does not say

The procedure still decides some formulas. On the length-12 implication chain it returned SAT without branching. On the contradictory unit pair it returned UNSAT. H002 claimed the procedure decides every CNF. Two formulas refute that universal claim.

This is not a lower bound on SAT. DPLL with branching decided both counterexamples. So did exhaustive search.
