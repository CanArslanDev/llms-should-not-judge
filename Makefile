PYTHON ?= python

results:
	$(PYTHON) experiments/analysis.py
	$(PYTHON) experiments/figures.py
	$(PYTHON) experiments/check_numbers.py

paper:
	$(PYTHON) paper/build.py

check:
	$(PYTHON) paper/check_references.py

.PHONY: results paper check
