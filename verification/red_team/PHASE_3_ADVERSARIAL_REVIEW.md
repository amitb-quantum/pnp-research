# Phase 3 adversarial review

Reviewer role: try to make the Phase 3 write-up claim more than the papers and the JSON support.

## What survives the review

The H002 unsatisfiable formula is a 2-CNF. The new run agrees: `two_sat` returns UNSAT, and unit propagation plus pure-literal elimination returns UNKNOWN. The original falsification of H002 is unchanged. The additional sentence is that this counterexample does not resist the 2-SAT algorithm. That sentence is a correction of a possible misreading. It is not a new lower bound.

The eight signed 3-clauses are unsatisfiable by exhaustive search of all 8 assignments. They have no unit and no pure literal. They are not Horn and not 2-CNF. The singleton `{x}` is a strong 2-CNF-backdoor: both residuals are the same four binary clauses on the other two variables, and 2-SAT reports UNSAT on each. Deleting one clause leaves a satisfiable formula. The reconstructed witness `x = y = z = false` passes `verify_assignment`. These are exercises in the definitions. They are not theorems about asymptotic complexity.

The conditional bound `T_detect + 2^k p(N)` matches Williams, Gomes, and Selman together with Nishimura, Ragde, and Szeider's Theorem 4. The distinction between `2^{O(k)} N^{O(1)}` and a tower in `k`, and between FPT and the slice `k = O(log N)`, is arithmetically checked in the foundations note against the functions printed in those papers.

## What had to be corrected before this review

The first reconstruction of the seven-clause witness was wrong. The 2-SAT implementation assigns every variable in `num_vars`, including a backdoor variable that no longer occurs in the residual, using the order of strong components. Updating the residual assignment on top of the backdoor assignment overwrote `x`. Independent verification then failed. The script was changed so the backdoor bits are written last. The JSON in the repository is the corrected run, in which verification returns true. A review that quoted the first failure as a mathematical counterexample would be quoting a bug.

## Places the write-up could still overreach

The Gaspers et al. branching-set size 5 is taken from a citation inside the backdoor-DNF paper, not from a re-derivation of the AAAI proofs. The survey says this. Treating "single-exponential" as a number copied from the AAAI paper itself would be false. The conclusion that `k = O(log N)` is polynomial for Horn ∪ 2-CNF depends on that citation. If the citation were wrong, the FPT label from the AAAI abstract would remain, and the particular claim that the logarithm slice is polynomial would need the actual `f`. Fixed-parameter tractability with an unspecified `f` does not imply the logarithm slice is polynomial. The foundations note already says that. The Horn ∪ 2-CNF logarithm sentence in the survey should be read as conditional on the cited branching size of 5.

The 2024 depth abstract, in the manuscript that was retrieved, swaps the classical citations for linear-time Horn and linear-time 2-CNF relative to Nishimura, Ragde, and Szeider. The survey does not copy the swapped sentence into its own citations. A later reader who cites the abstract without checking will repeat the swap.

Schaefer's Theorem 2.1 was read. The proof was not. The six conditions are used only as Schaefer stated them.

The 2025 Computer Science Review survey was not opened. A theorem that lives only there is invisible to this review. The residual logarithmic unit-propagation question might be settled in that survey or elsewhere. The report therefore refuses to call the question open. It says the opened documents do not settle it.

Haken 1985 was not opened. R004 does not claim a re-proved resolution lower bound.

No Lean proof of the backdoor bound was attempted. C020 was not advanced. An operation-count inequality for `verifyWork` remains an operation count.

The control script is not a backdoor detector for general formulas. The deletion search was run at `k = 1` on two formulas of three variables. Its node count is a trace of that call, not a timing study of Theorem 3.

Finite exhaustive checks do not establish asymptotic complexity. Solver agreement on these formulas does not bear on P versus NP.

## Recommendation

The five named directions overlap the papers that were read. Starting a solver, a new experimental campaign, or a renamed backdoor algorithm would not be a mathematical contribution. The residual slice question is real as a gap in the documents that were opened and is not, on that evidence alone, a justified laboratory program.
