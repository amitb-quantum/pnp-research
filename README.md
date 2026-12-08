# Knowing When to Stop: An AI-Assisted Research Workflow on SAT, Lean, and P vs NP

**Status: dormant.** The campaign ended with a documented NO-GO decision. P versus NP is not resolved here, and no new mathematical result is claimed.

## In plain language

**The question.** Some problems are easy to check but seem hard to solve. A filled-in Sudoku is easy to check: scan each row, column and box. Filling in a blank one is much harder. P versus NP asks whether that gap is real. NP is the set of problems whose answers can be checked quickly. P is the set of problems that can be solved quickly. If P equals NP, every problem whose answer is quick to check is also quick to solve. If not, some problems are hard to solve no matter how clever the method, even though their answers are easy to verify.

"Quickly" has a precise meaning. The work may grow with the size of the problem n, but only at a manageable rate, like n² or n³, rather than exploding, like 2ⁿ, where adding a single item doubles the work. On large problems that difference separates seconds from longer than the age of the universe.

**Why it matters.** Many practical problems have this check-easy, solve-hard shape: scheduling, delivery routing, chip layout, and many planning and design problems in industry and science. A fast general method for them would change all of those fields. It would also threaten much of modern encryption, which depends on certain problems being hard to undo. Most researchers believe P does not equal NP, but no one has proved it either way.

**Why it is so hard.** The question was posed precisely in 1971 and has resisted more than fifty years of effort. It is one of the seven Millennium Prize Problems, with a US$1 million prize from the Clay Mathematics Institute. Proving that P does not equal NP means showing that no method, including every method nobody has thought of yet, can solve these problems quickly. Researchers have also proved that several of their most powerful proof techniques cannot settle the question on their own. These results are known as barriers.

**What this project did.** It treated the question as a research campaign run with AI assistants (Grok through Cursor, and ChatGPT), under strict rules:

- write down each idea, and how it could be shown wrong, before testing it;
- check every answer with a separate, independent checker;
- prove key facts in Lean, a program in which a computer checks every step of a mathematical proof;
- compare each idea with published research before pursuing it;
- record every decision, including the dead ends.

The work centred on SAT, the problem of deciding whether a logical formula can be made true. SAT was the first problem shown to be as hard as anything in NP: a fast method for SAT would give a fast method for every NP problem. The project explored *backdoors*, small sets of key variables that, once fixed, make the rest of a formula easy.

**What it achieved.** It did not solve P versus NP, and it found no new mathematical result about it. It produced:

- a computer-checked proof that its solution checker is correct and needs at most a quadratic number of steps, in a stated way of counting steps;
- small experiments, kept in the record including the ideas that failed;
- a review of the backdoor research, which showed the promising directions were already covered by published results;
- a documented decision to stop, made when no credible next step remained.

**Why that is worth publishing.** AI tools can produce mathematics that sounds convincing but isn't. A project like this is useful only if it is honest about what it shows. This repository is an example of AI-assisted research with guardrails: every claim is classified, every proof is checked by a computer, failures stay in the record, and the reasons for stopping are written down so anyone can check them. That method is reusable, even though the answer to P versus NP remains unknown.

The sections below give the technical detail.

## What this repository is

This is a case study in running a disciplined, AI-assisted research workflow against a hard problem, and in deciding, on the evidence, to stop. P versus NP was the motivating question. The work narrowed to SAT witness verification and SAT backdoors.

Every part of the workflow is in the tree:

- **Preregistration.** Acceptance criteria were written before each run (`experiments/`) and their hashes are stored in the raw results.
- **Independent checking.** Every solver answer is checked by a separate witness verifier. TIMEOUT and UNKNOWN are never recorded as UNSAT.
- **Machine-checked proofs.** A Lean 4 and Mathlib verifier for CNF witnesses, with no `sorry`, no `admit` and no project axioms.
- **Literature gates.** Each proposed direction was checked against published results before any new experiment.
- **A claims ledger and a decision log.** Every claim is classified, and every decision is dated and justified, including the decision to stop.

## What was found

