# From an efficient verifier to a witness

Question, examined only as a literature review. Can structural information produced by an efficient SAT verifier be used to reduce the computational difficulty of finding a satisfying assignment?

This note does not start an experiment and does not propose an algorithm. H002, H003, and H005 are finite checks of restricted procedures. They are not discoveries.

## What the verifier supplies

The checker in `Verifier.lean` accepts a total, in-range assignment if and only if every clause contains a true literal. On a yes-instance it certifies one witness that was already in hand. On a no-instance, a rejected assignment certifies nothing about other assignments. Empty clauses, empty formulas, short lists, and an index equal to the declared variable count are all decided by that statement. None of those edge cases searches the assignment space.

An efficient checker is the verification half of NP. It does not, by itself, produce the witness. The search-to-decision note records the standard way to build a witness from a decision oracle, and why the oracle's cost remains.

## Constraint propagation

Unit propagation and pure-literal elimination infer forced literals from the clauses already present. When they close the formula they have found a witness or a contradiction. They do not close every formula.

H002 claimed that they decide every CNF. That claim is false. `results/raw/H002.json` contains two explicit counterexamples. The failure was the expected one: propagation is incomplete for unrestricted CNF. Reproducing it checks the code. It does not prove a lower bound, and it does not show that some other use of the same clauses is impossible.

The residual question that is still well-posed is narrower. After unit propagation, the residual formula is sometimes a 2-CNF or a Horn formula, both of which have classical polynomial-time algorithms on those restricted classes. The laboratory has not proved a classification of the infinite families for which the residual always lands in one of those classes. A classification that covered every CNF would be a polynomial-time algorithm for SAT, which is not a reasonable target for this question. A classification of a stated family that is not already known to be NP-complete would be a theorem about that family.

## Conflict-driven clause learning

MiniSat 2.2 and Glucose 3 were executed in E002. They agreed with exhaustive search on that small sample, including the pigeonhole instances whose unsatisfiability was also enumerated. Solver-reported unsatisfiability was labeled as such. The sample does not bound the worst-case time of clause learning.

Clause learning adds consequences of the input formula during search. The learned clauses can change the later search. They do not remove the search. No polynomial worst-case upper bound for this method is known to this laboratory, and none is claimed. A dedicated CDCL survey was not opened in this phase. The description above is limited to what the executed solvers do and to the logical role of a learned clause.

## Resolution and proof complexity

Cook and Reckhow, "The Relative Efficiency of Propositional Proof Systems" (1979), was read from the author's PDF at `http://www.cs.toronto.edu/~sacook/homepage/cook_reckhow.pdf`.

Definition 1.3: a proof system for a language `L` is a polynomial-time function onto `L`. It is polynomially bounded when every string in `L` has some preimage of polynomial length. Proposition 1.4: a nonempty language is in NP exactly when it has a polynomially bounded proof system in that sense. Putting this together with the preceding proposition in the paper, NP is closed under complementation if and only if the set of tautologies has a polynomially bounded proof system. The paper states that question, for conventional proof systems, as open, and conjectures that none of them is polynomially bounded.

Definition 1.5 and Proposition 1.6: if one proof system p-simulates another, polynomial boundedness transfers from the simulated system to the simulating system. A superpolynomial lower bound for a weak system therefore does not answer the question for a stronger system that the weak system does not simulate.

Haken's 1985 exponential resolution lower bound for the pigeonhole principle was not opened. It is not cited here as a re-read proof. Even a confirmed resolution lower bound would, by the simulation fact above, leave stronger systems untouched. That is the relevant limitation for the survey question. A verifier that emits a resolution refutation on unsatisfiable instances would still not be a polynomial-time decision procedure unless every formula had a short proof in a system the verifier can search. Cook and Reckhow conjecture that no conventional system has that property. The conjecture is not a theorem in the paper, and it is not a theorem here.

## Structural decomposition

Bounded treewidth is a known route by which some sparse constraint graphs become polynomial-time solvable. The primary algorithms were not opened in this phase, and they were not re-proved.

H003 claimed that eight specific 8-variable formulas have primal treewidth at most 2. E004 computed widths 6 or 7. That falsifies the finite claim. It says nothing about the general bounded-treewidth algorithms, and it is not a new width lower bound.

