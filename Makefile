# Developer commands. Run `make` or `make help` to list them.
# Works with the GNU Make 3.81 shipped with macOS.

SHELL := /bin/bash
.DEFAULT_GOAL := help

UV     ?= uv
# the Python of the environment
PYTHON := $(UV) run python
# run: the solution to run with its tests
FILE   ?=
# test: a folder or a file, to run a part of the tests
ARGS   ?=
# commits: the revisions to read, by default the commits the branch adds to main
RANGE  ?= origin/main..HEAD
# coverage: more options for pytest-cov, as CI gives for the summary of a run
COVERAGE_ARGS ?=

.PHONY: help setup run fix lint commits test coverage check update clean

help: ## Show this help
	@printf "\033[1mLeetCode\033[0m: make <target>\n\n"
	@grep -E '^[a-zA-Z0-9_-]+:.*?## ' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-16s\033[0m %s\n", $$1, $$2}'

setup: ## Install the Python environment and the Git hooks
	$(UV) sync --locked
	$(UV) run pre-commit install --install-hooks --hook-type pre-commit --hook-type commit-msg

run: ## Run one solution with its tests, e.g. make run FILE=src/leet_code/stack/155-medium-min-stack.py
	@test -n "$(FILE)" || { echo "usage: make run FILE=src/leet_code/<topic>/<file>.py" >&2; exit 2; }
	$(PYTHON) "$(FILE)"

fix: ## Apply the safe fixes of Ruff, then format the code
	$(UV) run ruff check --fix --exit-zero
	$(UV) run ruff format

lint: ## Run every pre-commit hook on every file, except the tests (make test)
	SKIP=pytest $(UV) run pre-commit run --all-files --show-diff-on-failure

commits: ## Check the messages of the commits the branch adds to main, e.g. make commits RANGE=HEAD~3..HEAD
	$(PYTHON) -m tools.commit_msg --range "$(RANGE)"

test: ## Run the test suite, or a part of it, e.g. make test ARGS=src/leet_code/stack
	$(UV) run pytest $(ARGS)

coverage: ## Run the test suite and list the lines of the solutions and of tools/ it does not reach
	$(UV) run pytest --cov $(COVERAGE_ARGS)

check: lint commits test ## The Lint and Test jobs of CI: the hooks on every file, the commit messages, the tests

update: ## Update the rev of the pre-commit hooks and the versions of uv.lock, as Dependabot does
	$(UV) run pre-commit autoupdate
	$(UV) lock --upgrade

clean: ## Remove the caches and the coverage data
	rm -rf .pytest_cache .ruff_cache .coverage htmlcov
	find . -path ./.venv -prune -o -type d -name __pycache__ -prune -exec rm -rf {} +
