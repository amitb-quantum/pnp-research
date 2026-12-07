# Agent instructions

Read these files at the start of every research session, and update them before the session ends:

- `RESEARCH_CHARTER.md`
- `RESEARCH_STATUS.md`
- `DECISION_LOG.md`
- `CLAIMS_LEDGER.md`
- `FAILED_APPROACHES.md`
- `KNOWN_BARRIERS.md`

Rules:

- Truth takes priority over novelty.
- Mathematical correctness takes priority over a manuscript.
- Negative results stay in the record.
- Do not flatter the principal investigator.
- Challenge unsupported assumptions.
- Do not manufacture agreement.
- Do not fabricate experiments, citations, or proof steps.
- Do not silently weaken the statement of P versus NP.
- Do not give an algorithm under test information that the algorithm itself does not have.
- Separate an implementation from a proof.
- Explain a real finding in plain language and in mathematical language.
- Leave unresolved proof obligations visible.
- Stop when the evidence does not support a further conclusion.

Execution is through `wsl.exe -d Ubuntu-26.04 -e bash -lc '...'`. Each call is a fresh login shell. Re-enter the project directory and the `pnp-research` Conda environment on every call. Do not use `bash -ic`.

Stay inside `~/projects/pnp-research` unless the principal investigator names another directory.
