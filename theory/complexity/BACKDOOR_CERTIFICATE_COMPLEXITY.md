# Certificates for the logarithmic unit-propagation promise

The promise class \(\mathcal{L}_c\) and the problems P1–P4 are defined in `theory/complexity/LOGARITHMIC_UP_PROMISE_PROBLEM.md`. This note checks one observation: satisfiable members have ordinary witnesses, and unsatisfiable members have witnesses built from a logarithmic strong backdoor. It then says which promise class that fact defines. The observation is a counting consequence of definitions already in Williams, Gomes, and Selman, in Szeider, and in the Phase 3 evaluation bound. It is not a new theorem, and it does not put the promise problem in deterministic polynomial time.

## The promise problem

For a fixed constant \(c > 0\), define

- \(\Pi_{\mathrm{yes}} = \{\, F : F \text{ is satisfiable and } F \in \mathcal{L}_c \,\}\),
- \(\Pi_{\mathrm{no}} = \{\, F : F \text{ is unsatisfiable and } F \in \mathcal{L}_c \,\}\).

Inputs outside \(\mathcal{L}_c\) are outside the promise. A decision procedure for \((\Pi_{\mathrm{yes}}, \Pi_{\mathrm{no}})\) may answer anything on those inputs. This is P3.

The definition of membership in a promise analogue of NP used here is the following. \((\Pi_{\mathrm{yes}}, \Pi_{\mathrm{no}})\) has polynomial yes-witnesses if there is a polynomial \(p\) and a deterministic polynomial-time checker \(V\) such that:

- if \(F \in \Pi_{\mathrm{yes}}\), some string \(y\) of length at most \(p(N)\) has \(V(F, y) = 1\);
- if \(F \in \Pi_{\mathrm{no}}\), every string \(y\) has \(V(F, y) = 0\).

Polynomial no-witnesses are the same condition with the two sets exchanged and the checker required to accept a witness of membership in \(\Pi_{\mathrm{no}}\). Both conditions together are the sense in which the promise problem lies in \(\mathrm{PromiseNP} \cap \mathrm{PromiseCoNP}\) in this note. No textbook numbering for that class was re-opened.

## Yes-witnesses

A yes-witness is a total assignment. The Phase 2 checker accepts it exactly when it satisfies \(F\), in time polynomial in \(N\) under the quadratic operation-count theorem, and in any standard random-access encoding as well. If \(F \in \Pi_{\mathrm{yes}}\), a satisfying assignment exists and has length \(O(N)\). If \(F \in \Pi_{\mathrm{no}}\), no assignment satisfies \(F\), so the checker rejects every string. The promise is not used for soundness. It is used only to know that the yes-instances are exactly the satisfiable formulas inside \(\mathcal{L}_c\), rather than all satisfiable formulas. The yes-witness argument is the usual NP witness for SAT, restricted to those formulas.

## No-witnesses

A no-witness is a list \(B\) of at most \(k = \lfloor c \log_2 N \rfloor\) variables, together with one unit-propagation trace for each of the \(2^{|B|}\) assignments of \(B\).

A trace is a sequence of input clauses. The checker replays unit propagation, or checks that each step is the unit clause produced by the previous assignment, and accepts the trace when the empty clause appears. One trace has length \(O(N)\): each step assigns a variable or deletes a clause, and there are \(O(N)\) of either. There are at most \(N^{c}\) traces. The whole witness has length \(O(N^{c+1})\) and is checkable in deterministic polynomial time. This is P1, restricted to logarithmic lists, plus the requirement that every branch ends in the empty clause rather than in a model or a rejection.

Soundness does not need the promise. If the checker accepts \((B, \text{traces})\), every assignment of \(B\) simplifies to a formula on which unit propagation derives the empty clause. Unit propagation is sound, so every assignment of \(B\) is unsatisfiable, and therefore \(F\) is unsatisfiable. A satisfiable formula, inside or outside \(\mathcal{L}_c\), has no such witness: the restriction of a satisfying assignment to \(B\) leaves a satisfiable residual, and unit propagation does not derive the empty clause from a satisfiable formula.

Completeness needs the promise. If \(F \in \Pi_{\mathrm{no}}\), some strong unit-propagation backdoor \(B\) has size at most \(k\), and every assignment of \(B\) is decided unsatisfiable by unit propagation. The traces of those runs are a witness. An unsatisfiable formula outside \(\mathcal{L}_c\) need not have any witness of this logarithmic length. The full set of variables is always a strong backdoor into formulas with no clauses left, and its traces have length exponential in the number of variables when that number exceeds \(c \log_2 N\).

