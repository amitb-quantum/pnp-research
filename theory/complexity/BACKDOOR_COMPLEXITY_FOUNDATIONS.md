# Backdoor complexity foundations

This note fixes the definitions and the runtime accounting used in Phase 3. The definitions are those of the papers named below. Nothing here is a new theorem, and nothing here is a `TM2ComputableInPolyTime` result. Claim C020 stays unresolved.

## Formulas and restriction

Let `F` be a CNF formula. Let `N` be the number of bits in an explicit encoding of `F`: one bit per assignment cell is not included, because no assignment has been supplied. A literal contributes the bits of its variable index and one sign bit, and each clause contributes a separator, in the same spirit as `inputBits` in the Phase 2 cost note. The precise encoding does not matter below beyond the assumption that `N` is at least the number of literal occurrences and at most a polynomial in that number.

For a partial assignment `τ` with domain `B`, the restriction `F[τ]` is obtained by deleting every clause that `τ` satisfies and deleting the falsified literal from every remaining clause. The resulting clause list has size at most the size of `F`. Writing it down costs `O(N)` bit operations if each literal of `F` is read a constant number of times. Empty clauses are kept. They are unsatisfiable.

A class `C` in this note is a set of CNF formulas such that membership in `C` and satisfiability of members of `C` are both decidable in time polynomial in the length of the member. Horn formulas and 2-CNF formulas are the two classes used in the controls. Nishimura, Ragde, and Szeider cite linear-time algorithms: Dowling and Gallier for Horn, and Aspvall, Plass, and Tarjan for 2-CNF. Those two papers were not re-opened here. The citations are taken from Nishimura, Ragde, and Szeider, whose SAT 2004 paper was read.

## Weak and strong backdoors

Williams, Gomes, and Selman, IJCAI 2003, define a sub-solver `A` by four properties: it rejects or else decides correctly; it runs in polynomial time; it decides the empty constraint set and a contradictory constraint; and if it decides an instance then it decides every one-variable restriction of that instance. Their backdoor, for a satisfiable instance, is a nonempty set `S` such that some assignment of `S` makes `A` return a satisfying assignment of the restriction. Their strong backdoor is a nonempty set `S` such that every assignment of `S` makes `A` return a satisfying assignment or conclude unsatisfiability. Given the set, they bound the search by `|D|^|S|` assignments, where `D` is the domain. For Boolean SAT this is `2^|S|`.

Nishimura, Ragde, and Szeider state the same split relative to a class `C`, and they allow the empty set. A set `B` of variables of `F` is a weak `C`-backdoor if some assignment `τ` of `B` has `F[τ]` satisfiable and in `C`. It is a strong `C`-backdoor if every assignment `τ` of `B` has `F[τ]` in `C`. Unsatisfiable formulas have no weak backdoor. Every strong backdoor of a satisfiable formula is a weak backdoor for the same class, once satisfiability of the tractable restrictions is included. The converse is false: one lucky assignment does not control the other branches.

The Phase 3 controls use the Nishimura wording, including the empty set. The Williams wording is recorded because it is the source of the names and because it builds the definition on a sub-solver rather than on a syntactic class. Dilkina, Gomes, and Sabharwal use the sub-solver form: `B` is a strong `S`-backdoor when, for every assignment `τ` of `B`, the sub-solver `S` solves `F[τ]`.

## What a supplied strong backdoor gives

Suppose `B` is given, `|B| = k`, and `B` is a strong `C`-backdoor. The evaluation procedure is:

1. Enumerate all `2^k` assignments `τ` of `B`.
2. For each `τ`, write `F[τ]`. Cost `O(N)` per assignment.
3. Test `F[τ] ∈ C`. Cost `p_mem(N)` for a polynomial `p_mem` that depends only on `C`.
4. If the test fails, `B` was not a strong backdoor. Stop and do not claim a decision.
5. If the test passes, decide `F[τ]` by the polynomial algorithm for `C`. Cost `p_sol(N)`.
6. If that algorithm returns a witness `σ` on the remaining variables, the combined assignment is `τ` on `B` and `σ` off `B`. Check it with an independent verifier. Variables that the residual solver fills in only because they were still present in a fixed variable count, and that do not occur in `F[τ]`, are not part of `σ`. The control script initially overwrote the backdoor bits with such filler values. The corrected reconstruction forces the bits of `τ` after the residual solver returns. The corrected JSON is `results/raw/phase3_controls.json`.
7. If every branch is unsatisfiable, `F` is unsatisfiable. A single unsatisfiable branch does not decide `F`.
8. If any branch is satisfiable, `F` is satisfiable, and the combined assignment is a witness.

Let `p` be a polynomial bounding restriction, membership, residual solving, and one verification call. Then

```text
T_eval(F, B) ≤ 2^k · p(N).
```

Detection is a separate cost. The total time when the set is not given is

```text
T(F) ≤ T_detect(F) + 2^k · p(N),
```

