# Adversarial review of the logarithmic unit-propagation question

Date: 2026-12-07. This review checks the Phase 3B notes for over-claiming. It does not reopen R001–R005.

## Classification

The question is whether, for each fixed \(c > 0\), some deterministic algorithm decides satisfiability for every CNF in

\[
\mathcal{L}_c = \{\, F : b_{\mathrm{UP}}(F) \leq c \log_2 N \,\}
\]

in time \(N^{O(1)}\), without being given a backdoor.

The notes classify that question as **not resolved by the available literature**. That sentence is not a proof that the question is open. The 2026 Gaspers–Szeider survey was not read. A later paper could contain a polynomial algorithm or a hardness theorem. Until its text is in hand, the honest status is the one just stated.

The project decision is separate and is NO-GO. The reason is the absence of a next proof step, not a claim that the mathematical question has been settled.

## Checks against over-claiming

The quasipolynomial algorithm is Szeider's brute-force detection bound at \(k = \lfloor c \log_2 N \rfloor\). Calling it a new algorithm would be false. It decides P3 because, under the promise, a satisfiable formula has a logarithmic strong backdoor and unit propagation returns a model on a satisfiable branch, while an unsatisfiable formula has no model for unit propagation to return. The write-up in `theory/complexity/LOGARITHMIC_UP_PROMISE_PROBLEM.md` separates this from recognition of \(\mathcal{L}_c\).

Hemaspaandra and Narváez, Theorems 3.5 and 3.6 in the inspected arXiv HTML, do not already solve P3. Theorem 3.5 produces NP-complete families with easy backdoors of size \(n^{1/k}\). Theorem 3.6 says the constant-size version of that trio collapses P and NP, and the \((\log n)^{O(1)}\) version puts NP in quasipolynomial time. The \(O(\log n)\) case with a polynomial-time finder is polynomial by the same counting; the HTML states the wider polylogarithmic bound and concludes quasipolynomial time. Neither item is the promise problem without a finder.

Li, Fleming, Vinyals, Pitassi, and Ganesh do not already solve P3. Their strong-backdoor definition in the inspected text requires a conflict on every assignment. The runtime \(n^{O(c)}\) is a high-probability bound for one randomized CDCL configuration. At logarithmic \(c\) it is quasipolynomial. The satisfiable ladder separation uses a linear-size weak backdoor.

W[P]-completeness does not settle the logarithmic slice. The promise-problem note says this again because Phase 3 had already found a search-engine summary that claimed the opposite. That summary remains rejected. An FPT algorithm for every \(k\) would be a collapse of W[P] to FPT, by Szeider's appeal to Abrahamson, Downey, and Fellows, whose paper was not opened. An algorithm used only at \(k = O(\log N)\) is not that FPT algorithm.

The certificate observation is elementary. Packaging it as \(\mathrm{PromiseNP} \cap \mathrm{PromiseCoNP}\) uses a definition written in the certificate note. The opened papers do not use that name for \(\mathcal{L}_c\). The packaging is not a result about unrestricted SAT, and it is not a polynomial-time algorithm. Short proofs in both directions are compatible with the quasipolynomial upper bound already in hand.

The tree-like size bound \(O(2^k N)\) follows the DPLL correspondence in the Buss draft that was read and the logarithmic-backdoor sentence in Hoffmann, Gomes, and Selman, MPI-I-2005-2-001. The step count is written out in the certificate note. It is a size bound for a refutation that exists, not a claim that proof search is polynomial. Beame and Pitassi's \(n^{\log S}\) simulation stays quasipolynomial on these instances.

The converse, polynomial tree-like size implies a logarithmic unit-propagation backdoor, was not proved and was not found as a theorem in the opened papers. A chain formula \(C_n\) has a tree-like refutation of size \(O(n)\) and a strong unit-propagation backdoor of size \(n\). Exhaustive search in `scripts/phase3b_chain_check.py` shows that this size is minimal for \(n \in \{2,3,4\}\). Those lengths do not beat \(O(\log N)\), and the lower bound was not proved for general \(n\). The formula is not used as a counterexample. Promoting the finite check to an asymptotic separation would be the error this review is here to stop.

de Rezende's automatability theorems, and the Carenini–de Rezende theorem for tree-like \(k\)-DNF resolution, were not transferred onto \(\mathcal{L}_c\). The hypotheses quantify over all unsatisfiable formulas. Her publications page corrects the published ETH wording of the LAGOS paper toward randomized ETH for the \(n^{o(\log n)}\) bound, because the expanders are randomized constructions. The ECCC report states the stronger ETH wording. The notes cite both and do not silently keep the uncorrected published sentence. The Alekhnovich–Razborov paper was not opened; the W[P] consequence is taken from de Rezende's Theorem 1.1(iii), which she presents as a simpler proof of their result.

## Access limit

Gaspers and Szeider, Computer Science Review 60 (2026), article 100868, was not read beyond the abstract and the repository metadata. The body is seven pages according to the TU Wien record. No theorem was inferred from the abstract. If the body contains a polynomial algorithm or a hardness proof for \(\mathcal{L}_c\), the claims ledger is wrong until it is updated, and this review says so in advance. That possibility is a bibliographic gap. It is not, by itself, a research program: the primary bounds that constrain the question were read in Szeider, in Hemaspaandra and Narváez, and in the automatability papers.

## What was not done

No new solver, no Lean development, no campaign, and no package install. The chain check is one process on formulas of at most 9 variables. C020 was not advanced. R001–R005 were not reopened. Phase 4 was not started.

## Novelty

Nothing in the Phase 3B notes is offered as a new theorem. The quasipolynomial bound, the collapse thresholds at constant and polylogarithmic size, the randomized CDCL bound, and the tree-like simulation are published. The promise-class packaging and the explicit \(O(2^k N)\) translation are bookkeeping on those publications. A name for that bookkeeping is not a contribution.