2-SAT by the implication graph, and Horn-SAT by forward chaining, remain polynomial on those syntactic restrictions. The implementations were tested against exhaustive search on a finite sample. The sample is not the proof of those classical theorems. Removing the Horn restriction makes forward chaining incorrect: H005 records a satisfiable two-clause formula on which the unguarded procedure returned unsatisfiable.

## Backbones and forced assignments

A backbone literal is one that takes the same value in every satisfying assignment. One decision query determines whether a particular literal is forced, by asking whether the formula plus the opposite unit is unsatisfiable while the formula itself is satisfiable. Repeating this for every variable is another `O(n)` oracle reduction. It is the same self-reducibility argument. The oracle's cost is still the cost of deciding SAT.

Unit propagation finds some forced literals without a SAT oracle, and misses others, as H002 shows. No theorem in this repository identifies a larger polynomial-time fragment of the backbone that decides an NP-complete family. Kilby, Slaney, Thiébaux, and Walsh on backbones were not opened.

## Boolean circuits

A Boolean circuit is another encoding of a finite constraint. Translating a circuit into a CNF, or a CNF into a circuit, moves the same search problem into another syntax when the translation is polynomial. This laboratory did not re-read a circuit-SAT completeness proof.

Razborov and Rudich, read from the 11 September 1999 preprint text at `https://www.karlin.mff.cuni.cz/~krajicek/rr.pdf`, is about proofs of circuit lower bounds rather than about SAT search. The preprint is not a line-by-line collation with Journal of Computer and System Sciences, volume 55, pages 24–35. Section 2 defines a natural combinatorial property by constructivity (the property of a truth table is in P relative to the length of the truth table) and largeness (the property holds for a `2^{-O(n)}` fraction of all functions), and usefulness against P/poly (every function with the property has superpolynomial circuit size). A natural proof against P/poly is one that exhibits such a property.

Theorem 4.1 states that there is no P/poly-natural proof against P/poly unless every polynomial-time generator from `k` bits to `2^k` bits has hardness at most `2^{k^{o(1)}}`. Equivalently, a generator harder than that bound rules these natural proofs out. Section 4.1 is unconditional for the discrete logarithm: no natural property useful against circuits of size `2^{n^ε}` for every `ε > 0` contains infinitely many of the hard-bit functions `B_{p,g}`. A strategy that tries to turn verifier structure into a natural circuit lower bound for SAT meets this barrier. The general superpolynomial case depends on the generator hypothesis. The discrete-logarithm case does not. The paper does not say that no circuit lower bound exists. It says that a natural proof, in their sense, would contradict the stated hardness.

## Search-to-decision

The reduction in `theory/reductions/SAT_SELF_REDUCIBILITY.md` produces a witness from `O(n)` decision queries. The queries are the computational difficulty, not a way around it. An efficient verifier checks the result after the queries. It does not answer them.

## What is known, and what is not

Known, from sources opened in this laboratory:

- A short witness and a polynomial-time checker are the verification side of NP. They are not a search algorithm.
- Cook's P-reducibility counts the query machine's time and not the oracle's time.
- Karp's many-one reduction to SATISFIABILITY yields P = NP if SATISFIABILITY is in P.
- Cook and Reckhow equate a polynomially bounded proof system for tautologies with NP closed under complementation, and leave the existence of such a conventional system open.
- Razborov and Rudich: a generator harder than `2^{k^{o(1)}}` rules out P/poly-natural proofs against P/poly, and no natural property contains infinitely many discrete-logarithm hard bits while proving `2^{n^ε}` circuit lower bounds.
- Unit propagation, unguarded Horn chaining, and the eight treewidth seeds fail in the ways already recorded. Those are checks.

Not known here, and not claimed:

- A polynomial-time algorithm for unrestricted SAT or 3-SAT.
- A Turing-machine formalization of the verifier bound. See the complexity note.
- A re-read of Haken's resolution lower bound, of Baker–Gill–Solovay, of Levin 1973, or of Aaronson–Wigderson 2008.
- A theorem that some new fragment of the backbone, or some new decomposition, reduces general witness search to a polynomial.

The survey question stays open because every route above either hides an oracle, applies only to a restricted family, or is blocked by a barrier that this laboratory has not removed.
