# Research charter

Principal investigator: Amit Brahmbhatt.
Research agent: Grok, operating in Cursor.
Execution environment: Ubuntu-26.04 under WSL, project root `~/projects/pnp-research`.
Classification: independent exploratory mathematical research.
Status of the Millennium problem: open. No solution is claimed.

## Question

If a proposed solution of a computational problem can be verified in polynomial time, must there also exist a polynomial-time algorithm that decides whether a solution exists?

Both directions remain open in this laboratory:

- Hypothesis A: P = NP.
- Hypothesis B: P ≠ NP.

The laboratory does not assume either hypothesis. A useful restricted algorithm, a machine-checked lemma, a counterexample, or a documented negative result is a legitimate product. A resolution of the Millennium problem is not an expected deliverable.

## What counts as a proof

A proposed proof that P = NP must give a uniform deterministic algorithm, a correctness argument for every valid input, a termination argument, and a worst-case polynomial bound in the encoded input length, with preprocessing, memory, arithmetic, and subroutine costs included, and with a valid reduction to an established NP-complete decision problem.

A proposed proof that P ≠ NP must identify a language in NP and exclude every deterministic polynomial-time algorithm for it, in a stated model, with explicit quantifiers. A lower bound for one algorithm family is not that argument. A finite experiment is not that argument. A cryptographic assumption is not that argument.

## Operating limits

Initial experiments use at most four worker processes, about 4 GB of working memory per process, 60 seconds per solver call, and 15 minutes for the whole initial campaign. No GPU workload, paid API, cloud quantum job, or new WSL distribution is authorized. `sudo` is not used. Existing Conda environments and unrelated repositories are left alone. The global Lean default is not changed.

Nothing is published, submitted, or uploaded without authorization from the principal investigator.
