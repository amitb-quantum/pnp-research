# Phase 3B final feasibility report

Date: 2026-12-07. Commit under review: the Phase 3 commit `75640a5395f68a48b39575c96d2dc0993cfabe40`, plus the Phase 3B notes made after it. Phase 4 is not started. Claim C020 is unchanged and remains deferred.

## Decision

**NO-GO.** Close the SAT-backdoor direction.

P versus NP is unresolved. This phase does not assert that the logarithmic unit-propagation question has been solved, and it does not assert that the question has been proved open. It asserts that the laboratory should stop work on it.

R001–R005 stay closed. No replacement hypothesis is proposed.

## The question

For a fixed constant \(c > 0\), let \(\mathcal{L}_c\) be the CNFs whose smallest strong unit-propagation backdoor has size at most \(c \log_2 N\). Is there one deterministic algorithm that decides satisfiability on every formula in \(\mathcal{L}_c\) in time polynomial in \(N\), without receiving a backdoor?

The algorithm is not required to find the backdoor or to recognize \(\mathcal{L}_c\). Those are the separate problems P2 and P4 in `theory/complexity/LOGARITHMIC_UP_PROMISE_PROBLEM.md`. Hardness of either one is not hardness of this decision problem.

## Classification

**Not resolved by the available literature.**

The opened texts do not contain a deterministic polynomial-time algorithm for this promise problem. They also do not contain a conditional hardness theorem whose hypothesis is membership in \(\mathcal{L}_c\). The 2026 survey of Gaspers and Szeider was not obtained as full text, so it is not cited either way. Failure to read that seven-page article is not a proof that the question is open.

The question is not unrestricted SAT. The quasipolynomial enumeration below is correct only on the promise. Outside the promise it is not guaranteed to decide satisfiability correctly. Absence of a small strong unit-propagation backdoor does not by itself force rejection of a satisfiable formula: a weak backdoor or one successful branch may still return a model. Dilkina, Gomes, and Sabharwal record satisfiable Horn formulas with no small strong unit-propagation backdoor. Those examples show that the promise can fail. They do not show that the enumeration rejects every such formula.

## What the literature already gives

Szeider's brute-force bound decides detection, and therefore decides satisfiability on the promise, in time \(O(2^k n^{k+\alpha})\) for backdoor size \(k\). At \(k \leq c \log_2 N\) the time is \(2^{O((\log N)^2)}\). P3, P2, and P4 are in deterministic quasipolynomial time. P1 on a logarithmic list is in deterministic polynomial time, because evaluation of a supplied set is \(2^k \mathrm{poly}(N)\).

Hemaspaandra and Narváez, Theorems 3.5 and 3.6 in the arXiv HTML that was read, locate the sizes at which an easy backdoor can still leave an NP-complete polynomial-time recognizable family. Size \(n^{1/k}\) is possible if P ≠ NP. Constant size forces P = NP. Size \((\log n)^{O(1)}\) with a polynomial-time finder puts NP in quasipolynomial time. If an NP-hard family of CNF formulas admitted logarithmic-size strong unit-propagation backdoors that could be found in deterministic polynomial time, satisfiability for that family would become polynomial-time decidable, implying P = NP. The existence of such an algorithm for a restricted promise class alone would not establish this conclusion. That is why this promise problem is a poor place to look for an NP-hardness proof: a polynomial-time many-one reduction from SAT into \(\mathcal{L}_c\) would compose with the quasipolynomial enumeration and put NP in quasipolynomial time.

Li, Fleming, Vinyals, Pitassi, and Ganesh prove a high-probability bound of \(n^{O(c)}\) for unsatisfiable formulas in a restarted VSIDS model, under a definition that requires a conflict on every backdoor assignment. Logarithmic \(c\) makes that bound quasipolynomial. It is not a deterministic algorithm for the full promise problem.

W[P]-completeness of parameterized detection does not decide this slice. An algorithm obliged to work for every parameter \(k\) in time \(f(k) N^{O(1)}\) would collapse W[P] to FPT. An algorithm obliged to work only for \(k \leq c \log_2 N\) is a different obligation. The brute-force bound is already quasipolynomial on that thin set of parameters, so the slice is not evidence for P ≠ NP and not evidence for P = NP.

## Certificates and proofs

Satisfiable members of \(\mathcal{L}_c\) have ordinary polynomial witnesses. Unsatisfiable members have polynomial witnesses consisting of a logarithmic strong backdoor and a unit-propagation trace for every assignment. Under the definition in `theory/complexity/BACKDOOR_CERTIFICATE_COMPLEXITY.md`, the promise problem lies in \(\mathrm{PromiseNP} \cap \mathrm{PromiseCoNP}\). Unrestricted SAT is not placed in \(\mathrm{NP} \cap \mathrm{coNP}\). Short witnesses on both sides do not yield a polynomial-time decision procedure.

Every unsatisfiable formula with a strong unit-propagation backdoor of size \(k\) has a tree-like resolution refutation of size \(O(2^k N)\). Logarithmic \(k\) makes that refutation polynomial. Hoffmann, Gomes, and Selman already state the DPLL-size consequence of a logarithmic backdoor. Beame and Pitassi find some tree-like refutation of size \(S\) in time roughly \(n^{\log S}\), which is quasipolynomial when \(S\) is polynomial, and which does not decide satisfiable instances. The converse implication, from a polynomial tree-like refutation back to a logarithmic unit-propagation backdoor, was not proved. A chain formula checked for lengths 2, 3, and 4 is not an asymptotic counterexample. de Rezende's automatability lower bounds, including the corrected randomized-ETH reading, and the Carenini–de Rezende bound for tree-like \(k\)-DNF resolution, apply to algorithms that work on every unsatisfiable formula. They were not transferred onto \(\mathcal{L}_c\).

## Why the remaining gap is not a laboratory target

The gap between the known upper bound and deterministic polynomial time is the gap between \(2^{O((\log N)^2)}\) and \(N^{O(1)}\) for one promise problem that already has short witnesses in both directions. Closing it by an NP-hardness proof contradicts the upper bound unless NP is in quasipolynomial time. Closing it by quoting W[P]-completeness uses a theorem about a larger parameterized problem. Closing it by quoting resolution automatability uses theorems about a larger set of formulas. Closing it by a new polynomial algorithm would be a genuine algorithmic result about a W[P]-complete detection problem's logarithmic slice, and no technique for that algorithm was identified. Closing it by a superpolynomial lower bound would be a general lower bound for a problem in quasipolynomial time, which this project has no method for.

That is enough to stop. The unread 2026 survey is recorded as unread. Reading it would correct the ledger if it contains the missing theorem. It is not a reason to keep a research direction open in advance of that text.

## Boundaries preserved

C020 stays unresolved. The operation-count theorem is still not a Turing-machine theorem. No Phase 4 work was done. No solver campaign was run. The only execution was `scripts/phase3b_chain_check.py`, on chain lengths 2, 3, and 4, and it is not cited as a theorem.
