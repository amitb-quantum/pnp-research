# The logarithmic unit-propagation promise problem

This note fixes four problems that Phase 3 left as one slice. The definitions of restriction and of a strong backdoor are those in `theory/complexity/BACKDOOR_COMPLEXITY_FOUNDATIONS.md`. The subsolver is unit propagation: while a unit clause exists, assign its literal and simplify; the empty clause is unsatisfiable; the empty clause list is satisfiable; if neither occurs, the subsolver rejects the input. Rejection is not an unsatisfiability answer.

Let \(N\) be the encoded length of a CNF \(F\), in the same sense as the Phase 3 foundations note. Let \(b_{\mathrm{UP}}(F)\) be the number of variables in a smallest strong unit-propagation backdoor. The empty set is allowed, as in Szeider and in Nishimura, Ragde, and Szeider. Williams, Gomes, and Selman required a nonempty set; the empty set only makes \(b_{\mathrm{UP}}\) smaller, so every upper bound below still applies.

Fix a constant \(c > 0\). The promise class is

\[
\mathcal{L}_c = \{\, F : b_{\mathrm{UP}}(F) \leq c \log_2 N \,\}.
\]

## The four problems

### P1. Verify a supplied set

Input: a CNF \(F\) and an explicit list \(B\) of distinct variables of \(F\).

Output: accept if and only if every assignment of \(B\) is decided by unit propagation.

There is no promise. The deterministic procedure runs unit propagation on all \(2^{|B|}\) restrictions. If unit propagation on \(n\) variables costs \(n^{\alpha}\), the time is \(O(2^{|B|} n^{\alpha})\). Parameterized by \(|B|\), this is fixed-parameter tractable. Parameterized detection, which asks whether any set of size \(k\) exists, is the W[P]-complete problem in Szeider's Theorem 1. Verification of one supplied list is a different problem.

When \(|B| \leq c \log_2 N\), the same procedure is polynomial, because \(2^{|B|} \leq N^{c}\). No conditional lower bound for this restricted verification problem was found in the texts read in Phase 3B. The W[P]-completeness theorem does not apply to it.

### P2. Find a logarithmic backdoor under the promise

Input: a CNF \(F\), with the promise \(F \in \mathcal{L}_c\).

Output: a set \(B\) with \(|B| \leq c \log_2 N\) that passes P1.

Deterministic upper bound: test every set of size at most \(k = \lfloor c \log_2 N \rfloor\) by the P1 procedure. Szeider's published bound \(O(2^k n^{k+\alpha})\) covers this search. Substituting the logarithmic \(k\) produces time \(2^{O((\log N)^2)}\), which is quasipolynomial and not polynomial. The promise guarantees that a set will be found. The same procedure also works without the promise if the output is allowed to be "no set of this size exists"; that version is P4.

A polynomial-time algorithm for P2 would decide satisfiability on \(\mathcal{L}_c\) in polynomial time, because a supplied strong backdoor of size \(k \leq c \log_2 N\) can be evaluated in time \(2^k \mathrm{poly}(N) \leq N^{c} \mathrm{poly}(N)\). That evaluation is the bound already recorded as claim C024. The converse is not claimed: a decision procedure for satisfiability does not by itself have to print the backdoor.

Szeider's W[P]-completeness says that no algorithm of the form \(f(k) N^{O(1)}\) solves detection for every \(k\), unless \(\mathrm{FPT} = \mathrm{W[P]}\). An algorithm that is required to work only for \(k \leq c \log_2 N\) is not such an algorithm. The completeness theorem therefore does not settle P2.

Hemaspaandra and Narváez, Theorem 3.6 in the inspected arXiv HTML, bound a different problem: a polynomial-time recognizable NP-complete family in which a polynomial-time algorithm finds the backdoor. Constant size forces P = NP. Size \((\log n)^{O(1)}\) forces NP into quasipolynomial time. If an NP-hard family of CNF formulas admitted logarithmic-size strong unit-propagation backdoors that could be found in deterministic polynomial time, satisfiability for that family would become polynomial-time decidable, implying P = NP. The existence of such an algorithm for a restricted promise class alone would not establish this conclusion. That reading is a constraint on theorems of the same shape as their Theorem 3.5, whose families are polynomial-time recognizable and whose intersection with SAT is NP-complete. It is not a theorem that P2 has no polynomial-time algorithm on the promise class, because the promise class is not asserted to be polynomial-time recognizable and the instances are not an NP-complete language under many-one reductions. The reduction obstruction is in the next section.

### P3. Decide satisfiability under the promise

Input: a CNF \(F\), with the promise \(F \in \mathcal{L}_c\).

Output: accept if \(F\) is satisfiable and reject if \(F\) is unsatisfiable.

The algorithm is not required to output a backdoor, and it is not required to decide membership in \(\mathcal{L}_c\).

Deterministic upper bound, from the same enumeration as P2. For every set \(B\) of size at most \(k = \lfloor c \log_2 N \rfloor\) and every assignment \(\tau\) of \(B\), run unit propagation on \(F[\tau]\). If it returns a satisfying assignment, accept. If every trial fails, reject.

Correctness on \(\mathcal{L}_c\):

- If \(F\) is satisfiable and \(B^\star\) is a strong unit-propagation backdoor of size at most \(k\), the subsolver decides \(F[\tau]\) for every assignment \(\tau\) of \(B^\star\). At least one such residual is satisfiable, and on that residual the subsolver returns a model. The enumeration reaches that pair \((B^\star, \tau)\) and accepts.
- If \(F\) is unsatisfiable, no assignment of any set is satisfying. Unit propagation is sound, so it never returns a model. The enumeration rejects.

