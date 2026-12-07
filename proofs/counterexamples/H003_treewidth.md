# H003 falsified on its stated domain

Hypothesis. Every formula produced by `random_k_sat` with 8 variables, 34 clauses, width 3, and seed in 0..7 has primal-graph treewidth at most 2.

E004 computed the exact elimination width of each primal graph. The widths were 7, 6, 7, 7, 6, 7, 7, 7. Every value is greater than 2, so the finite claim is false.

Each of those eight graphs was connected. The claim was only about these eight seeds. Its failure does not by itself prove that treewidth is unbounded for every larger random 3-CNF, and it does not say anything about the complexity of SAT on graphs of small treewidth.

The positive restricted statement remains the classical one, not a theorem of this laboratory: SAT is polynomial-time for each fixed treewidth bound, by dynamic programming on a tree decomposition, and that bound's dependence on the treewidth is what keeps the result from applying to unrestricted SAT. This session did not re-prove that algorithm.
