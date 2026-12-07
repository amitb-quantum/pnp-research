# Structural tractability survey

Date: 2026-12-07. Question under review: can structural information in a Boolean constraint system name a small set of decisions that leaves a residual problem in a polynomial-time class?

The question is not new. Williams, Gomes, and Selman formulated it in 2003. The parameterized complexity of finding those decisions was then classified for Horn, 2-CNF, unit propagation, heterogeneous unions, backdoor depth, and backdoor DNFs. This file records what was read, what was only seen as a citation, and what those theorems already do to the Phase 3 directions.

P versus NP is untouched.

## How to read the status words

A theorem below is "read" when the retrieved text of that paper contains the statement and the surrounding definitions. Proofs were not re-derived line by line. A result is "cited by a paper that was read" when this laboratory did not open the original. Those citations are not promoted to inspected theorems.

## Williams, Gomes, and Selman, 2003

Source. "Backdoors To Typical Case Complexity", IJCAI 2003, proceedings item 167. Full PDF text retrieved from the IJCAI proceedings. Page numbers were not printed in the text extraction, so none are invented here.

Definitions. A sub-solver either rejects or decides correctly, runs in polynomial time, decides a trivially empty instance and a trivially contradictory instance, and is closed under one-variable restriction. A backdoor is a nonempty set of variables with at least one assignment that makes the sub-solver return a satisfying assignment. A strong backdoor is a nonempty set such that every assignment makes the sub-solver return a satisfying assignment or conclude unsatisfiability. A backbone, in their definition, is a set with a unique partial assignment that leaves the instance satisfiable. Backbones and backdoors are different objects.

Model. Decision and search for SAT and CSP, with a polynomial-time sub-solver as an oracle that may reject.

Theorem content that was readable. Given a strong backdoor `S` over a domain of size `|D|`, the remaining search tries `|D|^|S|` assignments. For Boolean variables this is `2^|S|`. The paper's empirical claim is that some practical instances have small sets of this kind. That is not a worst-case existence theorem.

Detection. Not settled by an algorithm in the sections read. The contribution is the definition and the typical-case measurements.

Evaluation. `2^k` calls once the set is known, times the cost of the sub-solver and of writing each restriction.

Limitations. The sub-solver may reject. A small weak backdoor says nothing about unsatisfiable instances. The set of all variables is a trivial strong backdoor. Small typical-case sets are not a promise that every formula has a small set.

Relevance. This is the source of R002 and of the conditional bound `2^k · poly(N)`. Later papers make the class `C` syntactic and study detection.

## Nishimura, Ragde, and Szeider, 2004

Source. "Detecting Backdoor Sets with Respect to Horn and Binary Clauses", SAT 2004. PDF retrieved from the SAT 2004 programme. The TU Wien record gives pages 96–103. The PDF text itself was the text that was read.

Definitions. `B` is a weak `C`-backdoor if some assignment `τ` of `B` makes `F[τ]` satisfiable and a member of `C`. `B` is a strong `C`-backdoor if every assignment of `B` makes `F[τ]` a member of `C`. Here `C` is Horn or 2-CNF. Horn satisfiability is attributed to Dowling and Gallier. 2-CNF satisfiability is attributed to Aspvall, Plass, and Tarjan. Those two algorithm papers were not opened.

Theorems read.

- Theorem 1. Weak Horn-backdoor and weak 2-CNF-backdoor are W[2]-hard, by reduction from a hitting-set variant.
- Theorem 2. Strong Horn-backdoor detection of size `k` runs in `O(2^k N)`. The search branches on one of the two positive literals of a non-Horn clause and deletes that variable.
- Theorem 3. Strong 2-CNF-backdoor detection runs in `O(3^k N)`, branching on one of three literals of a clause of width greater than 2.
- Theorem 4. Satisfiability of formulas with strong `C`-backdoor size as the parameter is fixed-parameter tractable: at most `2^k` restrictions, each solved in linear time.
- Theorems 6 and 7. The unparameterized strong problems are NP-complete, by reduction from vertex cover. Lemma 2 identifies strong backdoors with deletion backdoors for these two classes: `F - B` is in `C`.

Assumptions. Membership and satisfiability for `C` are polynomial, which holds for these two syntactic classes. The `O(2^k N)` bound counts a linear scan per node of a search tree of size at most `2^k`.

