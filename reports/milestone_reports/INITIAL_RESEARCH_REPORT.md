# Initial research report

Date: 2026-12-06. Principal investigator: Amit Brahmbhatt.
Repository: `~/projects/pnp-research` on Ubuntu-26.04. No remote.

## Executive summary

The laboratory is set up, the reference SAT code runs, and the preregistered campaign finished well inside its limits. Three narrow hypotheses were falsified by explicit formulas or by an exhaustive check of eight graphs. None of those falsifications is a result about P versus NP.

P = NP and P ≠ NP are both unresolved here. The campaign produced no credible new mathematical insight beyond established results.

| Milestone | Status |
|---|---|
| M0 Environment | PASS |
| M1 Foundations | PARTIAL |
| M2 Baseline | PASS |
| M3 Hypotheses | PASS |
| M4 Formal lemma | PASS, narrow scope |
| M5 Breakthrough review | NOT STARTED |

## Environment

| Item | Value |
|---|---|
| Distribution | Ubuntu-26.04, user `manager`, WSL 2 |
| CPU | 24 cores visible. The campaign used 1 worker. The cap is 4 |
| Memory | 19 GB total, about 17 GB available at setup. Campaign peak RSS about 65 MB. Cap is 4 GB per process |
| Disk | about 587 GB free |
| Conda | Miniforge at `~/miniforge3`, conda 26.5.3, environment `pnp-research`, Python 3.12 |
| Compilers | GCC 15.2.0. Clang is not installed |
| Git | 2.53.0. Local repository only. Initial code commit `6e273fd8bff5fef35ade269b04627a7fb79ea2b7` |
| GPU | NVIDIA GeForce RTX 5090 is visible to `nvidia-smi`. No GPU process was started |
| Lean | elan 4.2.4. Project toolchain Lean 4.30.0. Global default was not set |

PyEDA 0.29.0 failed to build. GCC 15 rejected an incompatible `qsort` callback in `thirdparty/espresso/src/cofactor.c`. It was moved to `optional-pip.txt` and is not imported. The essential SAT stack installed.

Installed versions used by the campaign:

| Package | Version |
|---|---|
| numpy | 2.5.5 |
| scipy | 1.18.1 |
| sympy | 1.14.0 |
| pandas | 3.1.2 |
| networkx | 3.7 |
| python-sat | 1.9.dev26 |
| z3-solver | 5.5.0.0 |
| pycryptosat | 5.18.1, installed, not used as an E002 backend |
| bitarray | 3.12.5 |
| ortools | 9.15.6755, installed, not used in the campaign |

PySAT backends that solved a one-literal probe: MiniSat 2.2, Glucose 3, Glucose 4, CaDiCaL 1.0.3, 1.5.3, and 1.9.5, MapleChrono, MapleCM, MapleSAT, MergeSat 3, Lingeling, and MiniSat-GH. Kissat was not probed and is not claimed. The preregistration said to use the first two discovered backends. Those were MiniSat 2.2 and Glucose 3. CaDiCaL was available and was not added after the fact.

Lockfiles: `reproducibility/environment-resolved.yml`, `conda-explicit.txt`, `pip-freeze.txt`, `system_info.txt`. Conda warned that the pip packages cannot be locked by `conda env export` alone. The pip freeze file is the record for those packages.

Resource caps are in `config/resource_limits.yaml`. The campaign's own preregistered solver cap was 10 seconds, stricter than the 60-second charter cap. Wall clock was 0.535 seconds. No solver returned TIMEOUT.

## Directory structure

The tree in the charter was created under `~/projects/pnp-research` on the Linux filesystem. Directories with no research content contain `PENDING.md`. Raw campaign JSON is in `results/raw/` and `benchmarks/results/`. Generated DIMACS files are in `benchmarks/instances/`. Counterexamples are in `proofs/counterexamples/`. The Lean project is `formal/PNPFormal/`.

## Tests

`python -m pytest` in the `pnp-research` environment: 25 passed. Ruff and mypy reported no issues on `src/pnp_research` at the code commit.

The tests cover empty formulas, empty clauses, partial assignments, malformed DIMACS, agreement of DPLL, 2-SAT, and Horn-SAT with exhaustive search on small instances, the 3-CNF clause split, search-to-decision, a zero timeout that stays TIMEOUT, the exhaustive variable cap that stays UNKNOWN, treewidth of K2, K3, and K4, and the PySAT and Z3 smoke checks.

A passing test is a check of the tested behavior. It is not a proof for every formula.

## Baseline results

All figures below are from the JSON files. They are empirical.

### E001, search versus one check

Satisfiable instances stopped at the first hit. They did not examine 2^n assignments.

| Instance | Outcome | Assignments examined | Literals read by the verifier | Decision calls to recover a witness |
|---|---|---|---|---|
| random 3-CNF, n=8, m=20, seed 1 | SAT | 35 | 30 | 9 |
| random 3-CNF, n=10, m=30, seed 2 | SAT | 24 | 46 | 11 |
| random 3-CNF, n=12, m=40, seed 3 | SAT | 17 | 67 | 13 |
| planted 3-CNF, n=10, m=30, seed 4 | SAT | 289 | 49 | 11 |
| `(x)` and `(¬x)` | UNSAT | 2 | — | — |
| four binary clauses on two variables | UNSAT | 4 | — | — |

