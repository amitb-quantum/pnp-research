# Mathlib audit

Date: 2026-12-06. Toolchain: Lean `4.30.0`, commit `d024af099ca4bf2c86f649261ebf59565dc8c622`, selected by `formal/PNPFormal/lean-toolchain`. Mathlib revision `c5ea00351c28e24afc9f0f84379aa41082b1188f`, which is the commit Lake checked out for input revision `v4.30.0`. Recorded in `lake-manifest.json`.

The global `elan` default was not changed. `elan show` reports the toolchain as overridden by this project's `lean-toolchain` file. The installed toolchains remain `v4.30.0` and `v4.34.0-rc2`.

## What was inspected

`Mathlib.Computability.TuringMachine.Computable` defines Turing machines that compute a function between encoded types, including `TM2ComputableInPolyTime`, whose time bound is a `Polynomial ℕ` evaluated at the length of the encoded input. The module header says the step count is the number of `step` calls and is comparable to a finer step count up to a constant factor. The documented theorem in that header is that the identity function is polynomial-time computable.

A search of `Mathlib/Computability` in this checkout found polynomial-time Turing machines and Akra–Bazzi polynomial-growth lemmas. It did not find a definition of the class P as a set of languages, a definition of NP, or a formal Cook–Levin theorem. That absence is an observation about this checkout, not a proof that no such development exists elsewhere.

No third-party complexity repository was added as a Lake dependency.

## What this project proved

Phase 1: `PNPFormal.empty_clause_unsat` and `PNPFormal.contradictory_units_unsat`. `#print axioms` reports only `propext` for both.

Phase 2: `verify_iff_satisfies`, the empty-clause, empty-formula, wrong-length, and out-of-range theorems, five concrete `decide` examples, `inputBits_pos`, and `verifyWork_quadratic`. The quantified theorems and the cost theorem print as `propext` and `Quot.sound`. The `decide` examples print as `propext` only.

Step-counted verifier (D025): `verifyC_result` prints as `propext` only. `verifyC_steps_le_verifyWork` and `verifyC_steps_quadratic` print as `propext` and `Quot.sound`. This printout was produced with Lean 4.32.2; every pre-existing line reproduced unchanged. A rebuild on the pinned 4.30.0 is pending.

`propext` and `Quot.sound` are Lean kernel axioms. The output does not list `sorryAx`, `Classical.choice`, or a custom axiom. There is no `sorry` and no `admit` in the project sources. The current printout is `verification/axiom_audits/print_axioms.txt`.

`verify_iff_satisfies` is an equivalence between the Boolean checker and a quantified satisfaction statement. `verifyWork_quadratic` bounds a separately defined operation count by `(inputBits + 1)^2`. Neither theorem mentions P or NP. Neither is a `TM2ComputableInPolyTime` result. The missing TM2 program, tape encoding, and simulation are recorded as C020.