Detection versus evaluation. Detection of a strong set is FPT and, without the parameter, NP-complete. Evaluation of a given strong set is `2^k` linear-time solves. Weak detection is not FPT unless W[2] = FPT. The paper notes that W[2] = FPT would yield a `2^{o(n)}` algorithm for SAT, citing the parameterized-complexity consequence they use. That consequence was not re-proved here.

Limitations. The algorithms do not extend, inside this paper, to unit propagation. The authors list further base classes as open questions at the end. Later papers answer several of those questions. A formula need not have a small strong backdoor.

Relevance. R001, for Horn and 2-CNF after assigning `O(log N)` variables, is Theorem 2 or Theorem 3 followed by Theorem 4. The slice `k ≤ c log_2 N` is polynomial because `2^{c log_2 N} = N^c` and `3^{c log_2 N} = N^{c log_2 3}`. See the foundations note.

## Szeider, DLL subsolvers

Source. "Backdoor Sets for DLL Subsolvers", TU Wien PDF corresponding to DOI `10.1007/s10817-005-9007-9`. The journal is the Journal of Automated Reasoning. The PDF text was read through Theorem 1. The DOI year fragment is 2005.

Definitions. Sub-solvers `up`, `pl`, and `up+pl` are the incomplete algorithms that apply unit propagation, pure-literal elimination, or both, and give up when a branch would be required. A weak `S`-backdoor has one assignment on which `S` returns a satisfying assignment. A strong `S`-backdoor has every assignment decided by `S`.

Theorem read. Theorem 1: weak and strong detection are W[P]-complete for each of the three sub-solvers. The brute-force procedure stated in the introduction tries every set of size at most `k` and every assignment of that set, in time `O(2^k n^{k+α})` when the sub-solver costs `n^α`.

Assumptions. Standard parameterized complexity. The paper records that an FPT algorithm for a W[P]-complete problem would put `n`-variable SAT in time `2^{o(n)}`, citing Abrahamson, Downey, and Fellows. That citation was not opened.

Detection. W[P]-complete. The published general algorithm is the brute-force bound above, which is XP-type because of `n^k`, not FPT.

Evaluation. Given the set, `2^k` runs of a polynomial propagation procedure.

Limitations. W[P]-completeness does not decide the complexity of the single slice `k = O(log n)`. On that slice the published bound becomes quasipolynomial rather than polynomial. This laboratory did not find, in the papers opened below, a theorem that puts that slice in P or proves it NP-hard. Absence of such a theorem from the documents that were opened is not itself a proof that the slice is open. It is recorded as unresolved after this review, and it is not adopted as a laboratory hypothesis. See the Phase 3 report.

Relevance. R002 and R004. Unit propagation and pure-literal elimination are already the sub-solvers in this theorem. H002 is the special case `k = 0`: the sub-solver gives up.

## Dilkina, Gomes, and Sabharwal on detection

Source. "Tradeoffs in the Complexity of Backdoor Detection", Cornell PDF `backdoorsCP07.pdf`. The full PDF text was retrieved. A proceedings page range was not printed in the extraction, so none is added.

Definitions. Strong `S`-backdoor as above. Deletion `C`-backdoor: `F - B` is in `C`, with no use of the truth assignment beyond deleting the variables. `C{}` is `C` plus every formula that contains the empty clause.

Theorems read.

- Theorem 1. For `C` equal to Horn or 2-CNF, deciding a strong `C{}`-backdoor of size `k` is NP-hard and coNP-hard. The coNP-hardness argument reduces unsatisfiability to backdoor detection by attaching a disjoint formula that supports large strong backdoors.
- Theorem 2. There is an explicit family whose smallest strong renamable-Horn backdoor has size `Θ(log n)` and whose deletion renamable-Horn backdoors have size `Θ(n)`.

The paper also records Szeider's W[P]-completeness for UP, PL, and UP+PL, and the equivalence of strong and deletion backdoors for plain Horn and plain 2-CNF.

Assumptions. The coNP-hardness is unconditional. The phrase "harder than NP" in the abstract is conditional on NP ≠ coNP, because a problem that is both NP-hard and coNP-hard lies in neither class unless NP = coNP. The hardness reductions themselves do not need that assumption.

Detection. Leaves NP, in the sense of Theorem 1, as soon as empty-clause detection is added to the syntactic class.

