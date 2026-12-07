# Claims ledger

Status words: ESTABLISHED, REPRODUCED, EMPIRICAL, CONJECTURE, CONDITIONAL, RESTRICTED, FORMALLY VERIFIED, FALSIFIED, UNRESOLVED.

Nothing in this ledger is a claim that P = NP or that P ≠ NP.

| ID | Statement | Status | Evidence |
|---|---|---|---|
| C001 | P is contained in NP | ESTABLISHED | Cook, official problem statement, the trivial checking relation. Not reproved here from axioms |
| C002 | If any NP-complete language is in P, then P = NP | ESTABLISHED | Cook, official problem statement, Proposition 1(c). The 1971 paper was not opened |
| C003 | SAT and 3-SAT are NP-complete | ESTABLISHED | As stated by Cook. The 1971 proof was not re-read or formalized here |
| C004 | There is an oracle relative to which P = NP, so a relativizing technique cannot by itself separate the classes | ESTABLISHED | Cook's statement and Aaronson's survey, both read. The 1975 paper was not opened |
| C005 | Natural proofs are blocked by cryptographic pseudorandomness assumptions; the obstruction is conditional | ESTABLISHED | Cook's statement and Aaronson's survey. The 1997 paper was not opened |
| C006 | There is an algebraic oracle relative to which P = NP | ESTABLISHED | Aaronson's survey, citing Aaronson–Wigderson. The 2008 paper was not opened |
| C007 | 2-SAT is decidable in polynomial time by the implication-graph algorithm | ESTABLISHED as a theorem of Aspvall, Plass, and Tarjan; the paper was not opened. RESTRICTED to 2-CNF. The implementation is tested against exhaustive search on a finite sample and is not itself the proof | Tests in `tests/unit/test_solvers.py` |
| C008 | Horn-SAT is decidable by forward chaining | ESTABLISHED classical fact; RESTRICTED to Horn formulas. Finite-sample agreement with exhaustive search is a test, not the proof | Tests in `tests/unit/test_solvers.py` |
| C009 | Unit propagation plus pure-literal elimination decides every CNF | FALSIFIED | `results/raw/H002.json`. Two explicit formulas. Not a SAT lower bound |
| C012 | Forward chaining without the Horn restriction decides every CNF | FALSIFIED | E005 boundary. Spurious UNSAT on `(x ∨ y) ∧ (¬x)`, which is satisfiable |
| C013 | The eight preregistered 8-variable random 3-CNFs have primal treewidth at most 2 | FALSIFIED | E004 widths 6 or 7. Finite claim only |
| C014 | On the E001 sample, one witness check inspects fewer literals than a full 2^n enumeration | EMPIRICAL, and only partly: satisfiable runs exited early, so the search count is not 2^n | `results/raw/E001.json` |
| C015 | On the E002 sample, exhaustive search, DPLL, MiniSat 2.2, Glucose 3, and Z3 agreed | EMPIRICAL | Small instances only. PHP UNSAT was also exhaustively enumerated. Solver UNSAT answers remain cross-checks |
| C016 | Full-rank 10-by-10 GF(2) system, seed 0, was solved by elimination in 340 bit operations; enumeration examined 1024 assignments | EMPIRICAL and RESTRICTED to linear equations | `results/raw/E006.json`. Not a statement about SAT |
| C010 | P = NP | UNRESOLVED | No algorithm and no proof |
| C011 | P ≠ NP | UNRESOLVED | No proof |
| C017 | An empty clause evaluates to false, and the units `(x)` and `(¬x)` are not jointly true | FORMALLY VERIFIED | `PNPFormal.empty_clause_unsat` and `PNPFormal.contradictory_units_unsat`. Axiom `propext` only. Not a statement about P or NP |

Empirical rows stay empirical. C017 is not evidence about complexity classes.
