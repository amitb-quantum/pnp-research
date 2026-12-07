# Search and decision

For CNF-SAT, a complete decision procedure yields a witness by self-reducibility.

Let φ be a CNF on variables x1, …, xn. If the decision procedure says φ is unsatisfiable, there is no witness. If it says φ is satisfiable, form φ[x1 = true] by adding the unit clause (x1). If that formula is satisfiable, keep the value and continue. If it is unsatisfiable, keep x1 = false. After n variables, the collected assignment satisfies φ whenever the decision procedure is correct and complete.

The implementation is `pnp_research.reductions.search_decision.search_via_decision`. It makes n + 1 calls when the formula is satisfiable, and it checks the assignment with the independent verifier.

The reduction is polynomial in the number of calls and in the cost of writing down each extended formula. The total time is polynomial only when each call is polynomial. Calling the exhaustive solver is a correct illustration and an exponential algorithm.

This is the relationship Cook describes in the official problem statement. It is not a new reduction.