## What the two witnesses give

\((\Pi_{\mathrm{yes}}, \Pi_{\mathrm{no}})\) has polynomial yes-witnesses and polynomial no-witnesses in the sense defined above. In that sense it lies in \(\mathrm{PromiseNP} \cap \mathrm{PromiseCoNP}\).

Unrestricted SAT is the pair \((\mathrm{SAT}, \overline{\mathrm{SAT}})\), whose no-set contains every unsatisfiable CNF. The no-witness above exists for every member of \(\Pi_{\mathrm{no}}\) and is not claimed to exist for every unsatisfiable CNF. Nothing in this counting puts SAT in \(\mathrm{NP} \cap \mathrm{coNP}\).

One elementary consequence does follow if a reduction supplies the missing promise. A polynomial-time many-one reduction from unrestricted SAT that sends satisfiable formulas into \(\Pi_{\mathrm{yes}}\) and unsatisfiable formulas into \(\Pi_{\mathrm{no}}\) would give SAT a coNP certificate: compute the image, then check a no-witness of that image. Completeness uses the promise on the image. Soundness uses the fact, already recorded above, that a satisfiable formula has no such witness. SAT in coNP yields \(\mathrm{NP} = \mathrm{coNP}\). The same reduction, composed with the quasipolynomial enumeration for P3, would also put NP in quasipolynomial time. Both are consequences of the definitions in this note. Neither is a new structural theorem, and no such reduction is claimed.

The same counting does not put P3 in deterministic polynomial time. A problem can have short witnesses in both directions and still have no known polynomial-time decision procedure. The decision procedure that the backdoor literature does supply, on this promise, is the quasipolynomial enumeration in the promise-problem note. Short witnesses explain why that enumeration's accept and reject answers can be checked; they do not replace the enumeration by a polynomial search.

Szeider's evaluation bound already says that a supplied strong backdoor of size \(k\) decides the formula in time \(2^k n^{\alpha}\). At logarithmic \(k\) the witness is exactly that supplied backdoor plus the traces the evaluator produces. Hemaspaandra and Narváez use the same objects as the reason constant backdoors would collapse P and NP, and polylogarithmic easy backdoors would put NP in quasipolynomial time. Neither paper, in the text read here, uses the name \(\mathrm{PromiseNP} \cap \mathrm{PromiseCoNP}\) for \(\mathcal{L}_c\). The packaging in this note is the definition above applied to their objects. It should be cited as that application, not as a new structural discovery.

## Resolution size

The no-witness also builds a refutation. This is the forward direction asked in the Phase 3B charge. The converse is stated after the size bound, and it is not given a general proof.

Let \(F\) be unsatisfiable and let \(B\) be a strong unit-propagation backdoor of size \(k\). For each assignment \(\tau\) of \(B\), unit propagation derives the empty clause. Buss's draft chapter on proof complexity and SAT solving, in the sections read from `ProofComplexityChapter_June17.pdf`, records the standard correspondence: unit propagation on \(F\) together with the decision units derives a contradiction if and only if those clauses have a unit-resolution refutation, and a DPLL search with \(S\) recursive calls converts into a tree-like resolution refutation of at most \(S\) clauses. Hoffmann, Gomes, and Selman, MPI-I-2005-2-001, state the size consequence used here in the opening of that report: a logarithmic backdoor yields a polynomial DPLL tree. The count below is written out so the translation cost is explicit.

On one branch the conflict walk starts from the falsified clause and resolves, once each, with the reason clause of each propagated literal. Each reason clause is an input clause of \(F[\tau]\). The derived clause is used once, as the spine of the next resolution. The derivation is a path, hence tree-like, and its length is at most the number of propagations plus one, which is \(O(N)\).

Across a decision variable the two branch refutations combine as follows. A refutation of \(F[x = 1]\) uses clauses of \(F\) with the literal \(\neg x\) deleted when it was falsified. Restoring \(\neg x\) to every clause that lost it produces a tree-like derivation from \(F\) of size \(O(N)\). If some shortened clause was used, the restored derivation ends in the unit \((\neg x)\). If none was used, \(F\) was already refuted without \(x\) and the restored derivation ends in the empty clause. The opposite branch likewise produces \((x)\), or the empty clause. One resolution step covers the case in which both branches produce complementary units. Doing this at every node of the complete binary tree on \(B\) multiplies the cost by \(2^k\). The resulting tree-like refutation has size \(O(2^k N)\).

