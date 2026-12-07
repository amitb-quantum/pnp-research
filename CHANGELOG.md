# Changelog

## 0.1.0

- Created the isolated project, Conda environment, and local git repository.
- PyEDA 0.29.0 was dropped from the required install after GCC 15 failed to compile its Espresso extension. See `optional-pip.txt`.
- Implemented CNF, an independent verifier, exhaustive search, DPLL, 2-SAT, Horn-SAT, and adapters.
- Preregistered E001–E006 and H002 before execution.
- Ran the campaign. H002, H003, and H005 were falsified. No timeout. No claim about P versus NP.
- Built `formal/PNPFormal` on Lean 4.30.0 against Mathlib `v4.30.0` at `c5ea003`. Two Boolean lemmas depend only on `propext`.
