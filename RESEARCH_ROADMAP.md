# Roadmap

The initial session stops after the bounded campaign. Later work requires a new decision-log entry.

## Done only when the acceptance check passes

| Milestone | Intent | Acceptance |
|---|---|---|
| M0 | Isolated environment | Conda env, import checks, two PySAT backends, Z3 smoke test, local git, reproducibility files |
| M1 | Foundations | Definitions from Cook's statement, three barriers, bibliography with inspection flags |
| M2 | Baseline | Verifier, exhaustive search, DPLL, adapters, 2-SAT, Horn-SAT, tests, campaign inside the time cap, results marked empirical |
| M3 | One falsification attempt | Five hypotheses written before the run; H002 executed; outcome recorded as whatever the run produced |
| M4 | One Lean theorem | Project-local toolchain, a theorem with no `sorry`, axiom printout saved |
| M5 | Breakthrough review | Not scheduled. Not implied by M0–M4 |

## Explicitly out of the initial session

- Any claim to have settled P versus NP.
- GPU, Qiskit, Cirq, CUDA-Q, or PyTorch installs.
- IBM Quantum jobs.
- A new global Lean default.
- Contacting CMI, journals, or outside reviewers.
- A public git remote.

## After Phase 3

R001–R005 do not justify another implementation phase. The backdoor question they restate is already answered for Horn, 2-CNF, and Horn ∪ 2-CNF, including the logarithmic-size slice of the strong problems, by the theorems in `literature/STRUCTURAL_TRACTABILITY_SURVEY.md`.

The TM2 verifier and a machine-checked pigeonhole certificate stay deferred. Either one would still be far from a separation or a collapse. Neither starts without a new decision-log entry.

Phase 3B closed the logarithmic unit-propagation question. The promise problem is in deterministic quasipolynomial time by Szeider's detection bound, and no polynomial algorithm or transferable conditional lower bound was found. It is not a scheduled experiment. The SAT-backdoor direction is closed. A new direction requires a new decision-log entry and is not implied by the unread 2026 survey.