Evaluation. Unchanged in form: `2^k` calls if a strong set is known. Empty-clause detection can make the smallest such set much smaller. The graph-coloring percentages in the paper are experimental upper bounds obtained from solver traces, not worst-case sizes.

Limitations. A smaller backdoor under a stronger sub-solver can be harder to recognize. Empirical smallness on a benchmark is not a complexity classification.

Relevance. R001 cannot quietly add "the residual is Horn or contains an empty clause" and keep Nishimura's NP membership. That enrichment is Theorem 1.

## Dilkina, Gomes, and Sabharwal, 2014, dynamic sub-solvers

Source. "Tradeoffs in the complexity of backdoors to satisfiability: dynamic sub-solvers and learning during search", Annals of Mathematics and Artificial Intelligence 70(4):399–431, 2014. DOI `10.1007/s10472-014-9407-9`. Cornell PDF retrieved and read for the definitions, Theorem 1, Theorem 2, and the probing and learning sections. The experimental tables were sampled, not re-run.

Definitions. Probing, also called the failed-literal rule, assigns a literal, runs propagation, and forces the opposite literal if the trial is contradictory. The paper defines sub-solvers PROB and PROB+PL that repeat this to closure. A learning-sensitive backdoor allows clauses inferred on one branch to be used on later branches. The paper proves, by a constructed example, that the smallest backdoor that may use clause learning can be exponentially smaller than a traditional strong backdoor that may not.

Detection. The new worst-case theorems in the sections read are the same empty-clause and renamable-Horn results as in the earlier detection paper, stated again as Theorems 1 and 2. Probing backdoors are studied empirically by recording the branch variables of Satz-Rand. That is an upper bound on backdoor size for those runs. It is not an FPT algorithm.

Evaluation. Once the branch set of a completed solver run is known, the definition checks that every assignment is decided without further branching. That check is `2^k` propagation calls. It is only meaningful after the solver has already produced the set. Using a complete SAT solver to find the set is circular if the goal is a polynomial-time decision procedure: the solver may hide exponential work.

Limitations. Learning-sensitive size depends on the order of branches and on which clauses are kept. An exponential separation for one construction does not yield a polynomial algorithm for SAT.

Relevance. R002. Adaptive choice, probing, and learning during search are this paper. A method that calls a SAT oracle to pick the next variable has not escaped the oracle.

## Gaspers, Misra, Ordyniak, Szeider, and Živný, 2014

Source. "Backdoors into Heterogeneous Classes of SAT and CSP", AAAI 2014. DOI `10.1609/aaai.v28i1.9111`. The AAAI text retrieval was read, including the abstract's theorem summary and the example `F_n`. The user's longer PDF link was not fetched as a separate file. Proof details that did not appear in the retrieved text were not reconstructed.

Definition. A strong backdoor into a union of classes allows different assignments of the same set to land in different classes of the union.

Example read. `F_n` has a clause `(x ∨ ¬a_1 ∨ … ∨ ¬a_n)` and clauses `(¬x ∨ b_i ∨ c_i)`. Every strong Horn-backdoor and every strong 2-CNF-backdoor has size `Ω(n)`. The singleton `{x}` is a strong backdoor into Horn ∪ 2-CNF, because one value of `x` leaves a Horn formula and the other leaves a 2-CNF.

Theorems named in the retrieved text. Theorem 1: strong-backdoor detection into Horn ∪ 2-CNF is fixed-parameter tractable. Theorem 2: some other unions are W[2]-hard. Theorem 3: bounding clause length by the parameter restores fixed-parameter tractability in the cases they consider. The CSP half, Theorem 4, is parameterized by backdoor size, domain size, and maximum arity together.

A later paper that was read, Ordyniak, Schidler, and Szeider on backdoor DNFs, cites the Horn ∪ 2-CNF algorithm as producing a branching set of size at most 5. That citation is why the foundations note treats the dependence as single-exponential. The constant 5 was not re-derived from the AAAI text.

Detection. FPT for the heterogeneous pair that R005 asks about. W[2]-hard for some other pairs, so heterogeneity is not free.

Evaluation. Still one restriction per assignment of the set. Each branch picks the polynomial algorithm for whichever class it landed in.

Limitations. Horn ∪ dual-Horn is among the combinations later papers treat as hard to detect. Componentwise tractability without a shared backdoor is the easier special case in which each component is already inside one Schaefer class. Finding connected components is polynomial and does not require a backdoor. If a component is an unrestricted 3-CNF, splitting the formula does not make that component tractable.

