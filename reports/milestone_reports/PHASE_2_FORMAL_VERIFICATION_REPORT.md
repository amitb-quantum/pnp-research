# Phase 2 — formal verification foundations

Date: 2026-12-06. Decision in force: Option A only. Option B was not started. No search for a polynomial-time 3-SAT algorithm was started. No new experimental campaign was run.

This phase adds a machine-checked verifier and a source-level quadratic bound, and it records a literature boundary. It does not claim a breakthrough. P versus NP is unchanged in this repository.

## Audit of the initial campaign

`ac44d6b9e3cee36348ace8cf3ac4969552b6c01e` and `82563db422c5c25dad718c379c38811961608114` are both git objects of type commit. The second is the parent-child successor of the first and was HEAD at the start of this phase. The working tree was clean before the Phase 2 files were written.

The existing suite was run again in the `pnp-research` environment: 25 tests passed.

The two Phase 1 theorems were reprinted. `empty_clause_unsat` and `contradictory_units_unsat` still depend only on `propext`. The Phase 2 printout is in `verification/axiom_audits/print_axioms.txt`.

H004 stays EMPIRICAL and RESTRICTED to the E001 instances and to the Python verifier and enumerator. On the satisfiable instances the exhaustive counts are early exits, not `2^n`. The Lean inequality in this phase is a bound on `verifyWork` alone. It does not say that verification is asymptotically cheaper than every search procedure, and it does not promote H004 to a theorem.

H002, H003, and H005 stay falsifications of restricted claims. They are not scientific discoveries. H001 was not attacked.

## Established mathematics, separate from what was reproduced

Cook 1971 was read from the author's scan. OCR on that scan is imperfect. Theorem 1, as printed, is P-reducibility of polynomial-time nondeterministic acceptance to DNF tautologies, by query machines. That is an oracle reduction.

Karp 1972 was read from the CMU course PDF. OCR damaged the definition line of his reducibility. The following lemma is the many-one pattern: one polynomial-time function, then one membership test. His Theorem 2 records that a polynomial-time algorithm for SATISFIABILITY would put every language in NP into P.

Cook and Reckhow 1979 was read from the author's PDF. A polynomially bounded proof system for tautologies is equivalent to NP being closed under complementation. They leave open whether any conventional system is polynomially bounded.

Razborov and Rudich were read from the 11 September 1999 preprint text, not from a line-by-line check of the journal pagination. Natural proofs, the pseudorandomness hypothesis, and the unconditional discrete-logarithm statement are recorded in the survey.

Levin 1973, Baker–Gill–Solovay 1975, and Aaronson–Wigderson 2008 were not opened. Haken 1985 was not opened. Those items stay unread.

Reproduced observations, which are not the theorems above: the 25 tests; E001 through E006 as already recorded; the `n + 1` search-to-decision call counts on the four satisfiable E001 instances; the H002, H003, and H005 counterexamples.

## Machine-checked results

`formal/PNPFormal/PNPFormal/Verifier.lean` defines zero-based variables, literals, clauses, CNF formulas, candidate lists, sequential lookup, evaluation, and `verify`.

`verify_iff_satisfies` says that `verify` returns true if and only if three conditions hold: the list length equals the declared variable count, every literal index is strictly below that count, and every clause contains a literal whose lookup bit is the opposite of its polarity bit. The right-hand side is a quantified statement. It is not a copy of the Boolean function, so the equivalence is not vacuous.

Consequences, also machine-checked:

- a formula that contains an empty clause is rejected;
- a formula with no clauses is accepted when the list has the declared length;
- a list of the wrong length is rejected;
- a literal whose index is at least `numVars` is rejected.

`decide` checks the five concrete edges: empty formula on the empty list; empty clause; short assignment; index equal to `numVars`; a positive unit clause under the matching bit and under the opposite bit.

`Cost.lean` defines `inputBits` and `verifyWork`. `verifyWork_quadratic` says

```text
verifyWork formula assign ≤ (inputBits formula assign + 1) ^ 2
```

