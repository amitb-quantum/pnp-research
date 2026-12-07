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
| C009 | Unit propagation plus pure-literal elimination decides every CNF | Not yet run. See H002. Do not fill this row in advance | `hypotheses/under_review/H002.yaml` |
| C010 | P = NP | UNRESOLVED | No algorithm and no proof |
| C011 | P ≠ NP | UNRESOLVED | No proof |

Empirical rows from the initial campaign are added only after the raw JSON files exist. They will not be promoted above EMPIRICAL or RESTRICTED.
