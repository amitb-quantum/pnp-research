# Claims ledger

Status words: ESTABLISHED, REPRODUCED, EMPIRICAL, CONJECTURE, CONDITIONAL, RESTRICTED, FORMALLY VERIFIED, FALSIFIED, UNRESOLVED.

Nothing in this ledger is a claim that P = NP or that P ≠ NP.

| ID | Statement | Status | Evidence |
|---|---|---|---|
| C001 | P is contained in NP | ESTABLISHED | Cook, official problem statement, the trivial checking relation. Not reproved here from axioms |
| C002 | If SATISFIABILITY is in P, then P = NP | ESTABLISHED | Karp 1972, Theorem 2, as read from the CMU course PDF. Cook's official statement, Proposition 1(c), agrees. The 1971 paper gives an oracle reduction to tautologies, not this many-one collapse by itself |
| C003 | Polynomial-time nondeterministic acceptance is P-reducible to DNF tautologies, and SATISFIABILITY is complete for NP under Karp reducibility | ESTABLISHED as read | Cook 1971, Theorem 1, from the author's scan (OCR imperfect). Karp 1972, Theorem 2 and the reduction to at most three literals per clause. Neither proof was formalized here |
| C004 | There is an oracle relative to which P = NP, so a relativizing technique cannot by itself separate the classes | ESTABLISHED | Cook's statement and Aaronson's survey, both read. The 1975 paper was not opened |
| C005 | There is no P/poly-natural proof against P/poly unless every stated generator has hardness at most `2^{k^{o(1)}}`. No natural property useful against size `2^{n^ε}` contains infinitely many discrete-logarithm hard bits | ESTABLISHED as read from the 1999 preprint text | Razborov–Rudich, Theorem 4.1 and Corollary 4.6. The journal pagination was not collated line by line. Aaronson–Wigderson 2008 remains unread |
| C006 | There is an algebraic oracle relative to which P = NP | ESTABLISHED | Aaronson's survey, citing Aaronson–Wigderson. The 2008 paper was not opened |
| C007 | 2-SAT is decidable in polynomial time by the implication-graph algorithm | ESTABLISHED as a theorem of Aspvall, Plass, and Tarjan; the paper was not opened. RESTRICTED to 2-CNF. The implementation is tested against exhaustive search on a finite sample and is not itself the proof | Tests in `tests/unit/test_solvers.py` |
| C008 | Horn-SAT is decidable by forward chaining | ESTABLISHED classical fact; RESTRICTED to Horn formulas. Finite-sample agreement with exhaustive search is a test, not the proof | Tests in `tests/unit/test_solvers.py` |
| C009 | Unit propagation plus pure-literal elimination decides every CNF | FALSIFIED | `results/raw/H002.json`. Two explicit formulas. Not a SAT lower bound |
| C012 | Forward chaining without the Horn restriction decides every CNF | FALSIFIED | E005 boundary. Spurious UNSAT on `(x ∨ y) ∧ (¬x)`, which is satisfiable |
| C013 | The eight preregistered 8-variable random 3-CNFs have primal treewidth at most 2 | FALSIFIED | E004 widths 6 or 7. Finite claim only |
| C014 | On the E001 sample, one witness check inspects fewer literals than a full 2^n enumeration | EMPIRICAL and RESTRICTED to E001 and this verifier. Satisfiable search counts are early exits, not 2^n. This row is not the Lean bound in C019 | `results/raw/E001.json` |
| C015 | On the E002 sample, exhaustive search, DPLL, MiniSat 2.2, Glucose 3, and Z3 agreed | EMPIRICAL | Small instances only. PHP UNSAT was also exhaustively enumerated. Solver UNSAT answers remain cross-checks |
| C016 | Full-rank 10-by-10 GF(2) system, seed 0, was solved by elimination in 340 bit operations; enumeration examined 1024 assignments | EMPIRICAL and RESTRICTED to linear equations | `results/raw/E006.json`. Not a statement about SAT |
| C010 | P = NP | UNRESOLVED | No algorithm and no proof |
| C011 | P ≠ NP | UNRESOLVED | No proof |
| C017 | An empty clause evaluates to false, and the units `(x)` and `(¬x)` are not jointly true | FORMALLY VERIFIED | `PNPFormal.empty_clause_unsat` and `PNPFormal.contradictory_units_unsat`. Axiom `propext` only. Not a statement about P or NP |
| C018 | `verify` returns true exactly when the assignment list has the declared length, every literal index is in range, and every clause has a true literal under sequential lookup | FORMALLY VERIFIED | `PNPFormal.verify_iff_satisfies`, plus the empty-clause, empty-formula, wrong-length, and out-of-range theorems. Axioms: `propext`, `Quot.sound`. Not a statement about P or NP |
| C019 | In the sequential bit-cost model, `verifyWork` is at most `(inputBits + 1)^2` | FORMALLY VERIFIED as a source-level operation count | `PNPFormal.verifyWork_quadratic`. Axioms: `propext`, `Quot.sound`. Assumptions are the charges in `theory/complexity/SAT_VERIFIER_COMPLEXITY.md` |
| C020 | This verifier is polynomial-time in the sense of Mathlib `TM2ComputableInPolyTime` | UNRESOLVED | No TM2 program, no tape encoding of CNF, and no simulation proof. The identity machine in Mathlib does not supply them |
| C021 | A satisfying assignment of an n-variable CNF can be built with O(n) correct SAT decision queries, and those queries are not a polynomial-time algorithm | ESTABLISHED | Cook 1971 query machines; the variable-substitution argument. The four satisfiable E001 rows reproduce the implemented count `n + 1`. That reproduction is not a new reduction |
| C022 | The H002 unsatisfiable formula is a 2-CNF. Propagation returns UNKNOWN and the 2-SAT solver returns UNSAT | REPRODUCED | `results/raw/phase3_controls.json`. The original H002 falsification is unchanged. This row does not say that propagation resists 2-SAT |
| C023 | The eight signed 3-clauses on three variables are unsatisfiable, untouched by unit propagation and pure literals, and neither Horn nor 2-CNF. The supplied set `{x}` is a strong 2-CNF-backdoor. Dropping `(x ∨ y ∨ z)` leaves a satisfiable formula that the same set decides | REPRODUCED elementary control | `results/raw/phase3_controls.json`. The witness `x = y = z = false` was checked with `verify_assignment`. Not an asymptotic theorem |
| C024 | A supplied strong `C`-backdoor of size `k` yields `T_eval ≤ 2^k p(N)` when restriction, membership, residual solving, and verification are polynomial | ESTABLISHED | Williams, Gomes, and Selman; Nishimura, Ragde, and Szeider, Theorem 4. Accounting in `theory/complexity/BACKDOOR_COMPLEXITY_FOUNDATIONS.md`. Detection is not included |
| C025 | Strong Horn-backdoor detection is `O(2^k N)` and strong 2-CNF-backdoor detection is `O(3^k N)`. The slice `k = O(log N)` is therefore polynomial time | ESTABLISHED as read | Nishimura, Ragde, and Szeider, Theorems 2, 3, and 4. Not re-implemented as a general solver. Weak detection remains W[2]-hard in their Theorem 1 |
| C026 | Strong and weak detection of backdoors for unit propagation, pure literals, and both are W[P]-complete. The published brute-force bound is `O(2^k n^{k+α})` | ESTABLISHED as read | Szeider, Theorem 1. This does not place the slice `k = O(log n)` in P and does not prove that slice NP-hard |

Empirical rows stay empirical. C017, C018, and C019 are not evidence about complexity classes. C014 is not C019. C021 does not place SAT in P. C022 and C023 are finite checks. C024 and C025 do not say that every formula has a small backdoor.
