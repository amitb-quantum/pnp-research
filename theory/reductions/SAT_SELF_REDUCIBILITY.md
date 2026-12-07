# SAT self-reducibility

This is a reading of a standard reduction. It is not a new theorem and not a polynomial-time algorithm for SAT.

## What Cook defined

Cook's 1971 paper, "The Complexity of Theorem-Proving Procedures," was read from the author's scan at `https://www.cs.toronto.edu/~sacook/homepage/1971.pdf`. The scan's OCR is imperfect. The following points were readable and are the ones used here.

A query machine is a multitape Turing machine with a query tape and three distinguished states: query, yes, and no. In a computation relative to a set `T`, entering the query state with a string `u` on the query tape moves the machine to the yes state if `u` is in `T` and to the no state otherwise. The paper's abstract says that "reduced" means the first problem can be solved deterministically in polynomial time if an oracle for the second problem is available.

A set `S` is P-reducible to a set `T` when some query machine and some polynomial bound the machine's time and it decides `S` using `T` as the oracle. Theorem 1, as printed, says: if a set of strings is accepted by some nondeterministic Turing machine within polynomial time, then it is P-reducible to the set of DNF tautologies.

That relation is an oracle reduction. It is not the later many-one reducibility. Karp's 1972 paper, read here from the CMU course copy of "Reducibility Among Combinatorial Problems," defines reducibility by a single function: compute `f(x)`, then test membership of `f(x)`. The definition line in that copy is damaged by OCR. The following lemma is readable and is the many-one pattern: if `L` reduces to `M` and `M` is in P, then `L` is in P, by computing the function and then deciding membership. Karp's Theorem 2 attributes to Cook the statement that every language in NP reduces to SATISFIABILITY in that sense, and records the consequence that a polynomial-time algorithm for SATISFIABILITY would put every language in NP into P.

The witness-construction below is the special case of Cook's query reduction in which the oracle is a SAT decision procedure and the queries are substitution instances of one formula. Cook's official problem statement, already on file in this laboratory, gives the same variable-substitution argument. Neither source presents it as a polynomial-time decision procedure.

## Constructing a witness

Let φ be a CNF formula on variables `x1, …, xn`, and let `D` be a procedure that correctly answers whether a CNF formula is satisfiable.

If `D(φ)` says unsatisfiable, there is no witness.

If `D(φ)` says satisfiable, the witness is built as follows. For `i` from 1 to `n`, ask `D` whether the current formula together with the unit clause `(xi)` is satisfiable. If it is, keep `xi` true and add that unit. If it is not, keep `xi` false and add `(¬xi)`. The initial call plus these `n` calls is `n + 1` queries. The `n` substitution queries alone also suffice once satisfiability of φ is known, because a satisfiable formula remains satisfiable under at least one of the two substitutions of `xi`.

When `D` is correct, the assignment collected from a satisfiable formula satisfies φ. Each substitution writes one unit clause. The writing is polynomial in the size of φ and in `n`. The implementation `pnp_research.reductions.search_decision.search_via_decision` follows this pattern and then checks the assignment with `verify_assignment`, which does not call `D`.

On the four satisfiable instances recorded in `results/raw/E001.json`, the call counts are 9, 11, 13, and 11 for formulas with 8, 10, 12, and 10 variables. Those counts are `n + 1`. They illustrate the implementation on that sample. They are not a new reduction and not a complexity bound.

## Why this is not a polynomial-time algorithm

The query machine's own time does not include the oracle's internal work. Cook's definition charges a polynomial for the machine between queries. It does not charge the time the oracle would need if it were replaced by a program.

If each call to `D` examines `2^n` assignments, `n + 1` calls still examine exponentially many assignments. The laboratory's search procedure does exactly that when `D` is exhaustive search. A polynomial bound on the number of queries is not a polynomial bound on the time.

The same point applies to any oracle. A polynomial-time reduction to SAT shows that a polynomial-time decision procedure for SAT would yield a polynomial-time decision procedure for the source problem. It does not supply the decision procedure.

## Verification and discovery

A yes-instance of an NP language has a short witness that a deterministic polynomial-time checker accepts. For CNF-SAT the witness is the assignment and the checker is the clause walk. Self-reducibility says that a correct decision oracle can be used to write that witness down, with `O(n)` queries and polynomial writing cost between queries.

The checker does not search. The existence of the checker is part of the definition of NP, not a proof that a witness can be found without the oracle. Replacing the oracle by a verified polynomial-time program would be a proof that this search problem is in P. No such program is known, and none is claimed here.

Karp's text, in the copy that was read, already records the contrapositive shape of the collapse: if SATISFIABILITY is in P, then P = NP. The open question is whether that hypothesis is true. Counting oracle calls does not answer it.
