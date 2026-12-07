# P versus NP research lab

Independent exploratory research on the Clay Mathematics Institute problem P versus NP.

This repository does not contain a proof that P = NP or that P ≠ NP. The problem is open.
Experimental results are empirical. Machine-checked Lean files, where present, state only the
theorems that Lean accepted, and those theorems are not a resolution of P versus NP.

Run from the Ubuntu-26.04 WSL distribution, inside this directory:

```bash
make setup
make verify-env
make test
make baseline
make formal
make report
```

The Conda environment is `pnp-research`. Commands are one-shot and do not require an
interactive shell:

```bash
wsl.exe -d Ubuntu-26.04 -e bash -lc 'cd ~/projects/pnp-research && make test'
```

Resource caps for the initial campaign are in `config/resource_limits.yaml`.
Session instructions for the research agent are in `AGENTS.md`.
The first campaign is written up in `reports/milestone_reports/INITIAL_RESEARCH_REPORT.md`.
