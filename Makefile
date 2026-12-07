SHELL := /bin/bash
CONDA := $(HOME)/miniforge3/bin/conda
RUN := $(CONDA) run -n pnp-research --no-capture-output

.PHONY: setup verify-env test lint baseline formal report

setup:
	bash scripts/bootstrap.sh

verify-env:
	bash scripts/verify_environment.sh

test:
	$(RUN) python -m pytest

lint:
	$(RUN) ruff check src tests
	$(RUN) mypy src/pnp_research

baseline:
	$(RUN) python -m pnp_research.analysis.campaign

formal:
	bash scripts/verify_proofs.sh

report:
	$(RUN) python -m pnp_research.analysis.report
