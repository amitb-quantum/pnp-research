# Logarithmic strong unit-propagation backdoors

Inspection date: 2026-12-07. This note records texts that were read in Phase 3B and the one survey whose full text was not obtained. It does not treat a missing paper as evidence that a question is open. Phase 3 sources remain in `literature/STRUCTURAL_TRACTABILITY_SURVEY.md`.

## What was read in full

| Source | Text actually read | What was not rechecked |
|---|---|---|
| Hemaspaandra and Narváez, arXiv:1706.04582 | ar5iv HTML of the version dated 14 June 2017, revised 1 November 2018 | The SOFSEM 2019 proceedings pagination. Theorem numbers below are from this HTML |
| Li, Fleming, Vinyals, Pitassi, and Ganesh | PMC7326553, and arXiv:2003.02323v2 where the PMC HTML had dropped a formula | The SAT 2020 LNCS page proofs were not collated line by line against PMC |
| Beame and Pitassi, FOCS 1996 | Author PDF `focsclause.pdf`, Section 2 | OCR on the general-resolution simulation is damaged. The tree-like recurrence is legible |
| de Rezende, ECCC TR21-033, 6 March 2021 | The report, including Theorem 1.1 and the proof overview | The author's later correction of the published LAGOS claims is taken from her publications page, which was read |
| Carenini and de Rezende, CCC 2025 | LIPIcs PDF, DOI `10.4230/LIPIcs.CCC.2025.14`, through the statement of the main theorem | The full reduction in the later sections was not re-derived |
| Hoffmann, Gomes, and Selman, MPI-I-2005-2-001 | The report's opening, including the backdoor-size paragraph | The planning-family proofs were not re-derived |
| Buss, "Proof Complexity and SAT Solving" | Draft chapter retrieved from the author's page, filename dated June 2017, DPLL and unit-propagation sections | Not a substitute for a journal edition |
| Gaspers and Szeider, Computer Science Review 60 (2026), article 100868 | Abstract, author names, seven-page repository record, and the DOI landing data | The article body |

Alekhnovich and Razborov, SIAM Journal on Computing 2008, was not opened. The consequence used below is the one de Rezende states and re-proves as Theorem 1.1(iii) of the ECCC report.

## Hemaspaandra and Narváez

The inspected HTML numbers the two backdoor theorems as Theorem 3.5 and Theorem 3.6. That matches the numbering in the Phase 3B charge. Definitions 3.2 and 3.3 are the Williams–Gomes–Selman subsolver and the nonempty strong backdoor. The unit-propagation subsolver is fixed to be deterministic by always selecting the lexicographically least unit clause. It accepts the empty formula, rejects an empty clause, and otherwise either decides the formula or rejects the input.

Theorem 3.5, as stated and proved in that HTML: if P ≠ NP, then for every integer \(k \geq 1\) there is a polynomial-time recognizable set \(A\) of Boolean formulas such that \(A \cap \mathrm{SAT}\) is NP-complete, every formula \(G \in A\) has a strong unit-propagation backdoor of size at most \(\|V(G)\|^{1/k}\), and some polynomial-time algorithm finds such a backdoor. The proof pads a CNF \(F\) with \(\|V(F)\|^k - \|V(F)\|\) fresh unit clauses. The variables of \(F\) are the backdoor. After they are assigned, only unit clauses remain. The backdoor is polynomial-time to find because it is the variable set of the unpadded part. The satisfiability of the padded formula is equivalent to the satisfiability of \(F\).

The size in Theorem 3.5 is a polynomial root of the number of variables. It is not \(O(\log N)\). The backdoor is easy to find, and satisfiability stays NP-complete. That is a separation between the existence of a backdoor and the difficulty of the decision problem, and it applies only at that size.

Theorem 3.6 then says that the same trio — polynomial-time recognition, NP-complete intersection with SAT, and a polynomial-time finder — cannot be pushed to smaller backdoors without a collapse.

1. Constant size. If every formula in such an \(A\) has a strong unit-propagation backdoor of size at most a fixed \(k\), then P = NP. The proof in the HTML enumerates all \(k\)-subsets and all \(2^k\) assignments. The finder is in the hypothesis and is not used in that paragraph. The count \(\binom{N}{k} 2^k\) is polynomial for fixed \(k\).
2. Polylogarithmic size. If the bound is \(s(n) = (\log n)^{O(1)}\) in the number of variables, the same counting puts NP in quasipolynomial time.
3. Subpolynomial size. A single polynomial-time computable bound that is \(O(n^{1/k})\) for every \(k\), together with a polynomial-time finder, puts NP in subexponential time.

Their item 2 is quasipolynomial rather than polynomial because \((\log n)^{O(1)}\) includes \((\log n)^2\). The special case \(s(n) = O(\log n)\), fed into the constant-case counting together with a polynomial-time finder, is polynomial: \(2^{O(\log n)}\) times a polynomial is a polynomial, so \(A \cap \mathrm{SAT}\) would be in P. That special case is an instance of their arithmetic. It is not a separate numbered claim in the HTML. If an NP-hard family of CNF formulas admitted logarithmic-size strong unit-propagation backdoors that could be found in deterministic polynomial time, satisfiability for that family would become polynomial-time decidable, implying P = NP. The existence of such an algorithm for a restricted promise class alone would not establish this conclusion.

