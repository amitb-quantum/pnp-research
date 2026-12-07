# Mathlib audit

Date: 2026-12-06. Toolchain: Lean `4.30.0`, commit `d024af099ca4bf2c86f649261ebf59565dc8c622`, selected by `formal/PNPFormal/lean-toolchain`. Mathlib revision `c5ea00351c28e24afc9f0f84379aa41082b1188f`, which is the commit Lake checked out for input revision `v4.30.0`. Recorded in `lake-manifest.json`.

The global `elan` default was not changed. `elan show` reports the toolchain as overridden by this project's `lean-toolchain` file. The installed toolchains remain `v4.30.0` and `v4.34.0-rc2`.

## What was inspected

`Mathlib.Computability.TuringMachine.Computable` defines Turing machines that compute a function between encoded types, including `TM2ComputableInPolyTime`, whose time bound is a `Polynomial ℕ` evaluated at the length of the encoded input. The module header says the step count is the number of `step` calls and is comparable to a finer step count up to a constant factor. The documented theorem in that header is that the identity function is polynomial-time computable.

A search of `Mathlib/Computability` in this checkout found polynomial-time Turing machines and Akra–Bazzi polynomial-growth lemmas. It did not find a definition of the class P as a set of languages, a definition of NP, or a formal Cook–Levin theorem. That absence is an observation about this checkout, not a proof that no such development exists elsewhere.

No third-party complexity repository was added as a Lake dependency.

## What this project proved

`PNPFormal.empty_clause_unsat` and `PNPFormal.contradictory_units_unsat`.

`#print axioms` reported only `propext` for both. `propext` is propositional extensionality, part of Lean's standard kernel axioms. The output does not list `sorryAx`, `Classical.choice`, or a custom axiom. There is no `sorry` and no `admit` in the project sources.

These theorems say that an empty clause evaluates to false, and that the two unit clauses `(x)` and `(¬x)` cannot be simultaneously true. They do not mention polynomial time, reductions, or P versus NP.
