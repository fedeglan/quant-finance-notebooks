# make env      create .venv and install requirements
# make run      execute all seven research notebooks (run_all.sh); make run STUDY=derivatives for derivatives-and-risk
# make run STUDY=kalshi-vs-vix   execute one study
PY ?= .venv/bin/python

env:
	uv venv .venv --python 3.11 || python3 -m venv .venv
	uv pip install --python $(PY) -r requirements.txt || $(PY) -m pip install -r requirements.txt

run:
	./run_all.sh $(STUDY)

.PHONY: env run