Every SAT witness passed the independent verifier. The two UNSAT rows examined every assignment. The witness-recovery column is Cook's self-reduction: n+1 calls to the same exhaustive decision procedure. That is a correct reduction and an exponential algorithm.

### E002, solver agreement

Exhaustive search, DPLL, MiniSat 2.2, Glucose 3, and Z3 agreed on all six instances: three satisfiable random or planted formulas, pigeonhole with 2 holes, pigeonhole with 3 holes, and a 12-literal implication chain.

The pigeonhole formulas are unsatisfiable. Exhaustive search enumerated 2^6 and 2^12 assignments. The CDCL and Z3 rows say `solver-reported-unsat`. For these two formulas the exhaustive row is an independent certificate. That certificate does not extend to a formula this enumerator refuses, which starts at 21 variables.

No row timed out. Agreement on twelve-variable formulas is not an asymptotic comparison.

### E003, propagation

On the implication chain, unit propagation returned SAT after 13 recorded operations. Exhaustive search examined all 4096 assignments, because the unique satisfying assignment is the last mask in this bit order. Branching without propagation used 169 operations.

On the two propagation-resistant formulas, unit propagation and pure-literal elimination returned UNKNOWN. Exhaustive search returned UNSAT and SAT respectively. On one random 8-variable formula, propagation returned UNKNOWN while full DPLL returned SAT in 140 operations and branch-only search used 4843.

Propagation reduced search on the chain and did not decide the other formulas. The cost of the propagation scans is included in the operation counts. UNKNOWN was not converted to UNSAT.

### E004, structure

A disjoint union of two 6-variable blocks had two components, `{1..6}` and `{7..12}`. The assignment space of the union has size 4096. The two blocks together have size 64+64 = 128. The implemented enumerator exited after 834 assignments because it found a witness early. The identity 2^{n1+n2} = 2^{n1}·2^{n2} is arithmetic. Using it requires the formula to have no cross-clause. It does not decide a connected 3-CNF.

The finite treewidth claim is false. Widths for seeds 0..7 were 7, 6, 7, 7, 6, 7, 7, 7. Every graph was connected.

### E005, restricted SAT

2-SAT agreed with exhaustive search on 10 random instances with 10 variables and 24 clauses, and every SAT witness verified. Horn-SAT did the same on 10 random Horn instances. A ternary clause made the 2-SAT solver return ERROR. The Horn guard returned ERROR on a non-Horn clause.

Scaling runs at 20, 40, and 80 variables all returned UNSAT in under a millisecond. No degree was fitted. A sub-millisecond sample of three unsatisfiable draws is not a polynomial-time proof. The classical polynomial algorithms are cited as established restricted theorems. This session reimplemented them and tested them. It did not re-prove them.

### E006, equations and a toy circuit

A random full-rank 10-by-10 system over GF(2), seed 0, has one solution. Gaussian elimination matched the hidden solution in 340 bit operations. Enumeration examined 1024 assignments. The gap is the linear structure. It is not a statement about SAT.

The and-xor toy on 6 bits had one preimage of the chosen target, because the target was computed from a known input. Exhaustive search and Z3 both returned SAT on the encoding. Finding a preimage of a 6-bit function the program itself defined does not invert a deployed function and does not show that the existence of a solution is an algorithm.

## Mathematical foundation

Working definitions are in `theory/definitions/core_definitions.md`, taken from Cook's official problem statement, which was read in full.

P is the class of languages decided by a deterministic Turing machine in time at most n^k + k. NP is defined by a polynomial-time checking relation and a polynomially long certificate. P ⊆ NP. The open question is the converse. SAT and 3-SAT are NP-complete on Cook's account of his 1971 theorem. If either is in P, then P = NP. The 1971 paper was not opened. The search problem reduces to the decision problem by substituting one variable at a time. The implementation does that and remains exponential when the decision procedure is exhaustive search.

M1 is PARTIAL because that chain of attribution was documented honestly, and the original Cook, Levin, and Karp papers were not re-read.

## Formal verification

`lake update`, `lake exe cache get`, and `lake build` succeeded for `formal/PNPFormal`. Mathlib and its Lake dependencies were fetched. The cache reported the oleans already present and decompressed. The build compiled this project's modules only.

| Theorem | Statement | Axioms |
|---|---|---|
| `PNPFormal.empty_clause_unsat` | The empty clause evaluates to false under every assignment | `propext` |
| `PNPFormal.contradictory_units_unsat` | `(x)` and `(¬x)` are not jointly true | `propext` |

`propext` is propositional extensionality. There is no `sorry`, no `sorryAx`, and no project axiom. The output is `verification/axiom_audits/print_axioms.txt`.

Mathlib's `TM2ComputableInPolyTime` is a polynomial-time function on encoded types, including a polynomial-time identity. This checkout's `Mathlib/Computability` tree was not found to define NP or Cook–Levin. The Boolean lemmas were not connected to that Turing-machine development. A successful build is not a theorem about P versus NP.