Relevance. R005 is Theorem 1 of this paper, together with the connected-component clause in the later depth definition.

## Backdoor depth

Source. Dreier, Ordyniak, and Szeider, "SAT backdoors: Depth beats size", Journal of Computer and System Sciences 142 (2024) 103520. DOI `10.1016/j.jcss.2024.103520`. Author manuscript retrieved from the TU Wien repository, and the journal landing text. arXiv `2202.08326` is the preprint identifier supplied for this paper. The manuscript's theorem statements were read.

Definition. If `F` is in `C`, the depth is 0. If `F` is not connected, the depth is the maximum depth of its incidence-graph components. Otherwise the depth is one plus the minimum, over variables `x`, of the maximum depth of the two restrictions `F[x=0]` and `F[x=1]`. A component `C`-backdoor tree certifies the recursion. Bounded size implies bounded depth. The converse is false: depth may stay bounded while the total number of backdoor variables grows.

Theorems read. Theorem 19: for the Schaefer clause classes `C_{α,s}`, in time `2^{2^{2^{O(d)}}} |F|`, either build a component backdoor tree of depth `2^{2^{O(d)}}` or conclude that the depth exceeds `d`. Corollary 20: satisfiability is linear-time for formulas of bounded depth into Horn, dual-Horn, or 2-CNF. Bounded means constant depth, so the tower is constant.

One bibliographic defect in the retrieved abstract: it attributes linear-time Horn satisfiability to Aspvall, Plass, and Tarjan and linear-time 2-CNF satisfiability to Dowling and Gallier. Nishimura, Ragde, and Szeider attribute those two results in the opposite way. The algorithms are not re-cited from the swapped sentence.

Detection. Fixed-parameter approximation, with a tower in `d`. Constant `d` is linear time. Logarithmic `d` does not become polynomial under this particular function.

Evaluation. A tree of depth `d` determines an exponential-in-`d` number of leaves in the worst case. Constant depth keeps that factor constant. The paper's point is that the variables on different branches need not form a small set. The expensive object can be the depth, not the cardinality.

Limitations. The tower is the limitation that matters for R001. "Depth `O(log N)`" is a different promise from "bounded depth", and Corollary 20 does not cover it.

Relevance. R001, R002, and R005. The component clause is the precise distinction between a global Horn-or-2-CNF test and a componentwise test.

## Backdoor DNFs

Source. Ordyniak, Schidler, and Szeider, "Backdoor DNFs". Journal version DOI `10.1016/j.jcss.2024.103547`, published 2024. An earlier IJCAI 2021 text, proceedings item 194, was also retrieved. The journal text was the one used for theorem numbers.

Definition. A set `G` of partial assignments is a `C`-backdoor DNF when every `F[τ]` for `τ` in `G` lies in `C`, and the terms that represent those partial assignments form a tautological DNF. Every assignment of the variables that appear is therefore covered by some term. Backdoor trees are the special case in which the terms are the leaves of one decision tree. The paper shows, as Theorem 1, formulas whose smallest Horn-backdoor DNF uses `s - 2` fewer variables than a smallest Horn-backdoor tree, with the DNF of size `s + 2` and the tree of size `2s`. The authors say they do not have an exponential separation between DNF size and tree size.

Theorems read. Detection of backdoor DNFs and of backdoor trees is fixed-parameter tractable for Horn, dual-Horn, and 2-CNF, parameterized by the number of terms or leaves, including heterogeneous unions of Horn with 2-CNF and of dual-Horn with 2-CNF. Theorem 4 in the journal text says the combination of Horn with dual-Horn does not stay FPT in the same way. Given `G`, satisfiability is decided in time `|G| · |F|^{O(1)}` by solving one tractable restriction per term.

Detection. FPT in the number of terms, for the classes just named. The algorithm is more than subset enumeration: the paper explains why a subset-minimal backdoor set does not always underlie a smallest DNF.

Evaluation. Proportional to the number of terms, not necessarily to `2^k` for `k` the number of distinct variables. A polynomial-size DNF, once written down, yields a polynomial decision. Finding that DNF is the FPT problem, not a free preprocessing step.

Limitations. A tautological DNF of partial assignments is itself a certificate that can be large. FPT detection does not say every formula has a small DNF. Horn combined with dual-Horn is an explicit negative case.

