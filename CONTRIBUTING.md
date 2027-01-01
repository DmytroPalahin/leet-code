# 🤝 Contributing

This is a personal learning repository: I solve the problems myself, so pull requests that add solutions to new problems are out of scope.

Everything else is welcome:

- 🐛 a bug or a missed edge case in an existing solution
- ✅ better test cases
- 💡 a cleaner or faster approach — open an issue to discuss it
- 📝 typos, broken links, tooling improvements

The rest of this document is the manual of the repository: how it is run, checked and protected. It doubles as my own checklist. [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) says how the repository is built, and why.

| To | Read |
| --- | --- |
| run the repository for the first time | [Quick Start](#-quick-start), then [First run, step by step](#first-run-step-by-step) |
| find a command | [Command Reference](#-command-reference) |
| add or change a solution | [Adding a Problem](#-adding-a-problem), [Layout and Naming](#-layout-and-naming), [Solution Template](#-solution-template), [Testing Guidelines](#-testing-guidelines) |
| propose a change | [Issues and Pull Requests](#-issues-and-pull-requests) |
| work on the tooling | [Automation](#-automation), [Dependencies](#-dependencies), and [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md), which says how the repository is built and why |
| write a commit | [Commit Messages](#-commit-messages) |
| make a release | [Changelog and Releases](#-changelog-and-releases) |
| understand a refusal of GitHub | [Branch and Tag Rules](#-branch-and-tag-rules), [Security Settings](#-security-settings) |
| get out of an error | [Troubleshooting](#-troubleshooting) |

## 🚀 Quick Start

You need two programs:

- [git](https://git-scm.com/downloads)
- [uv](https://docs.astral.sh/uv/getting-started/installation/) — it downloads Python 3.14, the version of `.python-version`, and every tool the project uses, so nothing else has to be installed by hand

`make` is optional. It is preinstalled on macOS and Linux and only gives shorter names to the commands. Every `make` target has an equivalent without it, so on Windows, or when you simply prefer it, use the second list.

### With make

```bash
# 1. get the code
git clone https://github.com/DmytroPalahin/leet-code.git
cd leet-code

# 2. create the environment and install the git hooks
make setup

# 3. make sure everything works: the hooks on every file, the commit messages, the tests
make check

# 4. run one solution together with its tests
make run FILE=src/leet_code/arrays_and_hashing/1-easy-two-sum.py

# 5. after you change something: fix what can be fixed automatically, then check again
make fix
make check
```

### With uv only

```bash
# 1. get the code
git clone https://github.com/DmytroPalahin/leet-code.git
cd leet-code

# 2. create the environment and install the git hooks
uv sync
uv run pre-commit install

# 3. make sure everything works: the hooks on every file (the tests are one of them),
#    then the commit messages of the branch
uv run pre-commit run --all-files
uv run python -m tools.commit_msg --range origin/main..HEAD

# 4. run one solution together with its tests
uv run python src/leet_code/arrays_and_hashing/1-easy-two-sum.py

# 5. after you change something: fix what can be fixed automatically, then check again
uv run ruff check --fix
uv run ruff format
uv run pre-commit run --all-files
```

There is no environment to activate: `uv run <command>` runs the command inside the project environment (`.venv/`) and first makes sure that environment matches `uv.lock`.

`.python-version` sets the Python of the environment, Python 3.14. The code is written for the same version and later (`requires-python` in `pyproject.toml`), and ty and Ruff check it against that version: uv refuses to install the project on an older Python.

The first run of the hooks takes a few minutes: pre-commit builds an environment for each of them, and downloads Node (for markdownlint) and Go (for actionlint) when the machine has none. The next runs reuse them.

### First run, step by step

For a first contact with the repository: every command, in the order to run it, with what a successful run prints. All of them run from the root of the repository; the commands without `make` are in the [Command Reference](#-command-reference).

#### Once

| Step | Command | What it does | What to expect |
| :---: | --- | --- | --- |
| 1 | `brew install uv` | installs uv, the only tool to install by hand: it brings Python and every package. For another system than a Mac, see [the page of uv](https://docs.astral.sh/uv/getting-started/installation/) | `uv --version` then prints a version |
| 2 | `make help` | lists every command | the list; nothing is installed or changed |
| 3 | `make setup` | creates `.venv`, with the Python of `.python-version` and the packages of `uv.lock`, then installs the Git hooks: before each commit, Git checks the files of the commit and its message | `Resolved … packages` and the packages it installs, then `pre-commit installed at .git/hooks/pre-commit`, and the same line for `commit-msg`. The first time, each hook builds its environment: a few minutes |
| 4 | `make check` | proves that the clone works, before any change: every hook on every file, the commit messages of the branch, the tests | one `Passed` line per hook, `✓ 0 commit message(s) of origin/main..HEAD follow the convention`, then `… passed` |

#### After a change of a solution (`src/leet_code/`)

| Step | Command | What it does | What to expect |
| :---: | --- | --- | --- |
| 5 | `make run FILE=src/leet_code/<topic>/<file>.py` | runs the file: its tests start at the end of it | one dot per test, `Ran … tests`, then `OK`. A failure names the test, the case and the two values |
| 6 | `make fix` | applies the safe fixes of Ruff and formats the code | `All checks passed!`, then `… files left unchanged`, or the number of files it reformatted. What Ruff cannot fix is listed with its file and its line |
| 7 | `make check` | the gate before the push, as in step 4 | as in step 4, with the number of commits of the branch |
| 8 | a branch, `git commit`, `git push`, a pull request ([the seven commands](#-issues-and-pull-requests)) | publishes the change: the hooks of step 3 check the files of the commit and its message, CI repeats step 7 on the pull request | one `Passed` or `Skipped` line per hook, then a green **CI** check on the pull request: merge it |

Steps 6 and 7 in one line: `make fix && make check`.

#### After a change of the tooling (`tools/`, `tests/`, a workflow, a hook)

| Step | Command | What it does | What to expect |
| :---: | --- | --- | --- |
| 9 | `make test` | runs the tests of the solutions and of the repository | `… passed`. A failure names its test, the file and the line |
| 10 | `make coverage` | the tests again, with the lines of `src/` and `tools/` that no test runs | `TOTAL … 100.00%`. A line without a test is listed under `Missing`: write its test |
| 11 | `make lint` | every hook on every file, except the tests: Ruff corrects and formats the Python code, ty checks the types, the workflows and the Markdown are read | one `Passed` line per hook, and `Skipped` for pytest. A hook that corrected a file says `Failed` and shows the change: run the command again, it passes |
| 12 | `make check` | once more before the push: steps 11 and 9, and the commit messages of the branch | as in step 4 |

#### When needed

| Command | What it does | What to expect |
| --- | --- | --- |
| `make test ARGS=src/leet_code/stack` | runs the tests of one folder or one file | `… passed`, for that folder alone |
| `make commits` | checks the messages of the commits the branch adds to `main` (see [Commit Messages](#-commit-messages)) | `✓ 3 commit message(s) of origin/main..HEAD follow the convention`, or the message that does not, with the form expected |
| `make changelog` | checks the form of `CHANGELOG.md` | `✓ CHANGELOG.md follows Keep a Changelog`, or one line per problem |
| `make notes VERSION=0.1.0` | prints the notes of a release, from `CHANGELOG.md` | the section of the version |
| `make release-check VERSION=X.Y.Z` | says whether HEAD can be tagged (see [Make a release](#make-a-release)) | `✓ HEAD can be tagged vX.Y.Z: pyproject.toml, CHANGELOG.md and main agree`, or the one thing that stops the tag |
| `make social` | Chrome draws the two images of the [social preview](#social-preview) | `✓ social-preview/social-preview-dark.png (… kB)`, and the same line for `light` |
| `make links` | requests every link of the Markdown files: needs [lychee](https://lychee.cli.rs/) (`brew install lychee`) and the network | a count of the links by result: what counts is that `Errors` is 0 |
| `make update` | updates the hooks and the packages, as Dependabot does | the new versions, written in `.pre-commit-config.yaml` and `uv.lock`: run `make check`, then commit both |
| `make clean` | deletes the caches and the coverage data: nothing Git tracks is removed | the two commands it runs |

- The hooks read the files Git tracks: `git add` a new file before `make lint` or `make check`, or it is checked for the first time by CI.
- `make github-settings`, `make rulesets` and `make rulesets-check` talk to GitHub and are for the owner of the repository: see [Branch and Tag Rules](#-branch-and-tag-rules) and [Security Settings](#-security-settings).
- A command that fails says why in its last lines: [Troubleshooting](#-troubleshooting) gives the fix for the messages met most often.

## 🧰 Command Reference

Run `make help` to print the list of targets.

### The same task with and without make

| Task | make | Without make |
| --- | --- | --- |
| Create or refresh the environment, install the git hooks | `make setup` | `uv sync --locked`<br>`uv run pre-commit install --install-hooks` |
| Run one solution together with its tests | `make run FILE=<path>` | `uv run python <path>` |
| Apply the safe fixes of Ruff, then format | `make fix` | `uv run ruff check --fix`<br>`uv run ruff format` |
| Run every hook on every file, except the tests | `make lint` | `SKIP=pytest uv run pre-commit run --all-files` |
| Check the commit messages the branch adds to `main` | `make commits` | `uv run python -m tools.commit_msg --range origin/main..HEAD` |
| Run all tests | `make test` | `uv run pytest` |
| Run the tests of one topic or one file | `make test ARGS=src/leet_code/stack` | `uv run pytest src/leet_code/stack` |
| Run the tests with the coverage table | `make coverage` | `uv run pytest --cov` |
| The same, with the HTML report in `htmlcov/` | `make coverage COVERAGE_ARGS=--cov-report=html` | `uv run pytest --cov --cov-report=html` |
| Run everything CI runs | `make check` | the `lint`, `commits` and `test` commands, one after another |
| Check the format of `CHANGELOG.md` | `make changelog` | `uv run python -m tools.changelog check` |
| Check the links of every Markdown file (needs [lychee](https://lychee.cli.rs/)) | `make links` | `lychee --config .lychee.toml './**/*.md'` |
| Print the notes of a release | `make notes VERSION=0.1.0` | `uv run python -m tools.changelog notes 0.1.0` |
| Say whether HEAD can be tagged | `make release-check VERSION=X.Y.Z` | only with `make` |
| Update the hooks and the locked dependencies | `make update` | `uv run pre-commit autoupdate`<br>`uv lock --upgrade` |

One hook alone, on every file: `uv run pre-commit run <hook> --all-files`, for example `ruff-check`, `ty` or `markdownlint-cli2`.

### Only with make

| Command | What it does |
| --- | --- |
| `make help` | Lists every target with a one-line description. |
| `make social` | Draws the two images of the [social preview](#social-preview) from their page. Needs Chrome or Chromium. |
| `make clean` | Deletes the caches and the coverage data: `.pytest_cache`, `.ruff_cache`, `.coverage`, `htmlcov`, `__pycache__`. |
| `make github-settings` | Applies the settings kept on GitHub only, see [Security Settings](#-security-settings). Needs `gh`. |
| `make rulesets` | Sends the rulesets of `.github/rulesets/` to GitHub, see [Branch and Tag Rules](#-branch-and-tag-rules). Needs `gh` and `jq`. |
| `make rulesets-check` | Compares the rulesets GitHub holds with the files. Needs `gh` and `jq`. |

### Only with uv

These manage the project itself, so they have no `make` target.

| Command | What it does |
| --- | --- |
| `uv add <package>` | Adds a dependency: updates `pyproject.toml`, `uv.lock` and the environment. |
| `uv add --dev <package>` | The same for a development tool (the `dev` group). |
| `uv remove <package>` | Removes a dependency. |
| `uv remove --dev <package>` | Removes a development tool; without `--dev` uv looks for it among the main dependencies only. |
| `uv lock` | Rebuilds `uv.lock` after `pyproject.toml` was edited by hand. |
| `uv lock --check` | Tells whether `uv.lock` is up to date, without changing it. |
| `uv lock --upgrade-package <package>` | Upgrades one package and leaves the rest as locked. |
| `uv sync --locked` | Installs exactly what `uv.lock` says and fails when the lock file is outdated. CI runs in this mode. |
| `uv tree --depth 1` | Shows the direct dependencies with their installed versions. |
| `uv tree --outdated --depth 1` | The same, marking the packages that have a newer release. |
| `uv run <command>` | Runs any command in the project environment: `uv run python`, `uv run jupyter lab`, `uv run ty check`. |
| `uv python list` | Lists the Python versions uv can see or install. |

## ➕ Adding a Problem

1. Create the file in the folder of its topic, named `<id>-<difficulty>-<kebab-case-title>.py`, and start from the [template](#-solution-template).
2. Write the solution and its tests, and run the file while you work:

   ```bash
   make run FILE=src/leet_code/<topic>/<file>.py   # or: uv run python src/leet_code/<topic>/<file>.py
   ```

3. Fix the style and run every check:

   ```bash
   make fix
   make check
   ```

4. Add a row to [TRACKER.md](./TRACKER.md) and update its counters.
5. Update the counters in the badges of [README.md](./README.md).
6. Commit, following [Commit Messages](#-commit-messages). The git hooks run on the files you staged; when a hook changes a file, stage it again and repeat the commit.

## 📁 Layout and Naming

```text
src/leet_code/<topic>/<id>-<difficulty>-<kebab-case-title>.py
```

| Part | Rule | Example |
| --- | --- | --- |
| `<topic>` | roadmap topic, `snake_case` | `binary_search` |
| `<id>` | LeetCode problem number | `875` |
| `<difficulty>` | `easy`, `medium` or `hard` | `medium` |
| `<kebab-case-title>` | problem title | `koko-eating-bananas` |

Helpers shared by several problems (for example `ListNode` or `TreeNode` with their builders) belong in an importable module such as `src/leet_code/common/linked_list.py`, used as `from leet_code.common.linked_list import ListNode`. The import works because `uv sync` installs the project into its own environment in editable mode.

## 🧱 Solution Template

One problem, one self-contained file: statement, solution, tests.

```python
# 1. Two Sum (Easy)
# https://leetcode.com/problems/two-sum/
#
# Given an array of integers nums and an integer target, return indices of
# the two numbers such that they add up to target.

import unittest


class Solution:
    # Time: O(...) · Space: O(...)
    def two_sum(self, nums: list[int], target: int) -> list[int]: ...


class TestSolution(unittest.TestCase):
    def setUp(self) -> None:
        self.solution = Solution()

    def test_two_sum(self) -> None:
        cases = [
            # (nums, target, expected)
            ([2, 7, 11, 15], 9, [0, 1]),  # LeetCode example 1
            ([3, 3], 6, [0, 1]),  # duplicates
            ([-3, 4, 3, 90], 0, [0, 2]),  # negative numbers
        ]
        for nums, target, expected in cases:
            with self.subTest(nums=nums, target=target):
                self.assertEqual(self.solution.two_sum(nums, target), expected)

    def test_two_sum_without_solution(self) -> None:
        with self.assertRaises(ValueError):
            self.solution.two_sum([1, 2], 10)


if __name__ == "__main__":
    unittest.main()
```

LeetCode's `camelCase` method names are written in `snake_case`. When the problem asks to design a class instead of a `Solution` (for example `MinStack`), the test class is named after it: `TestMinStack`.

## ✅ Testing Guidelines

- **Name the test after what it tests:** `test_<method_name>`, with a suffix for a special scenario.
- **One table of cases, one `subTest` per case.** A plain list of `assertEqual` calls stops at the first failure and hides the rest; `subTest` reports every failing case together with its input.
- **Cover more than the LeetCode examples:** empty or single-element input, duplicates, negative numbers, the boundaries from the constraints, and every branch of the solution. The coverage table of `make coverage` lists the lines no test reaches.
- **Do not assert an order the problem does not promise.** When "any order" is accepted, compare with `assertCountEqual` or sort both sides first.
- **Test the error path** with `assertRaises` when the solution raises.
- **Several implementations, one table:** when a file keeps a brute-force and an optimal version, loop over both with the same cases.
- **No code at module level** besides imports and constants: prints and demo calls run on import, so they also run under pytest.

pytest collects the `unittest` classes from every file under `src/`: the tests of a solution never go to `tests/`, which holds [the tests of the repository](#the-tests-of-the-repository).

## 🔀 Issues and Pull Requests

Every change starts with an [issue](https://github.com/DmytroPalahin/leet-code/issues) and reaches `main` through a pull request, whoever makes it:

```bash
gh issue create                                        # 1. the issue: what is wrong, what is proposed
git switch -c fix/two-sum-duplicates                   # 2. a branch from an up-to-date main: <type>/<what>
git commit -m "🐛 fix(arrays): handle duplicates"      # 3. small commits, one topic each
git push -u origin fix/two-sum-duplicates              # 4. the branch on GitHub
gh pr create                                           # 5. the pull request, from its template: CI starts
gh pr merge --merge --delete-branch                    # 6. once CI is green: merge, delete the branch
git switch main && git pull                            # 7. main, with the merge
```

- **New issue** on GitHub (`gh issue create --web`) offers a form for each kind of change: a [solution](./.github/ISSUE_TEMPLATE/solution.yml), and the [tooling and the repository](./.github/ISSUE_TEMPLATE/tooling.yml). A weakness is reported privately, as [SECURITY.md](./SECURITY.md) says.
- Without write access, fork the repository first (`gh repo fork --clone`) and stop at step 5: the maintainer merges.
- The pull request names the issue it closes (`Closes #123`) and follows its [template](./.github/PULL_REQUEST_TEMPLATE.md): what changes, the checks, what no check covers, the documentation.
- Run `make check` before the push.
- A change of the repository itself adds a line to [CHANGELOG.md](./CHANGELOG.md), under `## [Unreleased]`: [Changelog and Releases](#-changelog-and-releases) says how.
- [CODEOWNERS](./.github/CODEOWNERS) asks the maintainer for a review of every pull request, and the [Code of Conduct](./CODE_OF_CONDUCT.md) applies to every exchange.

## 🤖 Automation

The same checks run in three places, each one a safety net for the previous.

| When | What runs | Configured in |
| --- | --- | --- |
| Before every commit, on the staged files | the pre-commit hooks | [.pre-commit-config.yaml](./.pre-commit-config.yaml) |
| When the message of a commit is saved | the `commit-msg` hook | [.pre-commit-config.yaml](./.pre-commit-config.yaml) |
| On every push to `main` and every pull request | CI: the **Lint** job (`make lint`, then `make commits`), the **Test** job (`make coverage`, with the coverage table in the summary of the run), and the **CI** job, one result for the whole run | [.github/workflows/ci.yml](./.github/workflows/ci.yml) |
| On a version tag (`vX.Y.Z`) | Release: the jobs of CI on the tagged commit and, once they all passed, **Publish the release**: `make release-check`, then the GitHub release with the notes of `CHANGELOG.md` | [.github/workflows/release.yml](./.github/workflows/release.yml) |
| Every Monday, and on a pull request that changes a Markdown file | Links: lychee requests every link of the Markdown files | [.github/workflows/links.yml](./.github/workflows/links.yml) |
| On the 1st and the 15th of each month | Dependabot opens pull requests with updates: GitHub Actions, Python packages, hook versions | [.github/dependabot.yml](./.github/dependabot.yml) |

### The pre-commit hooks

| Hook | What it does |
| --- | --- |
| `check-yaml`, `check-toml`, `check-json` | Stop a commit with a broken YAML, TOML or JSON file. |
| `check-merge-conflict`, `check-case-conflict` | Stop a commit that contains conflict markers or two file names that differ only by letter case. |
| `check-added-large-files` | Stops a commit when a tracked file is larger than 1 MB. |
| `detect-private-key` | Stops a commit that contains a private key. |
| `end-of-file-fixer`, `trailing-whitespace`, `mixed-line-ending` | Make every file end with one newline, remove the spaces at the end of lines and turn `CRLF` line endings into `LF`. |
| `markdownlint-cli2` | Checks the Markdown files with the rules of [.markdownlint-cli2.yaml](./.markdownlint-cli2.yaml). |
| `check-github-workflows`, `check-dependabot` | Validate the files in `.github/` against the schemas of GitHub. |
| `actionlint` | Reads the workflows: their syntax, their expressions and, with shellcheck, the shell of their `run` steps. |
| `zizmor` | Looks for what a run of a workflow could be made to do: an action called by tag, a token with too many rights, an expression that injects a command. |
| `ruff-check`, `ruff-format` | Lint with the safe fixes applied, and format the Python files and the notebooks. |
| `ty` | Checks the types. |
| `pytest` | Runs the tests when a commit changes a file they read: a solution, a tool, a workflow, the `Makefile`, a document. |
| `changelog` | Checks the format of `CHANGELOG.md`, see [Changelog and Releases](#-changelog-and-releases). |
| `commit-msg` | Checks the message of the commit, see [Commit Messages](#-commit-messages). |

Ruff, ty, pytest, zizmor and shellcheck run from the project environment, so a commit, `make`, the editor and CI all use the one version pinned in `uv.lock`.

Good to know:

- When a hook fails or changes a file, the commit is not created. Look at the output, stage the changed files again and repeat the commit.
- A plain `uv run ruff check` only reports. `--fix` applies the safe fixes: `make fix` and the hook pass it.
- `uv run ty check` checks the types with the rules of `pyproject.toml`; the editor reads the same table.
- Every warning raised during the tests is an error (`filterwarnings` in `pyproject.toml`). A warning of a third-party package is silenced there by name, one line each.
- Unused imports are reported but never removed automatically (`unfixable = ["F401"]`); delete them by hand.
- To skip one hook once: `SKIP=ruff-check git commit -m "..."`. To skip all of them: `git commit --no-verify`. CI still runs them, and reads the commit messages of the branch.
- The actions in the workflows are pinned to a full commit hash, with the version in a comment. Dependabot updates both.
- The **CI** job waits for the other jobs of the run and fails when one of them did not pass: it is the one check to look at, and the only one a rule of `main` has to name.
- Each workflow gives its token no right by default, and each job asks for what it needs: to read the repository, except the job that creates a release. That job installs nothing: `make release-check` and `make notes` run with the Python of the runner.
- The links to LeetCode are not requested by the link check: LeetCode refuses automated clients. The exceptions are listed in [.lychee.toml](./.lychee.toml).
- GitHub pauses a scheduled workflow after 60 days without a commit in the repository. `gh workflow enable links.yml` switches it on again.

### The tests of the repository

`tests/` holds the tests of the repository itself, not of the solutions. `make test` runs them together with the tests of the solutions. Most of them read a file no run checks: a workflow, a ruleset, the hooks, the `Makefile`, a document.

| File | What it checks |
| --- | --- |
| `test_commit_msg.py` | the convention of the commit messages (`tools/commit_msg.py`) |
| `test_changelog.py` | the format of `CHANGELOG.md` and the notes of a release (`tools/changelog.py`); the version of `pyproject.toml` is the newest release |
| `test_release_check.py` | `make release-check`, run for real in a repository made for the test |
| `test_makefile.py` | every target has a line of help, and every `make <target>` written in a document or a workflow exists |
| `test_hooks.py` | the tests run before a commit that changes a file they read |
| `test_social.py` | the two images of the social preview fit GitHub, and their page says what the documents say |
| `test_chrome.py` | the browser that draws the images: where it is found and what it is asked; two tests draw a page and are skipped without a browser |
| `test_docs.py`, `test_slug.py` | every relative link of a Markdown file opens a file of the repository, and every link to a heading finds it, with the anchor GitHub writes; the README, this manual and the architecture name the Python of `.python-version` |
| `test_rulesets.py` | the check `main` requires is a job of the workflow, which runs on every pull request; a release tag is never moved or deleted |
| `test_workflows.py` | every action is pinned to a commit, no token writes but the one of a release, every job has a time limit, a release waits for the checks of CI |

### Social preview

The image a link to the repository shows when it is shared. Its source is one page, [social-preview/social-preview.html](./social-preview/social-preview.html), and Chrome draws that page into an image for each theme.

```bash
make social               # dark and light
make social THEME=dark    # one theme
```

- Output: `social-preview/social-preview-dark.png` and `social-preview-light.png`, 2560 × 1280 px (twice the 1280 × 640 px GitHub recommends), under the 1 MB GitHub accepts. `make social` checks both figures, and a test checks them on the committed images.
- The page repeats what the documents say, and the tests keep the two alike: its title and its sentence are those of the top of `README.md`, its rows are lines of the [solution template](#-solution-template), the colours of its three difficulties are those of the badges, and its drawing is a real binary search. Change the document first, then the page, then run `make social`.
- The images are drawn by Chrome, and no check can tell that one is older than the page: run `make social` after every change of the page, and commit the page with its two images.
- The page asks for the fonts of the system. On a Mac they are San Francisco: the committed images are drawn on one. Build both themes on the same machine.
- The image is uploaded by hand, GitHub has no API for it: **Settings > General > Social preview > Edit > Upload an image**. The dark theme is the one in use.

### Editor settings

[.editorconfig](./.editorconfig) tells the editor how each type of file is written, so that a file is right when it is saved and the hooks have nothing to repair:

| Rule | Value |
| --- | --- |
| Encoding and line endings | UTF-8, `LF` |
| End of file | one final newline |
| End of line | no space, except in Markdown, where two spaces are a line break |
| Indentation | a tab in the `Makefile`, two spaces in YAML, JSON and Markdown, four in Python and TOML |
| Line length of the Python code | 88, the `line-length` of Ruff |

VS Code reads the file through the [EditorConfig extension](https://marketplace.visualstudio.com/items?itemName=EditorConfig.EditorConfig); most other editors read it without one.

`.editorconfig`, [.gitattributes](./.gitattributes) and [.gitignore](./.gitignore) are the files of my templates. What differs in this project is little: `.editorconfig` has a `leet-code` section for the line length of the Python code, and `.gitattributes` keeps `tests/` and `social-preview/` out of the language bar of GitHub, next to `tools/`. The rest stays as the templates have it.

## 🔒 Branch and Tag Rules

Two [rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets) of GitHub protect the repository. The files of [.github/rulesets/](./.github/rulesets) are the reference; GitHub holds a copy of each.

| Ruleset | Applies to | What it enforces |
| --- | --- | --- |
| [main.json](./.github/rulesets/main.json) | `main` | a change arrives through a pull request whose **CI** check passed, on a branch up to date with `main`; its commits are [signed](#signed-commits); no force push, no deletion |
| [release-tags.json](./.github/rulesets/release-tags.json) | the tags `v*` | a tag is never moved or deleted, by the owner either |

- `git push` to `main` is refused, for the owner too: a commit made on `main` by mistake moves to a branch with `git switch -c <branch>`.
- **CI** is the last job of [ci.yml](./.github/workflows/ci.yml): it passes when every other job of the run passed, and it is the only required check. The other jobs can be renamed or split freely; `make test` checks that the ruleset and the workflow still name the same job, and that the workflow runs on every pull request.
- **CI** must be reported by GitHub Actions (`integration_id` 15368, in the file, is its application): a status of the same name sent by another tool does not count.
- No approving review is required: the repository has one maintainer, and GitHub does not let the author of a pull request approve it. The checks take the place of the review.
- The owner can merge a pull request before its checks pass (bypass "for pull requests only"): for an emergency, not as a habit.
- A merge commit keeps the commits of the branch, "Squash and merge" makes one of them. "Rebase and merge" is switched off: GitHub cannot sign the commits it rewrites.
- A tag `v*` names one commit for good. One that points to the wrong commit is not moved: a new tag takes the next number. Check `git log -1` before `git tag`.

To change a rule: edit the file, merge it, then send it to GitHub (`gh` and `jq` are needed).

```bash
make rulesets          # update each ruleset on GitHub, or create it
make rulesets-check    # compare what GitHub holds with the files
```

GitHub writes every option of a rule in its copy, the ones a file leaves out too, with their default value. The file therefore lists them all: a line of the comparison is then a real difference.

### Signed commits

`main` only takes signed commits, which GitHub shows as **Verified**. Anyone can write a name and an email in a commit; a signature proves that the commit comes from the holder of a key.

```bash
gpg --list-secret-keys --keyid-format=long      # 1. the key: its id follows the "/" of the line "sec"
git config --global user.signingkey <key-id>    # 2. git signs with this key
git config --global commit.gpgsign true         # 3. every commit is signed, without -S
gpg --armor --export <key-id>                   # 4. the public key, to add on GitHub
git log --format='%h %G? %s' -5                 # 5. check: G is a valid signature, N is none
```

- Steps 1 to 4 are done once per machine; an SSH key can sign as well (`gpg.format ssh`). The public key goes in **Settings > SSH and GPG keys**.
- GitHub signs the commits it makes itself: the merge commit of a pull request, a "Squash and merge", the commits of Dependabot.
- A contributor without a key can still open a pull request: the maintainer signs its commits again on the branch, or merges with the bypass of the owner.

## 🔐 Security Settings

Seven settings of GitHub complete the rulesets. They are kept on GitHub only, not in a file: this table is their reference, and `make github-settings` applies them.

| Setting | What it does | Where, in **Settings** |
| --- | --- | --- |
| Secret scanning | GitHub reads the repository, its history included, and opens an alert for each token or key it recognises | **Advanced Security > Secret Protection** |
| Push protection | a `git push` that carries such a secret is refused; the message gives the commit, the file and the line | **Advanced Security > Secret Protection > Push protection** |
| Dependabot security updates | a pull request as soon as a dependency has a known vulnerability, without waiting for the scheduled run | **Advanced Security > Dependabot security updates** |
| Private vulnerability reporting | the form [SECURITY.md](./SECURITY.md) sends a reporter to: the report stays private until the fix is merged | **Advanced Security > Private vulnerability reporting** |
| Require actions to be pinned to a full-length commit SHA | GitHub refuses a run whose workflow calls an action by tag or by branch | **Actions > General > Actions permissions** |
| Workflow permissions: Read repository contents and packages permissions | the token of a run can only read the repository, unless a job asks for more: `contents: write`, in the job that publishes a release only | **Actions > General > Workflow permissions** |
| Allow GitHub Actions to create and approve pull requests: off | no workflow can open a pull request or approve one | **Actions > General > Workflow permissions** |

- All seven are free for a public repository. The security updates need **Dependabot alerts**, on as well.
- `make github-settings` also writes the description and the topics of the repository, switches the Wiki and Projects off, deletes the branch of a merged pull request, and keeps two ways to merge: a merge commit and a squash.
- The repository stores no secret: the workflows only use the token of their run, which expires when the job ends. A pull request from a fork gets a read-only token, whatever its workflow asks for.
- A refused push never reached GitHub: remove the secret from the file, `git commit --amend --all` when it is in the last commit, then push again. A secret named by an alert is already public: revoke it at its service first, then remove it.

To read them:

```bash
gh api repos/DmytroPalahin/leet-code --jq .security_and_analysis
gh api repos/DmytroPalahin/leet-code/private-vulnerability-reporting
gh api repos/DmytroPalahin/leet-code/actions/permissions
gh api repos/DmytroPalahin/leet-code/actions/permissions/workflow
```

## 📦 Dependencies

- Add or remove packages with `uv add` and `uv remove`; never edit `uv.lock` by hand.
- Commit `pyproject.toml` and `uv.lock` together. CI runs uv in locked mode and fails when they disagree.
- Dependabot proposes updates on the 1st and the 15th of each month, one pull request per group (GitHub Actions, Python packages, hooks), a week after a release at the earliest. Its commits follow the convention below: `👷 build(deps): …`. Merge the pull request when CI is green.
- A security update does not wait for that date: Dependabot opens its pull request as soon as an advisory names a locked package, and the alert closes when the fixed version is on `main` (see [Security Settings](#-security-settings)).
- To update right now, without waiting for Dependabot: `make update`, then `make check`.
- Dependabot proposes no new Python. One comes out each October: move to it in a pull request of its own, once the packages and the tools support it, with `uv python pin <version>`. Then write the new version in the badge of `README.md`, in this manual, in `docs/ARCHITECTURE.md` and in the page of the [social preview](#social-preview), and run `make social`: `make check` fails until the four name it. uv creates `.venv` again with the new Python at the next `uv sync` or `uv run`, and the hooks keep working. `requires-python` and Ruff's `target-version` are a lower bound and do not have to follow: raise the two together, run `uv lock`, and correct what Ruff then reports.

## 💬 Commit Messages

A commit message follows [Conventional Commits](https://www.conventionalcommits.org/), with one emoji in front of the type:

```text
<emoji> <type>(<scope>): <summary>
```

| Emoji | Type | Use it for | Example |
| --- | --- | --- | --- |
| ✨ | `feat` | a new solution, a new tool or setting | `✨ feat(linked_list): add 206 reverse linked list` |
| 🐛 | `fix` | a wrong answer or a bug | `🐛 fix(two_pointers): handle duplicates in 15 3sum` |
| ⚡ | `perf` | a faster or lighter solution, same result | `⚡ perf(arrays_and_hashing): solve 1 two sum in one pass` |
| ♻️ | `refactor` | restructured code, same behaviour | `♻️ refactor(stack): rewrite 150 with match` |
| ✅ | `test` | tests only | `✅ test(binary_search): add edge cases for 704` |
| 📝 | `docs` | README, tracker, changelog, this file | `📝 docs(tracker): add the problems of the week` |
| 🎨 | `style` | formatting, no change of logic | `🎨 style(stack): format the solutions` |
| 👷 | `ci`, `build` | workflows, hooks, tooling, dependencies | `👷 build(deps): bump ruff from 0.17.6 to 0.18.0` |
| 🔧 | `chore` | configuration and housekeeping | `🔧 chore(git): update the .gitignore` |
| 🚀 | `chore(release)` | a release commit | `🚀 chore(release): 0.2.0` |
| ⏪ | `revert` | a revert | `⏪ revert: drop the one-pass 1 two sum` |

- **Emoji**: one per commit, the same emoji for the same type every time. The check does not require it.
- **Scope**: optional. For a solution, the folder of its topic (`stack`, `binary_search`); otherwise the part of the repository (`deps`, `hooks`, `git`, `readme`, `tracker`, `release`).
- **Summary**: imperative and lower case, without a final period. The first line has 100 characters at most, and the line after it is empty.
- **Breaking change**: `!` after the type or the scope, and 💥 after the emoji: `✨💥 feat(layout)!: rename the folders of the topics`.
- One topic per commit: a commit that needs "and" in its summary is two commits.

The messages git writes itself pass as they are: a merge, a revert, `fixup!` and `squash!`.

Three places check the convention with the same tool, `tools/commit_msg.py`: the `commit-msg` hook when a commit is made, `make commits` for the commits a branch adds to `main`, and the Lint job of CI. The commits made before the convention are not rewritten: the check never reads them.

## 📓 Changelog and Releases

[CHANGELOG.md](./CHANGELOG.md) records changes to the repository itself — layout, tooling, conventions. Add a line under `Unreleased` when you change one of those. Solved problems go to the tracker, not to the changelog.

Write the line for someone who did not follow the work: what changed and why, in a sentence or two. The commits keep the details.

The file follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and its form is checked by a hook, by `make changelog` and by a test:

- `## [Unreleased]` first, then one section per release, the newest first: `## [X.Y.Z] - YYYY-MM-DD`
- the changes of a section under `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` or `Security`
- a link reference for each section at the bottom of the file: `[Unreleased]` compares the last tag with `HEAD`, and a version compares its tag with the one before
- the changes made before the first release close the file, grouped by date under `## YYYY-MM-DD`

### Versions

A change is in the repository as soon as it is merged, release or not. A version names a state of the repository itself (layout, tooling, conventions) and dates it. A solved problem changes no version: the [tracker](./TRACKER.md) counts them.

| Number | When | Example |
| --- | --- | --- |
| `MAJOR` | a new layout of the solutions, or a convention that changes every file | the folders of the topics renamed |
| `MINOR` | a new command, check, workflow or convention | the release by tag, the rules of `main` |
| `PATCH` | a fix of the tooling or of a document | a hook that missed a file, a broken link |

### Make a release

A release is a pull request like any other change, then a tag on its merge commit:

1. On a branch `chore/release-X.Y.Z`: in `CHANGELOG.md`, rename `## [Unreleased]` to `## [X.Y.Z] - YYYY-MM-DD`, add a new empty `## [Unreleased]`, and update the links at the bottom.
2. Set `version = "X.Y.Z"` in `pyproject.toml` and run `uv lock`, then commit the three files: `🚀 chore(release): X.Y.Z`.
3. Open the pull request and merge it once CI is green.
4. Tag the merge commit on `main` and push the tag:

   ```bash
   git switch main && git pull
   git log -1                             # the merge commit of the release, and nothing after it
   make release-check VERSION=X.Y.Z       # the version and its notes, committed, on main
   make notes VERSION=X.Y.Z               # what the release will say
   git tag -s vX.Y.Z -m "LeetCode X.Y.Z"
   git push origin vX.Y.Z
   ```

5. The **Release** workflow first runs the jobs of **CI** on the tagged commit. When they pass, it runs `make release-check` again and publishes a GitHub release with the section of the changelog as its notes.

Run `make release-check` before `git tag`: it says whether `pyproject.toml` is at that version, whether `CHANGELOG.md` has its notes, and whether HEAD is a commit of `main`. It reads the two files in the folder, and a tag names HEAD, so it first refuses when one of them has a change that is not committed. A tag on the wrong commit stays, and the fix gets the next patch version. The same holds when a check of the release run fails: nothing is published, and the next version carries the fix.

## 🩹 Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| `make release-check` answers `✗ pyproject.toml or CHANGELOG.md has changes that are not committed` | The target reads the two files in the folder, and a tag names HEAD. Commit them on the branch of the release, merge it, then run the target again on `main`. |
| The **Links** workflow fails on a page that opens in a browser | The site refuses automated clients. Add its address to `exclude` in `.lychee.toml`, with a comment that says why. |
| `git push` answers `GH013: Repository rule violations found for refs/heads/main` | `main` takes no direct push. Move the commit to a branch: `git switch -c <type>/<what>`, push it and open a pull request; then `git switch main && git reset --hard origin/main`. |
| A pull request says **Commits must have verified signatures** | A commit of the branch is not signed. Set up the key ([Signed commits](#signed-commits)), then sign the commits of the branch again: `git rebase --exec 'git commit --amend --no-edit -S' origin/main` and `git push --force-with-lease`. |
| A pull request says **This branch is out-of-date with the base branch** | `main` moved since the branch started. `git fetch origin && git rebase origin/main`, then `git push --force-with-lease`; or the **Update branch** button of the pull request. |
| `make rulesets-check` prints lines that start with `<` or `>` | GitHub (`<`) and the file (`>`) differ. When the file is right: `make rulesets`. When the rule was changed on GitHub: write it in the file, in a pull request. |
| `make social` answers `error: Chrome or Chromium is needed` | No browser was found. Install Chrome or Chromium, or name the binary: `CHROME=/path/to/chrome make social`. |
| `make: command not found` | `make` is not installed. Use the commands without it from the [Command Reference](#-command-reference). |
| The commit stops with `does not follow Conventional Commits` | The message misses the form `<emoji> <type>(<scope>): <summary>`, see [Commit Messages](#-commit-messages). Your text is kept in `.git/COMMIT_EDITMSG`: `git commit -e -F .git/COMMIT_EDITMSG` opens it again. |
| CI fails on **Commit messages of the branch** | A commit of the branch has a message outside the convention, made with `--no-verify` or before the hook was installed. Reword it (`git commit --amend` for the last one, `git rebase -i origin/main` for an older one) and push again with `--force-with-lease`. |
| The first commit after `make setup` takes minutes | pre-commit is building the environments of the hooks, and downloads Node and Go when the machine has none. It happens once. |
| The commit stops with `files were modified by this hook` | A hook fixed something for you. Run `git add -u` and commit again. |
| CI or `uv sync --locked` says the lock file needs to be updated | `pyproject.toml` changed without `uv.lock`. Run `uv lock` and commit both files. |
| `ruff check` reports `F401 imported but unused` and does not fix it | By design, see [Automation](#-automation). Delete the import by hand. |
| The editor indents a file differently from the rest of the repository | It does not read `.editorconfig`. In VS Code, install the EditorConfig extension, see [Editor settings](#editor-settings). |
| The editor shows Ruff warnings that `make lint` does not | The editor is using its own Ruff settings instead of `pyproject.toml`. The terminal, the hooks and CI are the reference. |
| `pytest` stops on a warning of a package this project did not write | Every warning is an error. Add one `ignore::<Warning>:<package>.*` line to `filterwarnings` in `pyproject.toml`, with a comment that says why. |
| `uv` warns `Failed to uninstall package ... due to missing RECORD file` | Files inside `.venv` were changed or copied by something other than uv, so old package versions are left behind. [Rebuild the environment](#rebuilding-the-environment). |
| `ModuleNotFoundError` for `leet_code` or for an installed package | The environment is out of date or damaged. Run `uv sync`; if that does not help, [rebuild the environment](#rebuilding-the-environment). |

### Rebuilding the environment

`.venv/` holds nothing of yours: uv recreates it from `uv.lock`, with exactly the same versions. When it misbehaves, delete it and create it again, from the repository folder:

```bash
rm -rf .venv   # 1. delete the environment
uv sync        # 2. create it again from uv.lock (or: make setup)
```

The environment does not have to live in the repository. To keep it in any other folder, create it there and leave a link named `.venv` in the repository; uv, the git hooks and every `make` target follow the link:

```bash
rm -rf .venv                     # 1. delete the environment in the repository
uv venv ~/.venvs/leet-code       # 2. create a new one in the folder you want
ln -s ~/.venvs/leet-code .venv   # 3. leave a link to it in the repository
uv sync                          # 4. install the dependencies into it
```

If the editor loses the interpreter after a rebuild, select `.venv/bin/python` again.