for every formula and every list. The cost model charges a sequential scan of the assignment at every literal, a read of the variable-count header, the bits of each index, a sign bit, and a clause separator. It charges no unit-cost array access and no hidden preprocessing. The proof's own arithmetic is not a loop inside the verifier. Details are in `theory/complexity/SAT_VERIFIER_COMPLEXITY.md`.

`lake build` completed. There is no `sorry` and no `admit` in the Lean sources. No axiom is declared in this repository. Printed dependencies:

| Theorem | Axioms |
|---|---|
| Phase 1 `empty_clause_unsat`, `contradictory_units_unsat` | `propext` |
| Concrete `decide` examples | `propext` |
| `verify_iff_satisfies` and the four rejection or acceptance theorems | `propext`, `Quot.sound` |
| `inputBits_pos`, `verifyWork_quadratic` | `propext`, `Quot.sound` |

`propext` and `Quot.sound` are Lean kernel axioms. They are not assumptions about SAT. `sorryAx` and `Classical.choice` do not appear.

## Conditional results

Razborov–Rudich Theorem 4.1 is conditional on the stated pseudorandomness hardness. Their discrete-logarithm obstruction is not conditional. Neither is a result of this laboratory. Cook and Reckhow's conjecture that no conventional proof system is polynomially bounded is their conjecture. It was not adopted as a theorem.

The sequential cost model is an explicit assumption of `verifyWork_quadratic`. A different machine model can assign different charges. The inequality is about the functions that were defined, under those charges.

## Unresolved formalization gaps

`TM2ComputableInPolyTime` was not proved for this verifier. Mathlib at the pinned revision supplies the definition and an identity-machine example. It does not supply a TM2 program, a tape encoding of CNF, or a simulation of the list walk. That gap is C020. Closing it would still say nothing about finding a witness.

There is no proved correspondence theorem between the Python verifier and the Lean verifier. The index shift and the difference between construction-time rejection and check-time rejection are documented. They are not a bijection proof.

NP, Cook–Levin, and polynomial-time many-one reductions are not formalized in this project.

## Six-way classification

1. Established mathematics. Cook's query reduction; Karp's consequence that SAT in P would collapse P and NP; Cook–Reckhow on proof systems; Razborov–Rudich on natural proofs; polynomial-time 2-SAT and Horn-SAT as classical restricted algorithms.
2. Independently reproduced observations. The 25 tests. The recorded E001 call counts `n + 1`. The H002, H003, and H005 counterexamples. Finite solver agreement in E002.
3. Machine-checked results. The verifier equivalence, the edge cases, and `verifyWork ≤ (inputBits + 1)^2` in the sequential model. Axioms as printed.
4. Conditional results. The natural-proof obstruction under pseudorandomness, as read. The cost-model charges, as assumptions of the operation count.
5. Unresolved formalization gaps. A TM2 proof for this verifier. A proved Python–Lean translation. A formal definition of NP in this repository.
6. Possibly novel research questions. None of the theorems in this phase is novel. The three directions below are open technical questions. They are not results.

## Three directions that merit further work

These are not authorized by this report. None of them is an attempt to settle P versus NP.

1. Write a TM2 program for this verifier alone, with an explicit tape encoding, and prove `TM2ComputableInPolyTime` for that program. Success would replace C020. It would not decide SAT.
2. Machine-check one existing unsatisfiability argument for a named pigeonhole instance, or one existing resolution lower bound, after a separate decision. Option B stays unauthorized. A resolution lower bound would not, under Cook–Reckhow simulation, bound every stronger proof system.
3. Prove, for an explicitly defined infinite family that is not the set of all CNF formulas, whether unit propagation always leaves a residual formula in 2-CNF or in Horn form. H002 already shows that the residual is not always decided. A theorem about every CNF would be a polynomial-time SAT algorithm and is not the proposed question.

## Resources

The Conda environment `pnp-research`, the Ubuntu-26.04 distribution, the project-local Lean pin `v4.30.0`, and the local git repository were retained. The global elan default was not changed. No GPU work, no paid API, no remote repository, and no publication. The only executions were the existing test suite and `lake build`.