If \(k \leq c \log_2 N\), then \(2^k \leq N^{c}\) and the refutation has size \(O(N^{c+1})\). Every unsatisfiable member of \(\mathcal{L}_c\) therefore has a polynomial-size tree-like resolution refutation.

The existence of that refutation is not an algorithm that finds it. Beame and Pitassi's tree-like simulation runs in time roughly \(n^{\log S}\) for a proof of \(S\) lines. On these instances \(S\) is polynomial, so the simulation is quasipolynomial, in the same range as backdoor enumeration. Their algorithm is allowed to return any tree-like refutation. It is a decision procedure for the unsatisfiable members of \(\mathcal{L}_c\) only because the size bound above says a short refutation exists. It does not decide the satisfiable members.

## The converse

A polynomial-size tree-like refutation produces a DPLL tree of polynomial size. The depth of that tree can be linear in the size. A strong unit-propagation backdoor of size \(k\) produces a tree of depth \(k\) and of size \(\Theta(2^k)\) in the complete case. A bound on the number of clauses therefore does not, by itself, bound \(b_{\mathrm{UP}}\) by \(O(\log N)\).

That accounting does not yet exhibit an infinite family on which the minimum backdoor is superlogarithmic while some tree-like refutation is polynomial. One candidate was checked and is not promoted. The formula \(C_n\) has variables \(a_1,\ldots,a_n\), guards \(b_1,\ldots,b_{n-1}\), and shields \(p, q\). Its clauses are \((p \lor a_1)\), \((\neg p \lor a_1)\), \((q \lor \neg a_n)\), \((\neg q \lor \neg a_n)\), and, for each \(i < n\), the pair \((\neg a_i \lor b_i \lor a_{i+1})\) and \((\neg a_i \lor \neg b_i \lor a_{i+1})\). Resolving each guard pair produces \((\neg a_i \lor a_{i+1})\); resolving the shield pairs produces \((a_1)\) and \((\neg a_n)\); the chain then derives the empty clause in \(O(n)\) steps, and each derived unit is used once, so the refutation is tree-like of size \(O(n)\). The set \(\{a_1,\ldots,a_n\}\) is a strong unit-propagation backdoor: any assignment with a descent \(a_i\) true and \(a_{i+1}\) false makes the guard pair a contradictory unit pair, \(a_1\) false contradicts the \(p\) pair, and \(a_n\) true contradicts the \(q\) pair. So \(b_{\mathrm{UP}}(C_n) \leq n\).

`scripts/phase3b_chain_check.py` exhausts subsets for \(n \in \{2,3,4\}\). For each of those lengths the minimum strong unit-propagation backdoor has size \(n\), and the payload set meets it. Initial unit propagation returns UNKNOWN. Those lengths are too small to separate size \(n\) from \(O(\log N)\), and the matching lower bound was not proved for every \(n\). The formula is recorded as a finite check. It is not a counterexample to the converse.

No paper opened in Phase 3B states the converse as a theorem. Hoffmann, Gomes, and Selman state the forward DPLL-size bound and describe the converse direction as still under investigation in that 2005 report. The converse remains unproved in this laboratory.

## Automatability does not move onto the promise class

de Rezende's Theorem 1.1, in ECCC TR21-033, and the corrected reading on her publications page, bound algorithms that refute every unsatisfiable CNF and whose time is measured against the shortest tree-like proof. Carenini and de Rezende, CCC 2025, do the same for tree-like \(k\)-DNF resolution under randomized ETH. An algorithm for P3 is required to be correct only on \(\mathcal{L}_c\), and on satisfiable as well as unsatisfiable inputs. It is not an automatability algorithm for tree-like resolution.

The hard formulas in de Rezende's reduction, Theorem 2.4 of that report, have tree-like refutations of size \(\mathrm{poly}(m) \cdot 2^{O(\sqrt{n})}\) in one case and require exponential polynomial-calculus refutations in the other. The report does not show that those formulas lie in \(\mathcal{L}_c\). A lower bound for automating every short tree-like proof is not a lower bound for deciding \(\mathcal{L}_c\). The polynomial refutations implied by logarithmic unit-propagation backdoors therefore do not inherit those ETH or randomized-ETH statements.

Alekhnovich and Razborov's consequence, as re-proved in de Rezende's Theorem 1.1(iii), is that polynomial-time automatability of tree-like resolution on all unsatisfiable formulas yields \(\mathrm{W[P]} = \mathrm{FPT}\). The same restriction applies: the hypothesis is an algorithm for every unsatisfiable formula, not an algorithm for \(\mathcal{L}_c\).
