# Structural research candidates

Each direction from the Phase 3 charge is stated, compared with a theorem that was read, and classified. No direction is promoted to a preregistered hypothesis. H001 is not among them and was not attacked.

## R001 — formulas that become Horn or 2-CNF after polynomial simplification

Statement. For which explicitly defined infinite families does a deterministic polynomial-time procedure produce a Horn formula or a 2-CNF, without defining the family as "the inputs on which the procedure succeeds"?

Closest theorem. Nishimura, Ragde, and Szeider, Theorems 2, 3, and 4. Strong Horn-backdoor detection is `O(2^k N)` and strong 2-CNF-backdoor detection is `O(3^k N)`. Satisfiability is then at most `2^k` linear-time solves. On the slice `k = O(log N)` both bounds are polynomial. Schaefer's Theorem 2.1 already classifies the base classes. Dreier, Ordyniak, and Szeider, Corollary 20, add constant backdoor depth.

Known counterexamples. H002 shows that unit propagation and pure-literal elimination do not perform this reduction for every CNF. The eight signed 3-clauses are a second finite control: propagation does nothing, and the formula is neither Horn nor 2-CNF until a variable is assigned. A clause of width `n` has strong 2-CNF-backdoor size at least `n - 2`.

Novelty. None for the logarithmic strong-backdoor slice. Defining the family as the set of formulas with strong Horn-backdoor size `O(log N)` restates Theorems 2 and 4.

Assumptions. The simplification is assignment of a strong backdoor, or deletion of the same variables. Empty-clause detection changes the detection complexity (Dilkina, Gomes, and Sabharwal, Theorem 1).

Proof obligations if one insisted on a new family. Name the family by a syntactic property that does not mention the algorithm. Prove it is not one of Schaefer's polynomial cases and not a bounded strong backdoor, bounded backdoor depth, or bounded backdoor DNF into those cases. Then prove membership and satisfiability.

Barriers. Schaefer's dichotomy for fixed constraint languages. The FPT algorithms above. A family that includes arbitrary 3-CNF is the unrestricted problem.

Falsification. Exhibit one formula in the alleged family that is not reduced to Horn or 2-CNF, or show that the family is identical to a class already decided by one of the cited algorithms.

Effort. Not estimated as a research project. The natural formulations are already solved.

Classification. ALREADY SOLVED for strong Horn and strong 2-CNF backdoors of size `O(log N)`, and for constant backdoor depth. FALSIFIED as a reading of H002 in which resistance to propagation was treated as resistance to 2-SAT. The H002 unsatisfiable formula is itself a 2-CNF.

## R002 — adaptive discovery without enumerating every candidate set

Statement. Can local clause structure choose the next variable so that the search tree is the Nishimura tree, or a backdoor tree, or a backdoor DNF, rather than the set of all `k`-subsets?

Closest theorems. Nishimura, Ragde, and Szeider, Theorems 2 and 3: the branch is a violating literal, not an arbitrary subset. Ordyniak, Schidler, and Szeider: backdoor DNFs, with evaluation linear in the number of terms once the DNF is known. Dilkina, Gomes, and Sabharwal, 2014: probing and learning-sensitive backdoors. Szeider: if the local rule is only unit propagation or pure literals, finding a small strong backdoor is W[P]-complete.

Known counterexamples. Any procedure that calls a complete SAT solver to score the next variable can hide an exponential search inside that call. The 2014 paper's Satz-Rand measurements are upper bounds from completed runs.

Novelty. None in the proposal "use the violating clause to branch". That is Theorem 2.

Assumptions. The base class has a local obstruction of bounded size. Horn has two positive literals. 2-CNF has three literals in some clause. Unit propagation does not offer an obstruction of that kind, which is why its detection complexity jumps.

Proof obligations. A new rule would need a new FPT proof or a new hardness proof. A rule whose correctness proof calls SAT as an oracle is not a polynomial algorithm.

Barriers. W[2]-hardness of weak detection. W[P]-completeness of propagation backdoors. NP-hardness and coNP-hardness after empty-clause detection.

Falsification. Show that the proposed rule enumerates an XP search, or that its correctness assumes a SAT oracle.

Effort. A comparison, which is this document, rather than a new algorithm.

Classification. ALREADY SOLVED as a description of the published search trees. A version that uses a SAT oracle is not a well-defined polynomial procedure. Classification of that version: INSUFFICIENTLY DEFINED until the oracle's cost is written into the runtime.

## R003 — what an efficient verifier supplies

Statement. Which properties of a polynomial-time witness checker constrain the search for a witness?

Closest theorems. The Phase 2 checker accepts a total assignment if and only if it satisfies the formula, with a quadratic sequential cost. Williams, Gomes, and Selman: the object that reduces search is a backdoor for a sub-solver, not a trace of a checker that is only run on a full assignment. Cook and Reckhow: short proofs are a different certificate, equivalent to NP being closed under complementation when every tautology has one.

Known counterexamples. One rejected assignment does not identify a backdoor. The eight-clause formula has a size-1 strong 2-CNF-backdoor, and the Phase 2 checker does not compute that set. It only accepts or rejects a completed assignment. Information-theoretically the clauses are the whole instance, so the checker's input is not missing a secret. Computationally, reading those clauses in verification order is not the Nishimura search.

Novelty. None. The distinction between checking a witness and finding one is the definition of NP used in this laboratory since Phase 1.

Assumptions. The checker is the Phase 2 function, or any checker that does not branch on a backdoor.

Proof obligations. None proposed. A claim that the checker's internal reads yield a small backdoor is false for this checker, because the reads are determined by the supplied assignment and the clause list, and the algorithm returns a Boolean.