Relevance. R002. If the critical decisions are a DNF rather than a single set, the object is still one of the published certificates, and its detection complexity is already stated.

## Schaefer, 1978

Source. "The Complexity of Satisfiability Problems", STOC 1978. ACM text retrieved, DOI `10.1145/800133.804350`. Theorem 2.1 and the list (a)–(f) were read. The full proof in Sections 2–4 was not rechecked line by line.

Theorem 2.1, as printed. Let `S` be a finite set of logical relations. If `S` satisfies one of (a)–(f), then `SAT(S)` is polynomial-time decidable. Otherwise `SAT(S)` is log-complete in NP. The six conditions are: every relation is 0-valid; every relation is 1-valid; every relation is definable by a CNF with at most one negated literal per clause; every relation is definable by a CNF with at most one unnegated literal per clause; every relation is definable by a CNF with at most two literals per clause; every relation is the solution set of linear equations over GF(2). In the usual names, the third of these is dual-Horn, the fourth is Horn, the fifth is 2-CNF, and the sixth is affine. Schaefer notes that there is no intermediate case unless P = NP, because otherwise the NP-complete side would also be polynomial.

Model. Satisfiability of constraint languages with a fixed finite set of relations. This is not parameterized by a backdoor.

Detection and evaluation. On the polynomial side, the decision procedure is the algorithm for that class. There is no backdoor to find. On the NP-complete side, the theorem is a hardness result.

Limitations. The dichotomy is for a fixed finite `S`. It does not say that every CNF family with a bounded backdoor is one of these six, and it does not say the converse. Affine formulas are polynomial-time solvable and are not Horn or 2-CNF. Phase 1 already solved one full-rank GF(2) system by elimination; that was a linear-algebra instance, not a backdoor theorem. 0-valid and 1-valid formulas are not closed under restriction, which is why the backdoor papers that were read restrict attention to classes that are.

Relevance. Any family proposed under R001 has to be compared with this list before it is called unresolved. Landing in Horn, dual-Horn, 2-CNF, or affine is an established polynomial case.

## Resolution

Cook and Reckhow, 1979, was read in Phase 2. A proof system is a polynomial-time onto function. Tautologies have a polynomially bounded proof system if and only if NP is closed under complementation. They leave conventional systems unresolved and conjecture that none is polynomially bounded. p-simulation transfers polynomial boundedness to the simulating system, so a lower bound for a weak system does not bound a stronger one.

Haken's exponential resolution lower bound for the pigeonhole principle was not opened. It is not cited here as a re-read proof. The consequence that would matter for R004 is narrow even if that paper is granted: a superpolynomial lower bound on resolution refutations lower-bounds proof systems that p-simulate resolution only in the contrapositive direction. It does not lower-bound every SAT algorithm, and it is not P ≠ NP. Option B of Phase 2, a machine-checked pigeonhole proof, stays deferred.

## What was not opened

- The 2025 survey "Backdoors to satisfaction continued", DOI `10.1016/j.cosrev.2025.100868`. Search snippet only. Abstract sentence: a continuation of a 2012 survey of parameterized backdoor results for size, depth, and treewidth. Authors were not displayed in the snippet, so none are stated. No theorem from this survey is used.
- Haken 1985.
- Dowling and Gallier, and Aspvall, Plass, and Tarjan, except as cited by Nishimura, Ragde, and Szeider.
- The full proof of Schaefer's dichotomy.
- A systematic retrieval of every paper after the 2024 journal articles. The searches that were run returned the depth paper, the DNF paper, and the 2025 survey snippet. Nothing in those hits was a polynomial-time algorithm for unrestricted SAT.

## Answer to the review question

For strong backdoors into Horn, 2-CNF, and Horn ∪ 2-CNF, detection is fixed-parameter tractable with a single-exponential dependence in the papers and citations read, and evaluation is `2^k` polynomial-time solves. The slice of logarithmic backdoor size is therefore polynomial time for those classes. For unit propagation, pure literals, and their combination, detection is W[P]-complete and the published general algorithm is not polynomial on the logarithmic slice. Backdoor depth and backdoor DNFs refine the certificate. They do not leave a residual problem of the kind R001–R005 describe that is both precisely defined and outside these theorems.

The finite controls in `results/raw/phase3_controls.json` match this picture and do not extend it.
