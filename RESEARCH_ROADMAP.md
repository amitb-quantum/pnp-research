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

## If the session continues later

The next useful target is a machine-checked statement of polynomial-time many-one reduction for a tiny, fully specified language, or a certified UNSAT proof for one pigeonhole instance. Either target is still far from a separation or a collapse. It should be chosen in the decision log, not started because it sounds closer to the Millennium problem.