Theorem 3.6 does not say that every formula with a logarithmic unit-propagation backdoor is NP-hard to decide. It says that an NP-complete, polynomial-time recognizable family whose backdoors are that small and easy to find would collapse deterministic time for NP. The promise problem in the Phase 3B charge does not include a polynomial-time finder and does not require the promise set to be polynomial-time recognizable.

## Li, Fleming, Vinyals, Pitassi, and Ganesh

The PMC text defines a strong unit-propagation backdoor as a set \(V\) such that every assignment to \(V\) leads to a conflict after unit propagation. That is the unsatisfiable case of the Williams strong backdoor. A satisfiable branch, on which the subsolver returns a model, is outside this sentence.

In the arXiv version this is Definition 5 and Lemma 5. The PMC HTML numbers them Definition 15 and Lemma 16, and the time display is empty there. The arXiv proof gives the missing bound. After each restart, with activities tied and ties broken at random, the probability that the decisions before the first conflict all lie in a backdoor of size \(c\) is at least \(n^{-c}\). Learning one clause on those variables forbids at least one assignment. After at most \(2^c n^{2c}\) restarts the failure probability is at most \(2^c \exp(-n^c)\), by the union bound written in the proof. Each restart runs until the first conflict. The stated time is \(n^{O(c)}\) with high probability, for the solver configuration with VSIDS, phase saving, activity resets, and restarts.

For a constant \(c\) that bound is polynomial. For \(c = \Theta(\log n)\) the same expression is \(n^{\Theta(\log n)}\), which is quasipolynomial. The lemma is a randomized high-probability bound for unsatisfiable formulas in one solver model. It is not a deterministic polynomial-time algorithm for satisfiable and unsatisfiable formulas together.

The satisfiable separation in the same paper uses a weak backdoor consisting of all of the \(c\)-variables of the ladder formulas. There are linearly many of them. The restart argument succeeds with probability \(2^{-\Theta(n)}\) per round. That is an exponential dependence on a linear-size weak backdoor, not a polynomial algorithm for a logarithmic strong backdoor.

## The 2026 survey

Serge Gaspers and Stefan Szeider, "Backdoors to Satisfaction Continued", Computer Science Review, volume 60, article 100868, 2026. DOI `10.1016/j.cosrev.2025.100868`. The TU Wien repository record `20.500.12708/224596` gives the authors, the May 2026 date, and a length of 7 pages. The abstract says the paper continues their 2012 survey and reviews parameterized results on backdoor size, depth, and treewidth.

No full-text file was retrieved. The DOI page and the repository page, as fetched, contain the abstract and the citation and do not contain the article body. No theorem from this paper is used. The abstract is not treated as a substitute for the body.

## Automatability

Beame and Pitassi, Section 2 of the inspected PDF, simulate tree-like resolution by the recurrence \(2n\, F(S/2, n) + F(S, n-1)\). They conclude that the running time is roughly \(n^{\log S}\), where \(S\) is the number of lines sought and \(n\) is the number of variables. de Rezende and Carenini–de Rezende both describe this as an \(N^{O(\log N)}\) automation when \(N\) measures the formula plus the shortest tree-like refutation. For a polynomial-size refutation that is quasipolynomial in the formula length.

de Rezende, ECCC TR21-033, Theorem 1.1, as printed in that report: if tree-like resolution is automatable in time \(n^{o(\log n)}\), then ETH is false; a slightly slower quasipolynomial bound still puts 3-SAT in subexponential time; polynomial-time automatability implies \(\mathrm{W[P]} = \mathrm{FPT}\). The third item is her simpler proof of the Alekhnovich–Razborov consequence. Her publications page, read on 2026-12-07, says the published LAGOS forms of items (i) and (ii) need correction because the expanders used there are known only as randomized polynomial-time constructions. The corrected statements on that page are: time \(n^{o(\log n)}\) contradicts randomized ETH, and time \(n^{O(\log^{1-\varepsilon} n)}\) contradicts ETH. Carenini and de Rezende, CCC 2025, Theorem 1, use randomized ETH and extend the picture to tree-like \(\mathrm{Res}(k)\) for \(k \leq \log n\): time \(N^{o((k/\log k)\log N)}\) contradicts randomized ETH. The \(k = 1\) case is tree-like resolution.

These theorems quantify over algorithms that, on every unsatisfiable CNF, return a refutation in time bounded by a function of the shortest proof. They were not stated for the subclass of formulas whose shortest unit-propagation backdoor is logarithmic. The Phase 3B note on promise problems records why the transfer is not valid.

## What this review does to the promise problem

Szeider's brute-force bound, already recorded in Phase 3, decides the existence of a strong unit-propagation backdoor of size \(k\) in time \(O(2^k n^{k+\alpha})\). At \(k \leq c \log_2 N\) that is quasipolynomial. Hemaspaandra and Narváez show that NP-complete polynomial-time recognizable families with easy backdoors stop at size \(n^{1/k}\) unless deterministic time for NP collapses, and that constant size collapses P and NP. Li, Fleming, Vinyals, Pitassi, and Ganesh give a randomized quasipolynomial high-probability procedure for the unsatisfiable constant-to-logarithmic range inside one CDCL model, and a polynomial procedure only when the backdoor size is constant. None of these texts states a deterministic polynomial-time algorithm for satisfiability under the promise \(b_{\mathrm{UP}}(F) \leq c \log_2 N\), and none states an NP-hardness theorem for that promise problem. The 2026 survey was not available to confirm or deny a later statement.
