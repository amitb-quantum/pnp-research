# H005 falsified

Hypothesis. Forward chaining remains a correct SAT algorithm on every CNF if the requirement that every clause is Horn is dropped.

Counterexample, from the preregistered E005 boundary check:

```text
(x ∨ y) ∧ (¬x)
```

Exhaustive search returned SAT. The assignment `x = false`, `y = true` satisfies both clauses.

With the Horn guard, the solver returned ERROR and did not claim a result. The clause `(x ∨ y)` has two positive literals, so the formula is not Horn.

Without the guard, forward chaining forced `x` true because `(x ∨ y)` has no negative literals, then the unit `(¬x)` looked contradicted, and the procedure returned UNSAT.

That UNSAT answer is spurious. The failure is confined to using a Horn algorithm outside its precondition. It is not evidence about the complexity of SAT.