and only after a correct set of size `k` has been produced. This is the conditional bound requested for Phase 3. It is conditional on `C` having polynomial membership and polynomial satisfiability, on restriction being polynomial, and on the set actually being a strong `C`-backdoor. It does not say that `T_detect` is polynomial. It does not say that a small `B` exists.

A weak backdoor, once the right assignment is also given, costs one restriction and one call to the algorithm for `C`. Finding that assignment, or finding the set, is not covered by the `2^k` evaluation bound. Nishimura, Ragde, and Szeider prove that weak Horn-backdoor detection and weak 2-CNF-backdoor detection are W[2]-hard (Theorem 1).

## Logarithmic size and fixed-parameter tractability

A parameterized problem is fixed-parameter tractable when some computable `f` and some constant `c`, independent of the parameter `k`, give a running time `f(k) · N^c`. It is in XP when the running time is `N^{f(k)}`. These are not the same class. FPT is not the same statement as "polynomial time whenever `k = O(log N)`".

If `k ≤ c log_2 N` and the evaluation uses `2^k · p(N)`, then `2^k ≤ N^c`, so `T_eval` is polynomial in `N`. The same arithmetic applies to Nishimura, Ragde, and Szeider's detection bounds, which were read from their paper:

- Theorem 2: a strong Horn-backdoor of size `k`, or a report that none exists, in time `O(2^k N)`.
- Theorem 3: the same for 2-CNF in time `O(3^k N)`.
- Theorem 4: satisfiability, once the strong backdoor size is the parameter, is fixed-parameter tractable, by trying the `2^k` restrictions and solving each in linear time.

For `k ≤ c log_2 N`, the Horn bound is `O(N^{c+1})`. The 2-CNF bound is `O(N^{1 + c log_2 3})`, since `3^{c log_2 N} = N^{c log_2 3}`. Both are polynomial. So the infinite family of CNF formulas whose smallest strong Horn-backdoor has size `O(log N)` is decidable in polynomial time by an algorithm already published in 2004. The same holds for strong 2-CNF-backdoors. That family is not a new research target.

An arbitrary FPT bound need not survive the same substitution. Dreier, Ordyniak, and Szeider, Theorem 19, as read from their author manuscript in Journal of Computer and System Sciences 142 (2024) 103520, compute a component backdoor tree of depth `2^{2^{O(d)}}`, or reject depth greater than `d`, in time `2^{2^{2^{O(d)}}} |F|`. Corollary 20 then solves satisfiability in linear time for formulas of bounded depth into Horn, dual-Horn, or 2-CNF. "Bounded" means `d` is a fixed constant, so the tower is a constant factor. If instead `d = O(log N)`, the same proved function is not a polynomial in `N`. A different algorithm might still exist. Their theorem does not provide one, and this note does not invent one.

Szeider's brute-force detection bound for unit-propagation backdoors, read from the TU Wien copy of "Backdoor Sets for DLL Subsolvers", is `O(2^k n^{k+α})`, where the sub-solver costs `n^α`. At `k = c log n` this is quasipolynomial, `2^{O((log n)^2)}`, not polynomial. Theorem 1 of that paper says weak and strong detection for the sub-solvers `up`, `pl`, and `up+pl` are W[P]-complete. W[P]-completeness is evidence against an FPT algorithm. It is not, by itself, a proof that the slice `k = O(log n)` lies outside P. The published bound also does not place that slice inside P.

## What is not being assumed

Detection may be harder than evaluation. For strong Horn-backdoors and strong 2-CNF-backdoors, Nishimura, Ragde, and Szeider prove the unparameterized decision problem NP-complete (Theorems 6 and 7) and the parameterized problem FPT (Theorems 2 and 3). Both statements are in the paper. NP-completeness does not cancel the FPT algorithm, because the parameter is not part of the NP-completeness claim.

Not every formula has a backdoor small enough to make `2^k p(N)` polynomial. The full variable set is always a strong backdoor into the class of formulas with no clauses left undecided, and its size is the number of variables. A clause of width `n` forces every strong 2-CNF-backdoor to hit all but at most two of its literals, so the backdoor has size at least `n - 2`.

Deleting the variables in `B` from every clause, written `F - B`, is the deletion backdoor of Dilkina, Gomes, and Sabharwal. For Horn and for 2-CNF, Nishimura, Ragde, and Szeider's Lemma 2 says this deletion condition is equivalent to the strong-backdoor condition. Dilkina, Gomes, and Sabharwal show that the equivalence fails for renamable Horn: there is an explicit family whose smallest strong renamable-Horn backdoor has size `Θ(log n)` while every deletion renamable-Horn backdoor has size `Θ(n)` (their Theorem 2). Adding empty-clause detection to Horn or to 2-CNF also changes the detection problem: their Theorem 1 says strong detection is then both NP-hard and coNP-hard.

The Phase 2 verifier does not appear in the bound. It checks one full assignment. It does not search, and it does not certify that a set is a backdoor.
