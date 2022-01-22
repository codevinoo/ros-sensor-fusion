.PHONY: install demo test
VENV := .venv
PYTHON := $(VENV)/bin/python
install:
	python3 -m venv $(VENV) && $(VENV)/bin/pip install -r requirements.txt pytest
demo: install
	$(PYTHON) -m fusion run --steps 50
test: install
	$(PYTHON) -m pytest tests/ -v
