# 📓 Changelog

Notable changes to the repository itself: layout, tooling and conventions.
Solved problems are tracked in [TRACKER.md](./TRACKER.md), not here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Releases are tagged `vX.Y.Z` on GitHub; the project is not published as a package.
Changes made before the first release are grouped by date.

## [Unreleased]

## [0.3.0] - 2027-01-01

### Changed

- The project runs on Python 3.14 (`.python-version`): 3.12 receives security fixes only, and 3.14 receives bug fixes until October 2027. It is also the lowest version the project accepts (`requires-python`, and Ruff's `target-version`; both were 3.12): uv refuses to install it on an older Python. The move changes no package version in `uv.lock`. The badge of the README, the manual, the architecture and the social preview name the Python in use; the manual says how to move to the next one, and a test fails when one of them names another version than `.python-version`.

## [0.2.0] - 2026-12-18

### Added

- `.editorconfig`, the file of my template: the editor writes every text file in UTF-8 with `LF` line endings, one final newline and no space at the end of a line, and indents each file type as the repository does (a tab in the `Makefile`, two spaces in YAML, JSON and Markdown, four in Python and TOML). Its `leet-code` section sets the line length of the Python code to 88, the value of Ruff.
- Type checking with [ty](https://docs.astral.sh/ty/): a hook and CI run `ty check`, with three rules that ty leaves off by default (a name assigned only in some branches, a bare `list` or `dict` in an annotation, a `# ty: ignore` without the name of its rule).
- **Release by tag**: a tag `vX.Y.Z` starts the Release workflow, which runs the checks of CI on the tagged commit, then publishes the GitHub release with the section of this file as its notes. The job that publishes installs nothing and runs no third-party action. Before the tag, `make release-check VERSION=X.Y.Z` says whether `pyproject.toml`, `CHANGELOG.md` and `main` agree, and `make notes VERSION=X.Y.Z` prints the notes.
- **One check for a run**: the last job of CI, named `CI`, waits for the others and fails when one of them did not pass.
- **Link check**: the Links workflow requests every link of the Markdown files with lychee, every Monday and on a pull request that changes a Markdown file. `make links` runs it locally.
- **Rules of `main` and of the release tags**, in `.github/rulesets/`: `main` changes through a pull request only, with signed commits and the `CI` check passed on a branch that is up to date; a tag `v*` is never moved or deleted. `make rulesets` sends the two files to GitHub, `make rulesets-check` compares them with what GitHub holds, and a test checks that the required check is a job of the workflow.
- `make github-settings` applies the settings GitHub keeps outside the repository: the description and the topics, a merge commit or a squash as the only ways to merge, secret scanning with push protection, Dependabot security updates, private vulnerability reporting, actions pinned to a commit and a read-only token for the workflows.
- **Community files**: two issue forms (a solution; the tooling and the repository) with blank issues off and a link to the private security report, a pull request template, `CODEOWNERS`, [SECURITY.md](./SECURITY.md) and [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), which adopts the Contributor Covenant 2.1.
- **Social preview**: the image a shared link to the repository shows, in a dark and a light theme. One page, `social-preview/social-preview.html`, is its source; `make social` has Chrome draw it at 2560 × 1280 px, and tests keep the page in line with `README.md` and the solution template.
- [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md): how the repository is built and why. Its goals and non-goals, how a solution file is run and tested, the tools, the quality gates, CI/CD, and the reason of each design decision.
- **Links between the documents**: a test follows every relative link and every link to a heading of the Markdown files, with the anchor GitHub writes. A renamed file or section no longer breaks a link unnoticed.
- A check of the format of this file, `tools/changelog.py`: a hook, `make changelog` and a test read the sections, their dates, their groups and their link references.
- A check of the commit messages, `tools/commit_msg.py`: a `commit-msg` hook reads the message of a commit, `make commits` the commits a branch adds to `main`, and CI runs it on every pull request.
- Hooks: ty, the tests (when a commit changes a file they read), markdownlint, actionlint with shellcheck, zizmor, `check-json` and `mixed-line-ending`.
- `tests/`, the tests of the repository itself: the two tools, `make release-check`, the `Makefile` (every `make <target>` of a document or a workflow exists), the hooks, and the workflows (every action pinned to a commit, a read-only token but for the release, a time limit for every job). The tests of a solution stay in its file.

### Changed

- [CONTRIBUTING.md](./CONTRIBUTING.md) is the full manual of the repository. It gains a first run, step by step, with what each command prints; the flow of an issue and a pull request; the rules of `main` and of the tags; the signed commits; the security settings; the versions and the release by tag. [README.md](./README.md) gains a CI/CD section and a table of the documents.
- **Commit messages** follow Conventional Commits with an emoji in front: `<emoji> <type>(<scope>): <summary>`, for example `✨ feat(stack): add 155 min stack`. They were `<emoji> <summary>`. The history is not rewritten.
- **Makefile**: the targets of my other repositories. `make setup` replaces the target `install`, `make lint` runs every hook on every file (it ran Ruff alone, and a target `hooks` ran the hooks), `make coverage` replaces the target `cov`, and `make check` is `lint`, `commits` and `test`. The target `format` is gone: `make fix` formats too.
- **CI**: the Lint job runs `make lint` and `make commits`, the Test job `make coverage`. Ruff ran twice in the Lint job, once directly and once as a hook.
- **Dependabot** runs on the 1st and the 15th of each month instead of every Monday, waits a week after a release for the actions too, and writes `👷 build(deps): …`.
- `pyproject.toml` follows the new version of my uv template: 37 Ruff rule groups instead of 16 (among them `ANN`, `PT`, `RET`, `N`, `PTH` and `TRY`) and 5 ignored rules instead of 27, the native `[tool.pytest]` table of pytest 9 with `strict = true`, `uv_build` as the build backend, and `requires-python = ">=3.12"` (the interpreter is still pinned by `.python-version`). No solution changes: their tests are `unittest` classes by design, so `PT009`, `PT027` and `RET505` join the rules ignored in the solution files.
- Coverage is measured on request: `make test` runs the tests alone, `make coverage` adds the coverage table, and CI runs `make coverage`. A debugger started on a test in the editor now stops at its breakpoints.
- Every warning raised during the tests is an error; the one of the anyio plugin, which comes with Jupyter, is silenced by name.
- `ruff check` only reports unless `--fix` is given: `make fix` and the hook pass it.
- `.gitignore` and `.gitattributes` are the current versions of my templates. `.gitignore` gains rules for databases, R, more credential files, the cache of the link checker and the worktrees of Claude Code; `.gitattributes` gains file types (`makefile`, `Containerfile`, R, `.ini`, two Excel formats) and optional blocks that stay commented. No tracked file becomes ignored, and none is stored differently.

### Removed

- The hooks `debug-statements` and `uv-lock`. Ruff reports a forgotten `breakpoint()` (rule group `T10`), and every hook that starts with `uv run` stops a commit whose `uv.lock` is out of date.

### Security

- `uv.lock` holds a fixed version of the eight packages Dependabot reported, 55 alerts in all: `certifi` 2026.10.18, `tornado` 6.6.1, `soupsieve` 4.0, `urllib3` 2.8.0, `jupyterlab` 4.6.4, `notebook` 7.6.3, `nbconvert` 7.17.2 and `filelock` 4.3.0. They come with Jupyter and with pre-commit; no solution imports them.

## [0.1.0] - 2026-11-29

### Added

- GitHub Actions workflow with two jobs: **Lint** (Ruff format check, Ruff linter, every pre-commit hook) and **Test** (pytest, with the coverage table in the run summary). It runs on every push to `main` and on every pull request.
- Dependabot configuration: weekly grouped updates for the Python packages, the GitHub Actions and the pre-commit hooks.
- pre-commit hooks: file checks (whitespace, end of file, merge conflicts, file-name case, TOML, YAML, large files, debug statements, private keys), validation of the workflow and Dependabot files, Ruff and the uv lock-file check.
- `Makefile` with the targets `install`, `update`, `format`, `fix`, `lint`, `hooks`, `test`, `cov`, `run`, `check` and `clean`.
- `CONTRIBUTING.md`: a step-by-step start with `make` and with `uv` only, the command reference, the naming conventions, the solution template, the testing guidelines, a troubleshooting table and the release steps.
- `CHANGELOG.md` and the MIT `LICENSE`.
- `.gitattributes` from my default template: LF line endings, explicit text and binary file types, diff headers per language, lock files marked as generated.
- `flake8-print`, `flake8-bandit`, `flake8-type-checking` and `flake8-unused-arguments` rule sets in the Ruff configuration.
- pre-commit, ipykernel and Jupyter in the `dev` dependency group.
- Tests for Min Stack and for Encode and Decode Strings, which had none.

### Changed

- `uv run pytest` now collects the tests that live inside each solution file. It used to point at an empty `tests/` directory and ran nothing.
- Tests of every solution rewritten as a table of cases with one `subTest` per case, with edge cases added: they now reach every line and branch of the solutions. Answers the problem accepts in any order are compared without regard to order.
- `pyproject.toml` aligned with my uv project template and adapted to this repository: the ignores the template applies to `tests/` apply to the solution files.
- Ruff and uv run from the project environment in the hooks, so commits, `make` and CI use the one version pinned in `uv.lock`.
- The actions in the workflow are pinned to a full commit hash, and CI runs uv in locked mode.
- `README.md` rewritten for uv, with badges, the command table and the tooling overview.
- `TRACKER.md` turned into tables with links to the problems and to the solutions.
- Three solution files renamed to follow `<id>-<difficulty>-<title>.py`: 22, 128 and 150.

### Fixed

- Tracker listed Evaluate Reverse Polish Notation as problem 155 instead of 150.
- `.gitignore` no longer ignores `.github/`, which kept workflows out of the repository.

## 2026-07-29

### Added

- uv project: `pyproject.toml`, `uv.lock` and `.python-version` (Python 3.12).
- Ruff, pytest and coverage configuration.
- `notebooks/` for scratch experiments.

### Changed

- Solutions moved from the repository root into `src/leet_code/<topic>/`.
- Roadmap screenshots renamed after their topics.

### Removed

- conda `environment.yml` and `setup.py`.

## 2024-10-28

### Added

- Initial repository with the solutions written so far, the roadmap screenshots and the tracker.
- conda environment and `setup.py`.

[Unreleased]: https://github.com/DmytroPalahin/leet-code/compare/v0.3.0...HEAD
[0.3.0]: https://github.com/DmytroPalahin/leet-code/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/DmytroPalahin/leet-code/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/DmytroPalahin/leet-code/releases/tag/v0.1.0
