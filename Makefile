.DEFAULT_GOAL := help

# optional arguments: `make test ARGS=src/leet_code/stack`, `make run FILE=<path>`
ARGS ?=
FILE ?=

.PHONY: help install update format fix lint hooks test cov run check clean

help: ## Show this help
	@awk 'BEGIN {FS = ":.*## "} /^[a-z-]+:.*## / {printf "  \033[36m%-10s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)

# --- environment --------------------------------------------------------------
install: ## Create the environment and install the git hooks
	uv sync
	uv run pre-commit install

update: ## Upgrade every locked dependency to its latest allowed version
	uv lock --upgrade
	uv sync

# --- code quality -------------------------------------------------------------
format: ## Format the code
	uv run ruff format

fix: ## Auto-fix lint issues, then format (what is left is printed)
	uv run ruff check --fix --exit-zero
	uv run ruff format

lint: ## Check formatting, lint rules and types without changing files
	uv run ruff format --check
	uv run ruff check --no-fix
	uv run ty check

hooks: ## Run every pre-commit hook on every file
	uv run pre-commit run --all-files --show-diff-on-failure

# --- tests --------------------------------------------------------------------
test: ## Run the tests (ARGS=<path> to narrow down)
	uv run pytest $(ARGS)

cov: ## Run the tests with the coverage table, and write the HTML report to htmlcov/
	uv run pytest --cov --cov-report=term --cov-report=html
	@echo "report: htmlcov/index.html"

run: ## Run one solution with its tests: make run FILE=<path>
	@test -n "$(FILE)" || { echo "usage: make run FILE=src/leet_code/<topic>/<file>.py"; exit 1; }
	uv run python "$(FILE)"

# --- everything ---------------------------------------------------------------
check: lint hooks test ## Run everything CI runs

clean: ## Delete caches and coverage data
	rm -rf .pytest_cache .ruff_cache .coverage htmlcov
	find . -path ./.venv -prune -o -type d -name __pycache__ -prune -exec rm -rf {} +