The running time is the Szeider bound at this \(k\), namely \(2^{O((\log N)^2)}\). It is quasipolynomial for each fixed \(c\). The exponent grows with \(c\), and for every fixed \(c \geq 1\) it is not a constant power of \(N\).

This procedure does not recognize \(\mathcal{L}_c\). Outside the promise it is not guaranteed to decide satisfiability correctly. Absence of a small strong unit-propagation backdoor does not by itself force rejection: a weak backdoor, or one assignment on which unit propagation returns a model, can still make the enumeration accept. Dilkina, Gomes, and Sabharwal record satisfiable Horn formulas with no small strong unit-propagation backdoor: a satisfiable Horn formula whose clauses have width at least \(k \geq 2\) has a strong Horn backdoor of size 0 and no strong unit-propagation backdoor of size \(k-2\). That fact shows the promise can fail. It does not show that the enumeration rejects every such formula. Under the promise those examples are excluded. Recognition of the promise is P4.

Randomized upper bound from the literature that was read: Li, Fleming, Vinyals, Pitassi, and Ganesh, Lemma 5 of arXiv:2003.02323v2, solve unsatisfiable formulas in time \(n^{O(c)}\) with high probability in one restarted CDCL model, where \(c\) is the backdoor size in their conflict-only definition. At \(c = \Theta(\log n)\) that time is quasipolynomial. It does not cover satisfiable formulas, and it is not deterministic.

No deterministic polynomial-time upper bound for P3 was found in the texts opened in Phase 3 or Phase 3B. No NP-hardness theorem for P3 was found there either. The following obstruction shows why an ordinary NP-hardness proof is the wrong target.

Suppose there is a polynomial-time many-one reduction from SAT to P3 that sends satisfiable formulas to satisfiable members of \(\mathcal{L}_c\) and unsatisfiable formulas to unsatisfiable members of \(\mathcal{L}_c\). Compose it with the quasipolynomial enumeration. SAT would be in quasipolynomial time, and therefore NP would be as well. The same reduction is also an elementary coNP certificate for SAT. Each unsatisfiable input maps to a member of \(\Pi_{\mathrm{no}}\), which has a polynomial no-witness by the certificate note, and that witness is rejected for every satisfiable formula because unit propagation does not derive the empty clause from a satisfiable residual. SAT in coNP would yield \(\mathrm{NP} = \mathrm{coNP}\), because SAT is NP-complete. Both consequences are counting from definitions already fixed in this note and in the certificate note. Neither is a new theorem, and no such reduction is exhibited. A proof that P3 is NP-hard under that kind of reduction is a proof that NP has quasipolynomial-time algorithms and that \(\mathrm{NP} = \mathrm{coNP}\). Hemaspaandra and Narváez already map the nearby statement: an NP-complete polynomial-time recognizable family with polynomial-time-findable logarithmic backdoors is one of the statements their Theorem 3.6 rules out unless that collapse holds. Their Theorem 3.5 shows that the collapse is avoided at backdoor size \(n^{1/k}\), which is larger than \(c \log_2 N\).

P3 is therefore not a restatement of unrestricted SAT, and a hardness proof for it cannot be a routine reduction unless NP is in quasipolynomial time.

### P4. Recognize the promise

Input: an arbitrary CNF \(F\). No promise.

Output: accept if and only if \(F \in \mathcal{L}_c\).

The enumeration of P2 decides P4. The time is again \(2^{O((\log N)^2)}\). A nondeterministic polynomial certificate is a set of size at most \(c \log_2 N\) together with a unit-propagation trace for every assignment; the certificate note shows that this object has polynomial length and is checkable in deterministic polynomial time. So the language \(\mathcal{L}_c\) is in NP, and also in quasipolynomial time.

A polynomial certificate for the complement was not identified. The complement quantifies over every set of logarithmic size. If \(\mathcal{L}_c\) were NP-complete under many-one reductions, the quasipolynomial algorithm would put NP in quasipolynomial time.

W[P]-completeness concerns the parameterized problem whose input is the pair \((F, k)\) for varying \(k\). P4 fixes \(k\) to a logarithmic function of \(N\). Completeness for the parameterized problem does not place this language outside P, and the quasipolynomial algorithm prevents an NP-completeness proof unless NP is in quasipolynomial time.

## What is and is not resolved

P1, on logarithmic lists, is in deterministic polynomial time by direct evaluation.

P2, P3, and P4 are in deterministic quasipolynomial time by the 2005 brute-force bound. P3 is the promise decision problem. Its algorithm never tests whether the set it is using is a strong backdoor on the accepting branches; one decided satisfiable branch is enough to accept, and exhaustion is enough to reject under the promise. That is a different output from P2 and a different correctness condition from P4.

No text opened in this laboratory places P3 in deterministic polynomial time or proves a conditional lower bound that applies to \(\mathcal{L}_c\) itself. The available conditional lower bounds are about finding backdoors for unbounded \(k\), about NP-complete families with easy larger backdoors, and about automating tree-like resolution on all unsatisfiable formulas. The certificate and resolution notes say what those bounds do not transfer.

This page does not call P3 open. It records the classification used in the Phase 3B report: not resolved by the available literature.