## Known barriers

Relativizing arguments cannot settle the question, because there is an oracle with P = NP and oracles with P ≠ NP. Natural proofs, in the Razborov–Rudich pattern, are a conditional obstruction under cryptographic pseudorandomness, not an unconditional ban on every circuit lower bound. Algebrizing arguments cannot be the whole of a proof that P ≠ NP, because there is an algebraic oracle with P = NP. The write-up is `KNOWN_BARRIERS.md`. The 1975, 1997, and 2008 papers were not opened. Cook's problem statement and Aaronson's 2017 survey were.

No argument in this repository is claimed to escape any barrier.

## Five hypotheses

1. H001. Some uniform deterministic machine decides 3-SAT in time n^k + k. UNRESOLVED. No candidate was proposed. The campaign does not touch it.
2. H002. Unit propagation and pure literals decide every CNF. FALSIFIED. Selected investigation.
3. H003. Eight named random 3-CNFs have primal treewidth at most 2. FALSIFIED by computing all eight widths.
4. H004. On the E001 satisfiable instances, one verification reads a recorded number of literals and exhaustive search records a different count. EMPIRICAL and restricted. The search counts are early exits.
5. H005. Forward chaining without the Horn guard is correct for every CNF. FALSIFIED by a spurious UNSAT.

## First investigation

H002 was selected before the run because it is local, mechanical, and falsifiable, not because a collapse or a separation would have been exciting.

The propagation-only solver was run on the two preregistered formulas. It returned UNKNOWN on both. Exhaustive search returned UNSAT on the first and SAT on the second. The universal claim is false.

It remains true that the same propagation decides the implication chain and the contradictory units. That is a restricted success and was recorded in E003.

Barrier note for H002: there is nothing to classify as non-relativizing, non-natural, or non-algebrizing. The claim was about one algorithm, and a counterexample killed it.

## Negative results

- H002, H003, and H005 are false on the domains that were written down.
- PyEDA does not build with this GCC.
- Clang is absent. It was not required.
- Solver-reported UNSAT is not a proof object, except where exhaustive enumeration also finished.
- Random 2-SAT and Horn-SAT timing at three sizes produced no usable scaling curve.
- Mathlib, in the modules inspected, does not hand this project a formalization of NP.

## Scientific limitations

The instances are tiny. Several satisfiable exhaustive runs stopped at the first witness, so they do not display a 2^n cost. Operation counts are instrumentation in this interpreter, not Turing-machine steps. 2-SAT and Horn-SAT were tested, not re-proved. Treewidth was computed only up to 8 vertices, which was the preregistered cap. One worker was used. The dev version `python-sat 1.9.dev26` is what pip installed. Kissat was not checked. No DRAT or LRAT proof was checked. The Lean lemmas use `propext` and say nothing about complexity classes.

## Reproduction

From Windows, with this repository at `~/projects/pnp-research` in Ubuntu-26.04:

```bash
wsl.exe -d Ubuntu-26.04 -e bash -lc 'cd ~/projects/pnp-research && make test'
wsl.exe -d Ubuntu-26.04 -e bash -lc 'cd ~/projects/pnp-research && make baseline'
wsl.exe -d Ubuntu-26.04 -e bash -lc 'cd ~/projects/pnp-research && make formal'
wsl.exe -d Ubuntu-26.04 -e bash -lc 'cd ~/projects/pnp-research && make report'
```

`make baseline` rewrites the JSON under `results/raw/`. The copies already there are the run reported above. Checksums were appended to `reproducibility/checksums.sha256` during that run. Do not delete the raw files in order to tidy a table.

`make formal` rebuilds the Lean project and refreshes the axiom printout. It does not run `elan default`.

## Recommended next direction

Formalize the independent verifier as a polynomial-time function in Mathlib's `TM2ComputableInPolyTime`, or check one pigeonhole unsatisfiability proof with an external proof checker and record the checker's verdict.

Either task is a restricted correctness project. Neither decides H001. A search for a polynomial-time 3-SAT algorithm should not start until there is a candidate specific enough to attack with a counterexample and a barrier note. There is no such candidate now.

## Estimated cost of that next step

The verifier formalization is a Lean project on the existing toolchain. Expect a build measured in minutes if the cache stays warm, and a proof effort measured in careful definitions rather than in CPU. A proof-checker experiment on pigeonhole-3 can stay inside the same 60-second and 4 GB caps. No GPU and no cloud job is justified.

## Decisions for the principal investigator

- The next session may formalize verifier runtime, or check one UNSAT proof. Those are different projects. One should be chosen.
- PyEDA stays optional unless a Boolean-diagram experiment specifically needs it and a maintained fork builds.
- Clang is absent. Nothing in the current plan needs it.
- No file from this repository should be sent to CMI, to a journal, or to an outside reviewer unless you authorize that contact. The public rules page says CMI does not accept direct submissions.
- No git remote was created. Creating one is a separate decision.

## Direct answer

Does the research currently contain any credible new mathematical insight beyond established results?

No.
