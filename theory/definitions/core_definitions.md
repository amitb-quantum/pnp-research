# Core definitions

These definitions follow Stephen Cook's official Clay problem statement, which was read in full on 2026-12-06. They are the working definitions of this laboratory. They are not yet a Lean formalization of the classes P and NP. Mathlib is not assumed to contain that formalization.

## Languages and machines

Fix a finite alphabet Σ with at least two symbols. Σ* is the set of finite strings over Σ. A language is a subset of Σ*.

A deterministic Turing machine has a finite set of states, a finite tape alphabet, and a transition function. On each input it has one computation. It accepts if that computation reaches the accepting state. The running time t_M(w) is the number of steps, or infinity if it does not halt. The worst-case time on inputs of length n is the maximum of t_M(w) over those inputs.

Cook's polynomial bound: there exists a constant k such that for every n, the worst-case time is at most n^k + k.

P is the class of languages accepted by some Turing machine that runs in polynomial time.

Cook notes that the same class arises, up to polynomial changes in the time bound, for a wide family of deterministic models. A result that depends on the exact tape alphabet, or on treating a RAM instruction on huge integers as one step, is not using this robustness honestly.

## NP by certificates

A checking relation R(w, y) is polynomial-time when the language of strings w#y that satisfy R is in P.

A language L is in NP when there exists a constant k and a polynomial-time checking relation R such that, for every string w,

w is in L if and only if there exists a string y with |y| ≤ |w|^k and R(w, y).

P is contained in NP: ignore the certificate and decide membership directly. The converse is the open question. Cook's problem statement is: Does P = NP?

The answer for alphabets of size at least 2 does not depend on the particular alphabet, because strings can be binary-encoded in polynomial time. Cook separately notes that the unary case is also open and might in principle differ. This laboratory works with the standard binary case.

## Decision and search

The decision problem for SAT asks whether a propositional formula has some satisfying assignment.

The search problem asks for the assignment, or for a report that none exists.

Cook records the standard relationship: for an NP-complete problem, search reduces to decision. For SAT, if a decision procedure says the formula is satisfiable, substitute True for the next variable and ask again; if that branch is unsatisfiable, substitute False. After one query per variable, the bits of a witness have been recovered. The reduction makes polynomially many calls. It is polynomial-time only if the decision procedure is polynomial-time. Implementing the reduction on top of an exponential decision procedure, which this repository does, does not place search in P.

## NP-complete

L1 polynomial-time many-one reduces to L2 when there is a polynomial-time function f such that x is in L1 exactly when f(x) is in L2.

L is NP-complete when L is in NP and every language in NP reduces to L in this sense.

Cook's proposition, as stated in the official problem text: if an NP-complete language is in P, then P = NP. The proof is the transitivity of polynomial-time reductions together with P ⊆ NP. This laboratory treats that proposition as established literature, not as a result it has reproved from the 1971 paper. The 1971 paper was not opened in this session.

SAT is the set of satisfiable propositional formulas. 3-SAT is the set of satisfiable CNF formulas in which every clause has three literals. Cook states that both are NP-complete. A deterministic polynomial-time algorithm for either unrestricted problem would place P equal to NP. A proof that either problem has no deterministic polynomial-time algorithm would separate the classes.

## What this repository actually decides

The programs in `src/pnp_research` decide concrete CNF instances, or they refuse, or they time out. A timeout is not an unsatisfiability proof. A run on n ≤ 12 is not an asymptotic classification.

2-SAT and Horn-SAT are restricted families. Their polynomial algorithms are classical. Reimplementing them does not say anything about 3-SAT except that the restriction matters: the same code refuses a clause that leaves the family.

## Related classes, stated only as orientation

These are not developed formally in the initial campaign.

- coNP contains the complements of NP languages. Tautology is the standard coNP-complete example in Cook's statement. NP = coNP would collapse a statement equivalent, under Cook and Reckhow's theorem as cited by Cook, to the existence of a proof system with polynomial-size proofs of every tautology. That theorem's paper was not opened here.
- BPP is polynomial time with two-sided bounded error. Cook's statement records that P ⊆ BPP and that equality was a live question when he wrote; later derandomization theorems are not re-proved here.
- BQP is the class of languages decided by a uniform family of polynomial-size quantum circuits with bounded error. It is not known to contain NP-complete problems. Shor's factoring algorithm does not decide SAT. Grover's search uses O(2^{n/2}) queries for an unstructured n-bit search space. Neither algorithm is a classical polynomial-time SAT algorithm, and neither is installed or run in the initial campaign.
- A pseudo-polynomial algorithm is polynomial in the numeric magnitude of an input integer, which can be exponential in the number of bits. Subset Sum has that shape. It is not a polynomial-time algorithm in Cook's sense.
- Parameterized tractability, including SAT on graphs of fixed treewidth, is a restricted-family statement. A bound that depends on the parameter is not a polynomial bound for unrestricted SAT.

## Cost accounting used by the code

The exhaustive solver counts assignments it evaluates. The verifier counts literals it reads. Gaussian elimination counts bit operations, not word operations on growing integers. These counters are instrumentation. They are not a Turing-machine step count, and they are not a lower bound for other algorithms.
