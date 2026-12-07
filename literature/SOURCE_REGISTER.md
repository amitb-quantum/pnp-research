# Source registe

Inspection date for the original session: 2026-12-06. Rows S25–S32 were inspected on 2026-12-07. "Inspected" means the text was retrieved and read. It does not mean the laboratory has produced a new theorem from that text.

| ID | Source | Inspected this session | Role |
|---|---|---|---|
| S01 | Clay Mathematics Institute, P vs NP page | Yes | Problem statement in ordinary language |
| S02 | Stephen Cook, *The P versus NP Problem*, CMI official statement | Yes, full extracted text | Definitions of P and NP used here |
| S03 | Clay Mathematics Institute, Millennium Prize rules page | Yes, the public HTML summary | Submission rules. No solution will be sent to CMI |
| S04 | Scott Aaronson, essay at `scottaaronson.com/papers/pnp.pdf` | Yes, retrieved and the barrier sections were read | Relativization, natural proofs, algebrization as surveyed in 2017 |
| S05 | Cook, STOC 1971, author scan | Yes, with OCR limits | Query machines, P-reducibility, Theorem 1 on DNF tautologies. Fine formula syntax was not retypeset from the damaged lines |
| S06 | Levin, 1973 | No | Cited by S02. Not opened |
| S07 | Karp, 1972, CMU course PDF | Yes, with OCR limits | Many-one pattern via the membership lemma; Theorem 2; reduction toward three literals. The definition line is damaged |
| S08 | Baker, Gill, Solovay, 1975, DOI 10.1137/0204037 | No | Cited by S02 and S04. Not opened |
| S09 | Razborov and Rudich, preprint text of 11 September 1999 | Yes | Constructivity, largeness, usefulness, Theorem 4.1, discrete-logarithm Section 4.1. Journal pages 24–35 were not collated line by line |
| S10 | Aaronson and Wigderson, algebrization | No | Cited by S04. The PDF was not opened. The survey's account was |
| S11 | Arora and Barak, *Computational Complexity* | No | Textbook. Not reproduced and not re-read |
| S12 | Sipser, *Introduction to the Theory of Computation* | No | Textbook. Not reproduced and not re-read |
| S13 | PySAT documentation, pysathq.github.io | No, the documentation site was not re-read | The installed package was executed. Backend names come from that execution |
| S14 | Mathlib4 at `c5ea00351c28e24afc9f0f84379aa41082b1188f` | Module headers and the polynomial-time TM definitions in `TuringMachine/Computable.lean` were read. The library was not read in full | No definition of the class NP was found in `Mathlib/Computability` during this audit. None was imported as one. The identity machine was not used as a proof of the SAT verifier |
| S15 | Cook and Reckhow, 1979, author PDF | Yes | Proof systems, polynomial boundedness, the complementation equivalence, p-simulation. Haken 1985 was not opened |
| S16 | Williams, Gomes, and Selman, IJCAI 2003 | Yes, proceedings PDF | Weak and strong backdoors; `2^k` evaluation once the set is known |
| S17 | Nishimura, Ragde, and Szeider, SAT 2004 | Yes, programme PDF | Theorems 1–4, 6, and 7. Pages 96–103 from the TU Wien record |
| S18 | Szeider, DLL subsolvers, DOI `10.1007/s10817-005-9007-9` | Yes, TU Wien PDF | Theorem 1, W[P]-completeness, brute-force bound |
| S19 | Dilkina, Gomes, and Sabharwal, detection PDF and AMAI 2014 | Yes, both Cornell PDFs | Empty-clause hardness, renamable-Horn separation, probing, learning-sensitive backdoors |
| S20 | Gaspers, Misra, Ordyniak, Szeider, and Živný, AAAI 2014 | AAAI text, not a separate re-derivation of the proofs | Heterogeneous example `F_n` and Theorems 1–3 as named in that text. Branching size 5 is cited from S23 |
| S21 | Dreier, Ordyniak, and Szeider, JCSS 142 (2024) 103520 | Yes, author manuscript | Theorem 19 and Corollary 20. The abstract's Horn and 2-CNF citations are swapped relative to S17 |
| S22 | Schaefer, STOC 1978, DOI `10.1145/800133.804350` | Theorem 2.1 and (a)–(f). Proof not rechecked | Dichotomy for finite Boolean constraint languages |
| S23 | Ordyniak, Schidler, and Szeider, backdoor DNFs, JCSS 2024 and IJCAI 2021 | Yes | DNF definition, evaluation `|G| · |F|^{O(1)}`, FPT detection, Theorem 1 |
| S24 | Gaspers and Szeider, "Backdoors to satisfaction continued", Computer Science Review 60 (2026), article 100868 | Abstract and TU Wien repository metadata only. The article body was not retrieved | Not used as a theorem source. Length recorded there as 7 pages |
| S25 | Hemaspaandra and Narváez, arXiv:1706.04582, HTML revised 1 November 2018 | Yes | Theorems 3.5 and 3.6, numbered as in that HTML. SOFSEM 2019 pagination not collated |
| S26 | Li, Fleming, Vinyals, Pitassi, and Ganesh, arXiv:2003.02323v2 and PMC7326553 | Yes | Conflict-only strong UP backdoor; high-probability runtime. LNCS pages not collated |
| S27 | Beame and Pitassi, FOCS 1996, author PDF | Section 2 read. OCR on the general-resolution simulation is damaged | Tree-like recurrence, time roughly `n^{log S}` |
| S28 | de Rezende, ECCC TR21-033, and the correction note on her publications page | Yes | Theorem 1.1 as printed, plus the author's later rETH correction of the published items (i) and (ii) |
| S29 | Carenini and de Rezende, CCC 2025, DOI `10.4230/LIPIcs.CCC.2025.14` | The LIPIcs PDF through the main theorem statement | Tree-like Res(k) automatability under rETH. Later proof sections not re-derived |
| S30 | Hoffmann, Gomes, and Selman, MPI-I-2005-2-001 | Opening, including the logarithmic-backdoor sentence | Planning-family proofs not re-derived |
| S31 | Buss, draft `ProofComplexityChapter_June17.pdf` | DPLL and unit-propagation sections | Draft, not a journal edition |
| S32 | Alekhnovich and Razborov 2008 | No | Consequence used here is de Rezende's Theorem 1.1(iii), which she presents as a simpler proof of their result |

Do not promote a citation from "not opened" to "inspected" without a retrieval record.