- **Verifier correctness (Lean).** `verify_iff_satisfies` proves the verifier accepts exactly the total, in-range, satisfying assignments.
- **Step count (Lean).** A step-counted copy of the verifier, `verifyC`, is proved to return exactly what `verify` returns (`verifyC_result`) and to take at most `(inputBits + 2)^2` steps (`verifyC_steps_quadratic`) in a stated sequential bit-cost model. This is not a Turing-machine theorem (claim C020, unresolved). See [section H](#h-machine-checked-mathematical-results).
- **Pipeline sanity checks.** H002, H003 and H005 were recorded as hypotheses and failed on small formulas. In hindsight they were sanity checks rather than research hypotheses: each is refuted by a textbook example or a counting argument. They are kept because they exercise the pipeline end to end. See [section G](#g-computational-experiments).
- **The one candidate research question was closed.** Deciding SAT in polynomial time under the promise of a logarithmic-size strong unit-propagation backdoor is already in quasipolynomial time by Szeider's published bound. No route to a polynomial algorithm or to a matching lower bound was found, so the direction was closed and Phase 4 was not started. See [section J](#j-the-final-unresolved-question).

## Quick start

These commands match the scripts in this repository. They were exercised on Ubuntu 26.04 with Miniforge at `$HOME/miniforge3`. They were not certified on other operating systems.

```bash
bash scripts/bootstrap.sh
source "$HOME/miniforge3/etc/profile.d/conda.sh"
conda activate pnp-research
python -m pytest
bash scripts/verify_proofs.sh
```

A later run of the campaign writes under `results/reproductions/<run-id>/` and does not modify `results/raw/`. The original campaign measurements stay in [results/processed/campaign_summary.json](results/processed/campaign_summary.json): 0.535 seconds and 65.402 MB.

## Contents

- [In plain language](#in-plain-language)
- [What this repository is](#what-this-repository-is)
- [What was found](#what-was-found)
- [Quick start](#quick-start)
- [A. Research motivation](#a-research-motivation)
- [B. Understanding P versus NP](#b-understanding-p-versus-np)
- [C. Research architecture](#c-research-architecture)
- [D. Technology stack](#d-technology-stack)
- [E. Research methodology](#e-research-methodology)
- [F. Completed research milestones](#f-completed-research-milestones)
- [G. Computational experiments](#g-computational-experiments)
- [H. Machine-checked mathematical results](#h-machine-checked-mathematical-results)
- [I. Structural tractability and SAT backdoors](#i-structural-tractability-and-sat-backdoors)
- [J. The final unresolved question](#j-the-final-unresolved-question)
- [K. Negative results and scientific closeout](#k-negative-results-and-scientific-closeout)
- [L. Reproducing the results](#l-reproducing-the-results)
- [M. Repository structure](#m-repository-structure)
- [N. Human and AI contributions](#n-human-and-ai-contributions)
- [O. Limitations](#o-limitations)
- [P. References](#p-references)
- [Q. Author, citation, and contribution policy](#q-author-citation-and-contribution-policy)

## A. Research motivation

The campaign began as a question about what extra computing power can and cannot change. A faster machine shortens the time taken by a fixed procedure. It does not, by itself, change the number of steps that procedure needs as the input grows. That growth rate is the complexity of the procedure. Replacing an exponential search by a polynomial one is a different kind of change from buying a faster processor. The laboratory was built to keep those two ideas apart.

The second distinction is between checking an answer and finding one. Many useful problems have a short certificate. Once someone supplies a proposed solution, a simple program can accept or reject it. The open question is whether a comparably simple program can find that certificate whenever one exists. Efficient verification does not, on present knowledge, imply efficient discovery.

Cryptographic hashing is an illustration of the same asymmetry, not a theorem about P versus NP. Given a message, computing SHA-256 is easy. Given only the digest, finding a message that produces it is believed to be hard, and that belief is part of why hash functions are used. This repository does not claim that SHA-256 has been proved irreversible in the sense of computational complexity, and it does not treat a hash function as a separation of P from NP.

The observation that organized the later phases is narrower. A formula can possess a small piece of structure that would make the remaining problem easy, and that structure can still be costly to find. Existence of a useful decomposition is not an algorithm that discovers the decomposition.

The broader setting for doing this work with AI assistance is the essay [The Neutron and the Transformer: From Harnessing Atomic Energy to Unlocking Human Intellectual Potential](https://amitbrahmbhatt.substack.com/p/the-neutron-and-the-transformer). The essay is intellectual context. It is not peer-reviewed evidence for any mathematical claim in this repository.

## B. Understanding P versus NP

P is the class of decision problems solvable by a deterministic algorithm whose running time is bounded by a polynomial in the length of the input. NP is the class of decision problems whose certificates have length bounded by a polynomial in the input length and whose certificates a deterministic algorithm verifies in polynomial time. Verification is sound for no-instances: the verifier accepts no certificate for a no-instance. Verification is complete for yes-instances: every yes-instance has at least one certificate that the verifier accepts. Polynomial time means the number of steps is at most some fixed power of the input length, such as \(n^2\) or \(n^5\), once the machine model is fixed. Exponential time grows like \(c^n\) for a constant \(c > 1\). Superpolynomial time is anything that eventually outgrows every polynomial. Quasipolynomial time, which appears in the later notes, sits between them: for example, \(n^{O(\log n)}\).

A decision problem asks for a yes or no answer. A search problem asks for an object, such as a satisfying assignment. For Boolean satisfiability, a yes answer to the decision problem can be turned into a search by fixing one variable at a time and asking the decision procedure which branch remains satisfiable. That reduction is standard. It does not decide whether either problem is in P.

NP-complete problems are the hardest problems in NP under polynomial-time reductions. If any one of them is in P, then P = NP. Boolean satisfiability (SAT) was the first problem shown NP-complete, in Cook's 1971 paper. 3-SAT is the restriction in which every clause has three literals. It remains NP-complete. Restricted families such as 2-SAT and Horn-SAT are in P, which is why a structural hypothesis has to say exactly which family it is talking about.

The official problem statement is the Clay Mathematics Institute's Millennium Prize description, [P vs NP](https://www.claymath.org/millennium/p-vs-np/). The prize is for a proof. This repository is not a submission, and the Institute does not accept direct submissions of attempted proofs.

A small example shows the gap between checking and searching. Consider the formula

\[
(x \lor y) \land (\lnot x \lor y) \land (\lnot y).
\]

If someone proposes \(x = \mathrm{false}\) and \(y = \mathrm{false}\), the first clause is false, so the proposal is rejected after reading the clauses. If someone proposes \(x = \mathrm{false}\) and \(y = \mathrm{true}\), the third clause is false. Both checks are short. Discovering that no assignment works requires examining the possibilities, or applying a decision procedure that has already been proved correct for this shape of formula. For two variables the examination is trivial. The complexity question is what happens when the number of variables grows and no special structure is promised.

## C. Research architecture

The diagram below names components that exist in this repository. Placeholder directories that contain only a `PENDING.md` note are not shown as research subsystems.

```mermaid
flowchart TD
  hypotheses[Hypotheses and preregistrations]
  literature[Literature surveys and source register]
  generators[CNF generators]
  solvers[Exhaustive search, DPLL, PySAT, Z3]
  verifier[Independent witness verifier]
  results[Raw results and manifests]
  lean[Lean verifier and operation count]
  ledger[Claims ledger]
  review[Adversarial reviews]
  decisions[Decision log]
  closeout[Project closeout]

  hypotheses --> literature
  literature --> decisions
  generators --> solvers
  solvers --> verifier
  verifier --> results
  results --> ledger
  lean --> ledger
  ledger --> review
  review --> decisions
  decisions --> closeout
```

Hypotheses live in `hypotheses/`. Literature notes and the bibliography live in `literature/`. Generators, solvers, and the Python verifier live in `src/pnp_research/`. The campaign runner is `src/pnp_research/analysis/campaign.py`. Machine-checked statements live in `formal/PNPFormal/`. The claims ledger is `CLAIMS_LEDGER.md`. Adversarial notes are under `verification/red_team/`. Decisions are in `DECISION_LOG.md`. The closeout is `PROJECT_CLOSEOUT.md`.

## D. Technology stack

The original campaign ran on Ubuntu 26.04 under WSL, with Python 3.12 in a Conda environment named `pnp-research`, created from conda-forge. The environment file is `environment.yml`. Git is the version-control system. Pytest runs the regression suite. Ruff and mypy are configured in `pyproject.toml` and are development checks, not part of the mathematical argument.

Lean 4.30.0 is pinned by `formal/PNPFormal/lean-toolchain`. Mathlib is pinned at revision `c5ea00351c28e24afc9f0f84379aa41082b1188f`, the commit Lake resolved for the `v4.30.0` tag. A second toolchain, Lean 4.34.0-rc2, was present on the machine and was not selected. The global elan default was not changed.

PySAT (`python-sat`) supplies SAT solver backends. Z3 is used as an SMT solver through `z3-solver`. The E002 comparison actually called exhaustive search, the project DPLL implementation, MiniSat 2.2 (`minisat22`), Glucose 3 (`glucose3`), and Z3. PySAT also reported Glucose 4, several CaDiCaL builds, MapleSAT variants, MergeSat 3, Lingeling, and `minisat-gh` as installed. Those backends were not part of the recorded comparison. `pycryptosat` and OR-Tools are listed in `environment.yml` and were not called by the campaign code. Kissat was not probed.

PyEDA 0.29.0 failed to compile. GCC 15 rejected a `qsort` callback type in its bundled Espresso sources. It is recorded in `optional-pip.txt` and is not required.

No GPU was used. NumPy, SciPy, SymPy, NetworkX, and the other scientific packages in `environment.yml` support the Python environment. The SAT results do not depend on a numerical model.

## E. Research methodology

The intended sequence was: hypothesis, literature review, preregistration, experiment, independent verification, formal analysis, adversarial review, and an explicit decision. Phase 1 followed that sequence for a bounded baseline. Phase 2 machine-checked a verifier. Phase 3 and Phase 3B were literature gates with small structural controls, not new solver campaigns.

Acceptance criteria were written before the corresponding run, in the YAML files under `experiments/`. Generators take integer seeds. Each raw result file records a preregistration hash. An independent `verify_assignment` function checks a proposed assignment against the clauses. Solver outcomes are SAT, UNSAT, UNKNOWN, TIMEOUT, or ERROR. TIMEOUT and UNKNOWN are never recorded as UNSAT.

Negative results stay in the tree. Resource limits are in `config/resource_limits.yaml`. The campaign used one worker and a 10-second solver timeout, under a charter cap of 60 seconds. Claims are classified in `CLAIMS_LEDGER.md` as established, restricted, unresolved, or non-claims. A machine-checked statement is only as wide as its Lean type. Independent scrutiny, in this repository, means a second implementation or a written adversarial note. It does not mean external peer review.

A measured runtime cannot establish a universal asymptotic bound. The campaign examined formulas with a handful of variables. A procedure can be fast on that sample and exponential in general, or slow on that sample because of implementation overhead and still polynomial. Asymptotic statements in this repository are either proved for a stated model, quoted from a paper that was read, or marked unresolved.

## F. Completed research milestones

| Phase | Outcome |
|---|---|
| Phase 1 — Research infrastructure | PASS |
| Phase 2 — Formal verification | PASS within defined scope |
| Phase 3 — Structural tractability | NO-GO for R001–R005 |
| Phase 3B — Final feasibility | NO-GO |
| Phase 4 — Original investigation | NOT STARTED |
| Closeout | COMPLETE |

Campaign completion is not the same thing as success of a mathematical hypothesis. The infrastructure and the scoped formalization passed. The structural proposals did not justify a further campaign. Phase 4 was not started.

| Record | Path |
|---|---|
| Phase 1 report | [reports/milestone_reports/INITIAL_RESEARCH_REPORT.md](reports/milestone_reports/INITIAL_RESEARCH_REPORT.md) |
| Phase 2 report | [reports/milestone_reports/PHASE_2_FORMAL_VERIFICATION_REPORT.md](reports/milestone_reports/PHASE_2_FORMAL_VERIFICATION_REPORT.md) |
| Phase 3 report | [reports/milestone_reports/PHASE_3_STRUCTURAL_RESEARCH_REPORT.md](reports/milestone_reports/PHASE_3_STRUCTURAL_RESEARCH_REPORT.md) |
| Phase 3B report | [reports/milestone_reports/PHASE_3B_FINAL_FEASIBILITY_REPORT.md](reports/milestone_reports/PHASE_3B_FINAL_FEASIBILITY_REPORT.md) |
| Closeout | [PROJECT_CLOSEOUT.md](PROJECT_CLOSEOUT.md) |

The public commits, oldest first. These hashes are not the private research hashes:

| Commit | Role |
|---|---|
| `ac44d6b9e3cee36348ace8cf3ac4969552b6c01e` | Workspace and campaign code |
| `82563db422c5c25dad718c379c38811961608114` | Campaign results |
| `36a69961d2673fe954a137375fc9381147b2793c` | Phase 2 Lean verifier |
| `75640a5395f68a48b39575c96d2dc0993cfabe40` | Phase 3 structural review |
| `b0d7e853ad0219a7cc5d5365c13481d9bdf21b16` | Phase 3B feasibility |
| `50f1e03004c99a1abf96cb79f22201e76c615274` | Closeout |
| `7422a68f6ae96e7068166ac473c0cdef9094576b` | Restore the claims-ledger heading |
| `d9a1ea36894612dff0f6dcb2c398767bd4bf707c` | Publication preparation, after identifier sanitization |
| `bf395de4b9bf9a8e20a67561c5aea306ae87bbd0` | Licenses, provenance, and non-destructive reproduction |

These are the commit identifiers in this public history. They are not the identifiers of the private research repository. Sanitization changed the hashes. The private-to-public map is in [docs/release/PUBLIC_RELEASE_PROVENANCE.md](docs/release/PUBLIC_RELEASE_PROVENANCE.md). Raw JSON files under `results/raw/` still store the private `git_commit` value that was written when the campaign ran. That string is evidence, not a public commit.

## G. Computational experiments

The Phase 1 baseline compared exhaustive search, a DPLL implementation with unit propagation and pure-literal elimination, and the solvers named in section D. Restricted solvers cover 2-SAT, by an implication graph and strongly connected components, and Horn-SAT, by forward chaining. Structural helpers compute a primal graph, connected components, and exact treewidth on the small instances used here. Generators produce random k-SAT, planted k-SAT, pigeonhole formulas, implication chains, random Horn formulas, and the hand-specified counterexamples. Each experiment has a preregistration under `experiments/` and a raw JSON file under `results/raw/`, with a matching manifest under `results/manifests/`.

The original campaign suite was 25 tests. Three later tests check that a reproduction does not overwrite `results/raw/`. During the clearance run, on the original Conda environment, `python -m pytest` reported `28 passed in 0.26s`. That timing is the test run, not the research campaign.

The original campaign recorded `campaign_seconds` 0.535 and `peak_rss_mb` 65.402 in [results/processed/campaign_summary.json](results/processed/campaign_summary.json). Those two numbers are the wall time and the peak resident set of that one-worker process while it executed the preregistered E001–E006 instances and the H002 check. They are not the duration of the literature review, the Lean development, or the project as a whole. Individual result files record a lower peak at the moment each file was written. The campaign summary is the figure to cite for the whole baseline process.

### Pipeline sanity checks: H002, H003, H005

Three statements were preregistered as hypotheses and failed on finite formulas. They should be read as sanity checks of the pipeline, not as research hypotheses. Each is refuted by an example from an introductory SAT course or by a counting argument, and none was a plausible open claim. Their value is that each one ran the full path once: preregistration, generator, solver, independent verifier, raw JSON, counterexample note, and claims-ledger entry. The records below are unchanged from the campaign.

H002, preregistered in [hypotheses/under_review/H002.yaml](hypotheses/under_review/H002.yaml), states: "Unit propagation together with pure-literal elimination decides every CNF formula, returning SAT or UNSAT without branching." Its falsification criterion is: "The statement is falsified by any preregistered formula on which the propagation-only procedure returns UNKNOWN while exhaustive search returns SAT or UNSAT." The same preregistration says that falsifying the statement does not separate P from NP, and that the failure shows only that this restricted procedure is not a decision procedure for every CNF.

The falsifying formula is the four clauses \((x \lor y)\), \((\lnot x \lor y)\), \((x \lor \lnot y)\), \((\lnot x \lor \lnot y)\). Exhaustive search returns UNSAT. The formula is a 2-CNF, and the 2-SAT procedure also returns UNSAT. Unit propagation returns UNKNOWN because there is no unit clause. That outcome is incompleteness of the propagation procedure: it fails to decide a formula that 2-SAT decides in polynomial time. It is not evidence that the formula is computationally hard, and it does not separate P from NP. Notes: [proofs/counterexamples/H002_propagation.md](proofs/counterexamples/H002_propagation.md).

H003 claimed that eight random 3-CNFs with 8 variables and 34 clauses have primal-graph treewidth at most 2. Each 3-clause adds a triangle to the primal graph, and 34 triangles on 8 vertices give a graph close to complete, whose treewidth is close to 7. The recorded widths were 7, 6, 7, 7, 6, 7, 7, and 7, as that count predicts. It is not a treewidth lower bound for SAT. Notes: [proofs/counterexamples/H003_treewidth.md](proofs/counterexamples/H003_treewidth.md).

H005 concerned unguarded Horn chaining. On \((x \lor y) \land (\lnot x)\), the unguarded procedure returned UNSAT while exhaustive search returned SAT. The bug is in that procedure, which may treat a non-Horn clause as if the Horn rule still applied. It is not a hardness result. Notes: [proofs/counterexamples/H005_horn_guard.md](proofs/counterexamples/H005_horn_guard.md).

## H. Machine-checked mathematical results

The Lean development is a witness checker and a cost accounting for that checker. Boolean formulas in the cost model are a declared variable count plus a list of clauses. A literal is a zero-based index and a polarity. Lookup walks the assignment from the front:

```lean
-- formal/PNPFormal/PNPFormal/Verifier.lean
def lookup : List Bool → Nat → Option Bool
  | [], _ => none
  | bit :: _, 0 => some bit
  | _ :: rest, n + 1 => lookup rest n
```

The verifier accepts only a total, in-range, satisfying assignment:

```lean
-- formal/PNPFormal/PNPFormal/Verifier.lean
theorem verify_iff_satisfies (formula : CNF) (assign : List Bool) :
    verify formula assign = true ↔
      assign.length = formula.numVars ∧
        (∀ clause ∈ formula.clauses, ∀ lit ∈ clause, lit.index < formula.numVars) ∧
        (∀ clause ∈ formula.clauses, ∃ lit ∈ clause,
          lookup assign lit.index = some (!lit.negated)) := by
```

The Python DIMACS convention is 1-based. The Lean indices are 0-based. A DIMACS variable \(k\) corresponds to Lean index \(k - 1\).

Work is counted in an explicit source-level model. `binDigits n` is `n.log2 + 1`, so zero costs one bit. `encLits` charges `binDigits` of each literal index, plus one sign bit. `inputBits` counts one bit per assignment cell, one end marker, the binary length of the variable count, and `encClauses`, which is `encLits` plus one separator per clause. The index contribution is the binary length of the index, not one bit per index. `verifyWork` charges a full scan of the assignment at every literal, plus the index comparison and the polarity test. Early exit would only reduce the count. There is no unit-cost RAM assumption and no free preprocessing.

The proved inequality is:

```lean
-- formal/PNPFormal/PNPFormal/Cost.lean
theorem verifyWork_quadratic (formula : CNF) (assign : List Bool) :
    verifyWork formula assign ≤ (inputBits formula assign + 1) ^ 2 := by
```

`verifyWork` is a hand-written count, defined separately from `verify`, so this inequality alone does not bound the work `verify` does. `Steps.lean` closes that gap.

Each function in `Steps.lean` with a `C` suffix copies one function of `Verifier.lean` with the same recursion, the same short-circuiting `&&` and `any`, and the same early exit, and returns the original result together with a step count. The charges are: one step per `lookup` call; one step per assignment cell to obtain its length; the binary lengths of both numbers for each comparison with `numVars`; one step per polarity test; and one step per clause visited in each pass. Three theorems connect this to the rest of the development:

```lean
-- formal/PNPFormal/PNPFormal/Steps.lean
theorem verifyC_result (formula : CNF) (assign : List Bool) :
    (verifyC formula assign).1 = verify formula assign

theorem verifyC_steps_le_verifyWork (formula : CNF) (assign : List Bool) :
    (verifyC formula assign).2 ≤ verifyWork formula assign + formula.clauses.length

theorem verifyC_steps_quadratic (formula : CNF) (assign : List Bool) :
    (verifyC formula assign).2 ≤ (inputBits formula assign + 2) ^ 2
```

The first says the counted program computes exactly `verify`. The second says the old hand-written `verifyWork` was a faithful upper bound, apart from one step per clause: the range pass and the satisfaction pass each visit every clause, while `verifyWork` charged one separator per clause. The third is the resulting quadratic bound on the verifier's own steps.

What remains a matter of inspection is that each `C` function charges for the operations its original performs. That is the usual limit of step counting by instrumentation: Lean has no built-in cost semantics, so a step count is always a definition. The correspondence is now local and checkable line by line, function against function, rather than a separate model of the whole verifier.

**None of this is a Turing-machine theorem.**

Claim C020, a `TM2ComputableInPolyTime` theorem for this verifier, remains unresolved. Mathlib's predicate needs a Turing-machine program, a tape encoding, and a step-count proof. The documented Mathlib example of that predicate is the identity. This project did not build that program. Decision D016 records the distinction.

The axiom audit is [verification/axiom_audits/print_axioms.txt](verification/axiom_audits/print_axioms.txt). The Phase 1 Boolean lemmas depend on `propext`. The quantified verifier theorems, `verifyWork_quadratic`, and the two step bounds depend on `propext` and `Quot.sound`; `verifyC_result` depends on `propext` only. `Steps.lean` was developed with Lean 4.32.2 and then built on the pinned Lean 4.30.0 with `scripts/verify_proofs.sh`; the printed axiom audit was identical under both (D026). Both are kernel axioms. A search of the Lean sources found no project axiom, no `sorry`, and no `admit`. The audit did not find `sorryAx` or `Classical.choice` in the printed dependency lists.

## I. Structural tractability and SAT backdoors

A strong backdoor into a tractable class, in the sense of Williams, Gomes, and Selman (IJCAI 2003), is a set of variables such that every assignment to that set leaves a residual formula the chosen subsolver can decide. A weak backdoor asks only that some assignment make the subsolver return a model. Nishimura, Ragde, and Szeider (SAT 2004) allow the empty set and prove, among other things, that detecting a weak Horn or weak 2-CNF backdoor is W[2]-hard, while strong Horn detection is fixed-parameter tractable in \(O(2^k N)\) and strong 2-CNF detection in \(O(3^k N)\). For those two classes, strong backdoors coincide with deletion backdoors. Horn-SAT is linear-time by Dowling and Gallier. 2-SAT is linear-time by Aspvall, Plass, and Tarjan. This project cites those algorithms; it did not re-open the original papers.

If a backdoor of size \(k\) is supplied, evaluating it costs one subsolver call per assignment to the set:

\[
T_{\mathrm{eval}} \le 2^k \, p(N)
\]

when each residual call costs at most a polynomial \(p(N)\). If \(k \le c \log_2 N\), then \(2^k \le N^c\), so evaluation is polynomial. Supplying the set is essential. Detecting a strong unit-propagation backdoor of unbounded size is W[P]-complete for the subsolvers Szeider studied (unit propagation, pure literals, and their combination). W[P]-completeness does not settle the slice \(k = O(\log N)\). On that slice the same brute-force search is quasipolynomial, \(2^{O((\log N)^2)}\), which is not polynomial.

Fixed-parameter tractability means time \(f(k) \cdot N^c\) with \(c\) independent of \(k\). An arbitrary FPT algorithm need not put the logarithmic slice in P, because \(f(k)\) can be a tower. Depth is a different parameter. Dreier, Ordyniak, and Szeider (JCSS 2024) give a linear-time algorithm for constant backdoor depth into Horn, dual-Horn, or 2-CNF, by a tower \(2^{2^{2^{O(d)}}}\) in the depth. Logarithmic depth is not polynomial under that bound.

Heterogeneous backdoors, in Gaspers, Misra, Ordyniak, Szeider, and Živný (AAAI 2014), allow each branch to land in a different tractable class. Detection into Horn united with 2-CNF is FPT. Some other unions are W[2]-hard unless clause length is bounded. Backdoor DNFs, in Ordyniak, Schidler, and Szeider, are another published representation: once the DNF is given, satisfiability is polynomial in the size of that representation times the formula. The survey of these results is [literature/STRUCTURAL_TRACTABILITY_SURVEY.md](literature/STRUCTURAL_TRACTABILITY_SURVEY.md). The matrix of what was read is [literature/PRIOR_ART_MATRIX.md](literature/PRIOR_ART_MATRIX.md).

## J. The final unresolved question

Phase 3B considered one promise problem, and did not adopt it as a hypothesis. The question was whether satisfiability can be decided in deterministic polynomial time for formulas that are promised to possess a strong unit-propagation backdoor of size at most \(c \log_2 N\), when the algorithm is not given the backdoor.

Four tasks stay distinct. Verifying a supplied set \(B\) is deterministic and polynomial on this size bound, because it is the evaluation above. Finding such a set, even under the promise, is what the published brute-force bound places in quasipolynomial time. Deciding satisfiability under the promise can reuse that enumeration: accept if any unit-propagation call returns a model, and reject if every call fails. On the promise, a satisfying branch is decided by unit propagation, and unit propagation is sound, so an unsatisfiable formula never yields a model. The same procedure does not recognize the class. Outside the promise it is not guaranteed to decide satisfiability correctly. Absence of a small strong unit-propagation backdoor does not by itself make the enumeration reject a satisfiable formula: a weak backdoor, or one assignment on which unit propagation returns a model, can still produce an accepting branch. Dilkina, Gomes, and Sabharwal give satisfiable Horn formulas with no small strong unit-propagation backdoor. Those examples show that the promise can fail on satisfiable formulas. They do not show that the enumeration rejects every such formula. Recognizing the promise class has a short certificate, the set together with the traces, and is therefore in NP, and the same enumeration puts it in quasipolynomial time. It was not shown to be coNP-complete or NP-complete.

Polynomial certificates are not a polynomial-time decision procedure. A yes-certificate is a satisfying assignment. A no-certificate, on the promise, is the backdoor plus one unit-propagation trace per assignment. For logarithmic \(k\) the traces are polynomial to check. Soundness of a failed trace does not need the promise. Completeness does. That observation puts the promise problem in a promise analogue of NP ∩ coNP as defined in [theory/complexity/BACKDOOR_CERTIFICATE_COMPLEXITY.md](theory/complexity/BACKDOOR_CERTIFICATE_COMPLEXITY.md). It does not put unrestricted SAT in NP ∩ coNP, and it does not put the decision problem in P. A polynomial-time many-one reduction from unrestricted SAT that sends satisfiable formulas to satisfiable members of the promise class and unsatisfiable formulas to unsatisfiable members would, composed with the quasipolynomial enumeration, put NP in quasipolynomial time. The same reduction would also put SAT in coNP, because each unsatisfiable input would map to a formula that has a polynomial no-certificate, and that certificate is rejected for every satisfiable formula. An NP-complete language in coNP yields NP = coNP. Both consequences are elementary counting from the definitions already in that note. Neither is a new theorem, and no such reduction is claimed.

Hemaspaandra and Narváez study related promise sets with an easy finder. Their polynomial-root size bound is not a logarithmic bound. If an NP-hard family of CNF formulas admitted logarithmic-size strong unit-propagation backdoors that could be found in deterministic polynomial time, satisfiability for that family would become polynomial-time decidable, implying P = NP. The existence of such an algorithm for a restricted promise class alone would not establish this conclusion. The promise problem in this repository has no polynomial-time finder, and its promise set was not shown to be recognizable in polynomial time. Li, Fleming, Vinyals, Pitassi, and Ganesh give a randomized restart bound for a different backdoor notion, on unsatisfiable formulas, which is not a deterministic polynomial algorithm for the promise class. Tree-like resolution automatability lower bounds were read and do not transfer onto this class. The details are in [literature/LOGARITHMIC_UP_BACKDOOR_REVIEW.md](literature/LOGARITHMIC_UP_BACKDOOR_REVIEW.md) and [theory/complexity/LOGARITHMIC_UP_PROMISE_PROBLEM.md](theory/complexity/LOGARITHMIC_UP_PROMISE_PROBLEM.md).

The literature review did not produce a polynomial-time decision algorithm for this promise class, and it did not produce a hardness theorem that applies to this class rather than to unbounded-size detection or to all of tree-like resolution. That is a statement about the papers that were obtained. It is not a proof that the question is open, and it is not a claim that the question is new. Szeider's quasipolynomial bound already decides the slice. The missing piece was a polynomial bound or a matching conditional lower bound.

One limitation is concrete. The 2026 survey by Gaspers and Szeider, Computer Science Review 60, article 100868, was available only as bibliographic data and an abstract. No theorem was inferred from that abstract.

The investigation stopped because the next step was not credible. The natural algorithm was already published and is not polynomial. A hardness proof of the usual many-one kind would put NP in quasipolynomial time. No alternative proof strategy was in hand. Continuing would have repeated the literature under a new name.

## K. Negative results and scientific closeout

**A useful scientific investigation does not require a positive result. It requires an honest conclusion supported by the available evidence.**

The campaign stopped for several independent reasons. The proposed structural directions R001–R005 are covered by published theorems on Horn and 2-CNF backdoors, heterogeneous unions, depth, and backdoor DNFs. The restricted hypotheses H002, H003, and H005 failed on finite examples and were not repaired into a broader claim. The remaining logarithmic unit-propagation question did not separate itself from Szeider's bound far enough to justify a new program. There was no concrete proof strategy that would avoid either a published algorithm or a collapse consequence. Access to the 2026 survey was incomplete. The Turing-machine formalization C020 was still open and would not have resolved P versus NP even if completed. The experiments were finite. None of these facts is a proof that P differs from NP, and none is a proof that P equals NP.

The closeout record is [PROJECT_CLOSEOUT.md](PROJECT_CLOSEOUT.md). Decisions D018, D019, and D020 are in [DECISION_LOG.md](DECISION_LOG.md). D018 is the NO-GO for R001–R005. D019 closes the logarithmic unit-propagation direction. D020 marks the laboratory dormant.

Reopening requires a new decision-log entry and one of the conditions in the closeout: the full text of the 2026 survey contains a theorem that places this promise class in P or a conditional lower bound that applies to that class; a precise question that is not R001–R005 and not the closed promise problem; a separately authorized attempt at C020; or a separately authorized pigeonhole-certificate formalization. Another SAT solver, or a rerun of E001–E006, does not reopen the campaign. A completed C020 proof would still not resolve P versus NP.

## L. Reproducing the results

The commands below were checked on the original Ubuntu 26.04 WSL machine, in the existing `pnp-research` environment, during publication preparation. They were not re-tested from a freshly created environment or on another operating system. Nothing here asserts that macOS, native Windows, or a different Linux distribution will behave the same way.

Prerequisites on a machine of the same kind: Conda or Miniforge, Git, a C toolchain if a dependency must be built from source, and elan if the Lean proofs are to be rebuilt. The original Miniforge installation lived at `$HOME/miniforge3`. The Makefile assumes that path.

Create the environment only if it does not already exist. `scripts/bootstrap.sh` refuses to overwrite an existing `pnp-research` environment.

```bash
bash scripts/bootstrap.sh
```

Run the tests:

```bash
source "$HOME/miniforge3/etc/profile.d/conda.sh"
conda activate pnp-research
python -m pytest
```

The expected result is 28 passed tests. Elapsed time depends on the machine. The clearance run on the original environment reported 0.26 seconds.

`make test` is the same pytest invocation through `conda run`, provided Miniforge is at `$HOME/miniforge3`. `make lint` runs Ruff and mypy. Those linters were not re-run as part of the publication gate.

`make baseline` runs `python -m pnp_research.analysis.campaign`. That command now writes a new directory `results/reproductions/<run-id>/`. It does not modify `results/raw/`, `results/manifests/`, `results/processed/campaign_summary.json`, or `reproducibility/checksums.sha256`. Set `PNP_REPRODUCTION_ID` to choose the directory name. A reproduction is a validation run. It is not a replacement for the original campaign, whose recorded time is 0.535 seconds and about 65 MB.

`make verify-env` refreshes `reproducibility/system_info.txt` and imports the Python packages. The current script records the distribution name, processor count, compiler, Git, elan toolchains, and GPU model name. It does not record a username, hostname, or GPU UUID. Running it replaces the file.

Lean, from a checkout that can reach the Mathlib cache or can download the pinned revision:

```bash
bash scripts/verify_proofs.sh
```

The script prepends `$HOME/.elan/bin` to `PATH`, runs `lake build` in `formal/PNPFormal`, and writes `verification/axiom_audits/print_axioms.txt`. It does not run `elan default`. The publication rebuild completed successfully and left the axiom file unchanged. A clean machine must download Mathlib at the pinned revision. That download is larger than the repository and was already cached on the original machine, so this check did not measure a cold build.

Expected axiom lines include `propext` for `empty_clause_unsat` and `propext, Quot.sound` for `verify_iff_satisfies` and `verifyWork_quadratic`.

Manifests for the recorded experiments are the JSON files in `results/manifests/`. Comparing them with `results/raw/` checks that the stored campaign still matches its checksums. No separate manifest command is provided.

## M. Repository structure

```text
.
├── CLAIMS_LEDGER.md
├── DECISION_LOG.md
├── LICENSE
├── LICENSING.md
├── PROJECT_CLOSEOUT.md
├── RESEARCH_CHARTER.md
├── RESEARCH_STATUS.md
├── config/
├── docs/release/         # publication provenance and release audits
├── experiments/          # preregistrations E001–E006
├── formal/PNPFormal/     # Lean 4 project
├── hypotheses/
├── literature/           # surveys, source register, bibliography
├── proofs/counterexamples/
├── reports/milestone_reports/
├── reproducibility/      # environment exports and system notes
├── results/raw/          # campaign JSON
├── results/manifests/
├── scripts/
├── src/pnp_research/     # generators, solvers, verifier, campaign
├── tests/
├── theory/
└── verification/
```

Generated Lean build output under `.lake/` is gitignored. Python caches are gitignored.

| Looking for | Where |
|---|---|
| Implementations | [src/pnp_research](src/pnp_research) |
| Formal mathematics | [formal/PNPFormal](formal/PNPFormal) |
| Literature reviews | [literature](literature) |
| Hypotheses | [hypotheses](hypotheses) |
| Experiments | [experiments](experiments) |
| Raw evidence | [results/raw](results/raw) |
| Claims ledger | [CLAIMS_LEDGER.md](CLAIMS_LEDGER.md) |
| Decision log | [DECISION_LOG.md](DECISION_LOG.md) |
| Milestone reports | [reports/milestone_reports](reports/milestone_reports) |
| Closeout | [PROJECT_CLOSEOUT.md](PROJECT_CLOSEOUT.md) |

## N. Human and AI contributions

Amit Brahmbhatt, the principal investigator, set the original motivation, the research questions, and the research decisions, including the NO-GO and the closeout.

Grok, operating through Cursor, implemented the research environment, wrote and ran the reported computational checks, developed the Lean formalization, and drafted the research documents.

ChatGPT contributed research strategy, methodological guidance, mathematical discussion, prompt design, literature assessment, and interpretation of results that the principal investigator then accepted or rejected.

In December 2026, Claude (Anthropic) reviewed the public tree at the principal investigator's request and revised its presentation: this README's framing, the explicit statement of the `verifyWork` gap, the sanity-check labels, and the location of the release records (decision D024). No research conclusion, experiment, result file or proof changed. Claude then wrote `Steps.lean`, the step-counted verifier and its three theorems (decision D025). That review is one more AI reading, not an independent mathematical review. Agreement between AI systems is not mathematical correctness. A Lean proof is a check of the statement that was typed. A pytest run is a check of the tests that were written. Neither one is a peer review.

This research has not been independently peer reviewed.

## O. Limitations

P versus NP is unresolved here. No novel mathematical contribution is claimed. The experiments cover small, synthetic formulas. Some papers, including the 2026 Gaspers–Szeider survey, were not obtained in full. The verifier's step count is proved in an explicit instrumented cost model, not for a Turing machine; there is no Turing-machine complexity theorem for the verifier (C020). There is no external mathematical peer review. The falsified hypotheses H002, H003 and H005 are pipeline sanity checks, not research findings and not lower bounds. The measured runtimes are not asymptotic evidence.

## P. References

The working bibliography is [literature/bibliography.bib](literature/bibliography.bib). The inspection log is [literature/SOURCE_REGISTER.md](literature/SOURCE_REGISTER.md). Entries below are the ones a reader of this README is most likely to need. "Read" means the project notes record an inspection of a retrieved text, with the limits stated in the source register. "Abstract only" means the body was not obtained.

Read, with the limits in the source register:

- Stephen A. Cook, "The Complexity of Theorem-Proving Procedures," STOC 1971. DOI [10.1145/800157.805047](https://doi.org/10.1145/800157.805047). Author scan; OCR limits are noted in the register.
- Richard M. Karp, "Reducibility Among Combinatorial Problems," 1972. The CMU course PDF was the text used; OCR limits apply.
- Stephen A. Cook and Robert A. Reckhow, "The Relative Efficiency of Propositional Proof Systems," Journal of Symbolic Logic 44 (1979). DOI [10.2307/2273702](https://doi.org/10.2307/2273702).
- Ryan Williams, Carla P. Gomes, and Bart Selman, "Backdoors To Typical Case Complexity," IJCAI 2003. [PDF](https://ijcai.org/proceedings/2003/0167.pdf).
- Naomi Nishimura, Prabhakar Ragde, and Stefan Szeider, "Detecting Backdoor Sets with Respect to Horn and Binary Clauses," SAT 2004. [PDF](http://www.satisfiability.org/SAT04/programme/51.pdf).
- Stefan Szeider, "Backdoor Sets for DLL Subsolvers," Journal of Automated Reasoning. DOI [10.1007/s10817-005-9007-9](https://doi.org/10.1007/s10817-005-9007-9).
- Bistra Dilkina, Carla Gomes, and Ashish Sabharwal, "Tradeoffs in the Complexity of Backdoor Detection," CP 2007. Cornell PDF `backdoorsCP07.pdf`.
- Bistra Dilkina, Carla P. Gomes, and Ashish Sabharwal, "Tradeoffs in the complexity of backdoors to satisfiability: dynamic sub-solvers and learning during search," Annals of Mathematics and Artificial Intelligence 70 (2014). DOI [10.1007/s10472-014-9407-9](https://doi.org/10.1007/s10472-014-9407-9).
- Serge Gaspers, Neeldhara Misra, Sebastian Ordyniak, Stefan Szeider, and Stanislav Živný, "Backdoors into Heterogeneous Classes of SAT and CSP," AAAI 2014. DOI [10.1609/aaai.v28i1.9111](https://doi.org/10.1609/aaai.v28i1.9111).
- Jan Dreier, Sebastian Ordyniak, and Stefan Szeider, "SAT backdoors: Depth beats size," Journal of Computer and System Sciences 142 (2024). DOI [10.1016/j.jcss.2024.103520](https://doi.org/10.1016/j.jcss.2024.103520).
- Sebastian Ordyniak, André Schidler, and Stefan Szeider, "Backdoor DNFs," Journal of Computer and System Sciences. DOI [10.1016/j.jcss.2024.103547](https://doi.org/10.1016/j.jcss.2024.103547).
- Thomas J. Schaefer, "The Complexity of Satisfiability Problems," STOC 1978. DOI [10.1145/800133.804350](https://doi.org/10.1145/800133.804350). Theorem 2.1 was read; the proof was not rechecked.
- Lane A. Hemaspaandra and David E. Narváez, "Existence versus Exploitation: The Opacity of Backdoors and Backbones Under a Weak Assumption," arXiv:1706.04582. Theorems cited as numbered in the HTML version of 1 November 2018.
- Chunxiao Li, Noah Fleming, Marc Vinyals, Toniann Pitassi, and Vijay Ganesh, "Towards a Complexity-Theoretic Understanding of Restarts in SAT Solvers," SAT 2020. arXiv:2003.02323.
- Paul Beame and Toniann Pitassi, "Simplified and Improved Resolution Lower Bounds," FOCS 1996. Author PDF.
- Susanna F. de Rezende, "Automating Tree-Like Resolution in Time \(n^{o(\log n)}\) Is ETH-Hard," ECCC TR21-033, with the author's later correction from tree-like ETH to randomized ETH for the stated items.
- Gaia Carenini and Susanna F. de Rezende, "On the Automatability of Tree-Like k-DNF Resolution," 40th Computational Complexity Conference, LIPIcs 339. DOI [10.4230/LIPIcs.CCC.2025.14](https://doi.org/10.4230/LIPIcs.CCC.2025.14).
- Jörg Hoffmann, Carla Gomes, and Bart Selman, "Planning CNFs with Small DPLL Proofs," MPI-I-2005-2-001.
- Clay Mathematics Institute, "P vs NP." [Problem page](https://www.claymath.org/millennium/p-vs-np/).

Abstract only:

- Serge Gaspers and Stefan Szeider, "Backdoors to Satisfaction Continued," Computer Science Review 60 (2026), article 100868. DOI [10.1016/j.cosrev.2025.100868](https://doi.org/10.1016/j.cosrev.2025.100868).

Not opened, and not used as evidence: Haken's pigeonhole resolution lower bound, Alekhnovich–Razborov 2008, Dowling–Gallier, and Aspvall–Plass–Tarjan. They are named where a later paper depends on them.

## Q. Author, citation, and contribution policy

Amit Brahmbhatt  
Quantum Clarity LLC

Professional website: [https://www.amit-brahmbhatt.dev/](https://www.amit-brahmbhatt.dev/).

To cite the research record, use [CITATION.cff](CITATION.cff). The research closeout date is 2026-12-07. That date is not a public release date. No public release date is assigned. The repository address is [https://github.com/amitb-quantum/pnp-research](https://github.com/amitb-quantum/pnp-research). There is no DOI, no ORCID in this file, and no claim of peer review or of a journal venue.

Corrections, reproducibility reports, mathematical criticism, and identification of overlooked prior art are welcome as issues or as mail to the author once a public contact channel is chosen. The useful corrections are factual: a missed theorem, a broken reproduction step, an over-wide claim.

The project is dormant. Publishing the record does not commit the author to further development, to Phase 4, or to answering the closed promise problem again.

Original Python and Lean source code is under the MIT License. Original research documentation and the original research artifacts named in [LICENSING.md](LICENSING.md) are under Creative Commons Attribution 4.0 International. Third-party software, Mathlib, and cited papers keep their own licenses. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Contribution rules for the dormant project are in [CONTRIBUTING.md](CONTRIBUTING.md).
