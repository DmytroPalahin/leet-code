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
# notes, release-check: the version, e.g. 0.2.0
VERSION ?=

.PHONY: help setup run fix lint commits test coverage changelog check links notes \
	release-check update clean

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

changelog: ## Check the format of CHANGELOG.md
	$(PYTHON) -m tools.changelog check

check: lint commits test ## The Lint and Test jobs of CI: the hooks on every file, the commit messages, the tests

links: ## Check the links of every Markdown file (needs lychee)
	lychee --config .lychee.toml --no-progress './**/*.md'

notes: ## Print the release notes of VERSION, e.g. make notes VERSION=0.2.0
	@test -n "$(VERSION)" || { echo "usage: make notes VERSION=X.Y.Z" >&2; exit 2; }
	@$(PYTHON) -m tools.changelog notes $(VERSION)

# The two files are read in the folder, and a tag names HEAD: they have to be committed as they
# stand, or the answer is about a commit nobody made.
release-check: ## Check that HEAD can be tagged, e.g. make release-check VERSION=0.2.0
	@test -n "$(VERSION)" || { echo "usage: make release-check VERSION=X.Y.Z" >&2; exit 2; }
	@git diff --quiet HEAD -- pyproject.toml CHANGELOG.md \
		|| { echo "✗ pyproject.toml or CHANGELOG.md has changes that are not committed: a tag names a commit" >&2; exit 1; }
	@test "$$($(PYTHON) -c 'from tools import project_version; print(project_version())')" = "$(VERSION)" \
		|| { echo "✗ pyproject.toml is not at version $(VERSION)" >&2; exit 1; }
	@$(PYTHON) -m tools.changelog notes "$(VERSION)" >/dev/null
	@git merge-base --is-ancestor HEAD origin/main \
		|| { echo "✗ HEAD is not a commit of origin/main: a release is tagged on main" >&2; exit 1; }
	@echo "✓ HEAD can be tagged v$(VERSION): pyproject.toml, CHANGELOG.md and main agree"

update: ## Update the rev of the pre-commit hooks and the versions of uv.lock, as Dependabot does
	$(UV) run pre-commit autoupdate
	$(UV) lock --upgrade

clean: ## Remove the caches and the coverage data
	rm -rf .pytest_cache .ruff_cache .coverage htmlcov
	find . -path ./.venv -prune -o -type d -name __pycache__ -prune -exec rm -rf {} +