Barriers. Self-reducibility still costs `O(n)` decision queries. An oracle can hide exponential work. Natural proofs, as read in Phase 2, block one route from circuit structure to a superpolynomial circuit lower bound.

Falsification. Already available: run the checker on a satisfying assignment of the seven-clause control. It accepts the assignment and does not output the backdoor `{x}`.

Effort. No further formalization is required to reject the claim.

Classification. ESTABLISHED as a negative statement about this verifier. The positive search problem is the backdoor-detection problem, which is classified in R001 and R002.

## R004 — superpolynomial cost for a named restricted procedure

Statement. For which explicitly defined procedure and which explicit infinite family is the procedure's running time superpolynomial, without concluding P ≠ NP?

Closest theorems. Szeider's procedures `up`, `pl`, and `up+pl` are polynomial and incomplete. They do not use superpolynomial time; they give up. Cook and Reckhow relate short proofs to NP versus coNP. A resolution lower bound, if granted from the literature, limits proof systems that are simulated by resolution. Haken 1985 was not opened, so no specific resolution lower bound is claimed as re-read.

Known counterexamples. H002 and the eight-clause control are finite incompleteness witnesses for propagation. They are not asymptotic time lower bounds. The infinite family of disjoint copies of the H002 unsatisfiable 2-CNF is decided in polynomial time by the 2-SAT algorithm and is not decided by propagation. That is incompleteness of propagation, and it is polynomial for 2-SAT.

Novelty. An incompleteness proof for unit propagation on 2-CNF is not new. A superpolynomial lower bound for a named DPLL variant on a named family belongs to proof complexity and was not re-established here. Generalizing either statement to P ≠ NP is not valid.

Assumptions. The procedure must be fixed before the family is built. "CDCL" is not yet a single procedure: learned-clause policies differ, as the 2014 learning-sensitive definition shows.

Proof obligations. Name the branching rule, the restart policy, and the clause-deletion policy. Then prove a superpolynomial bound for that policy on an explicit family. Separately, show that some other algorithm, at least 2-SAT or Horn-SAT on their classes, is not covered by the bound.

Barriers. Cook and Reckhow's simulation fact. An unread pigeonhole lower bound is not a barrier this laboratory has checked.

Falsification. A polynomial run of the named procedure on the alleged hard family, or a discovery that the family was already inside a Schaefer class.

Effort. A proof-complexity project. Option B, a machine-checked pigeonhole certificate, remains deferred and would not separate P from NP even if completed.

Classification. ESTABLISHED that propagation is incomplete. UNRESOLVED AFTER LITERATURE REVIEW as a re-verified superpolynomial lower bound, because the resolution papers that would carry it were not opened. Not a license to assert P ≠ NP.

## R005 — components in different tractable classes

Statement. If each connected component is Horn or 2-CNF, is satisfiability polynomial, and is that the same question as the whole formula being Horn or the whole formula being 2-CNF?

Closest theorems. A conjunction is satisfiable exactly when every component is. Components are computable from the incidence graph in polynomial time. If each component is already Horn or already 2-CNF, solve it with the corresponding linear-time algorithm. The formula need not be globally either class. Gaspers, Misra, Ordyniak, Szeider, and Živný, Theorem 1, is the harder case in which the components are not yet in those classes, but one shared set of variables has every assignment landing in the union. Their example `F_n` has homogeneous backdoors of linear size and a heterogeneous backdoor of size 1. Dreier, Ordyniak, and Szeider define depth by taking the maximum over components after each assignment.

Known counterexamples. `F_n`, as printed in the AAAI text. The seven-clause control is a single component. After assigning `x` false it happens to be both Horn and 2-CNF; after assigning `x` true it is 2-CNF and not Horn. That is one strong 2-CNF-backdoor, not a heterogeneous union that was required for correctness. The Horn observation on one branch is accidental and was checked in the JSON.

Novelty. None. Global membership is strictly stronger than componentwise membership, and both cases are classical once each piece is inside a Schaefer class. The mixed-backdoor case is the 2014 heterogeneous theorem.

Assumptions. The component relation is variable incidence. A different graph can join components that do not share variables. The claim has to name the graph.

Proof obligations. None for the componentwise Schaefer case. A new theorem would need a union of classes whose strong-backdoor detection is not already FPT or W-hard in Gaspers et al.

Barriers. Their Theorem 2: some heterogeneous unions are W[2]-hard.

Falsification. A component that is 3-CNF-complete under the incidence relation, offered as if the split had made it tractable.

Effort. Reading, which is the survey.

Classification. ALREADY SOLVED.

## Residual question, not adopted

The documents that were opened do not contain a theorem that places satisfiability of CNF formulas with strong unit-propagation backdoor size `O(log N)` in P, nor a theorem that proves that slice NP-hard. Szeider's Theorem 1 is W[P]-completeness for the parameterized problem at every `k`. His brute-force bound is quasipolynomial on the logarithmic slice and not polynomial. Those two statements do not finish the slice.

This is not recorded as a discovery that the slice is open. It is recorded because the published statements leave a gap, and because a failed search is not a proof of openness. It is not a laboratory hypothesis. A positive answer would be an algorithm for a restricted promise, not a proof that P = NP. A negative answer strong enough to be NP-hardness of the slice would be a parameterized-complexity result of a kind this laboratory has not prepared to prove. Phase 4 is not authorized to start on it.

Classification. UNRESOLVED AFTER LITERATURE REVIEW. Not POTENTIALLY NOVEL. No construction or partial algorithm is claimed.
