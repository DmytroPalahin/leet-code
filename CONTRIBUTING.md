# 🤝 Contributing

This is a personal learning repository: I solve the problems myself, so pull requests that add solutions to new problems are out of scope.

Everything else is welcome:

- 🐛 a bug or a missed edge case in an existing solution
- ✅ better test cases
- 💡 a cleaner or faster approach — open an issue to discuss it
- 📝 typos, broken links, tooling improvements

The rest of this document is the manual of the repository. It doubles as my own checklist.

**Contents:** [Quick Start](#-quick-start) · [Command Reference](#-command-reference) · [Adding a Problem](#-adding-a-problem) · [Layout and Naming](#-layout-and-naming) · [Solution Template](#-solution-template) · [Testing Guidelines](#-testing-guidelines) · [Automation](#-automation) · [Dependencies](#-dependencies) · [Commit Messages](#-commit-messages) · [Changelog](#-changelog) · [Troubleshooting](#-troubleshooting)

## 🚀 Quick Start

You need two programs:

- [git](https://git-scm.com/downloads)
- [uv](https://docs.astral.sh/uv/getting-started/installation/) — it downloads the right Python (3.12) and every tool the project uses, so nothing else has to be installed by hand

`make` is optional. It is preinstalled on macOS and Linux and only gives shorter names to the `uv` commands. Every `make` target has a `uv` equivalent, so on Windows, or when you simply prefer it, use the second list.

### With make

```bash
# 1. get the code
git clone https://github.com/DmytroPalahin/leet-code.git
cd leet-code

# 2. create the environment and install the git hooks
make install

# 3. make sure everything works: formatting, linter, types, hooks, tests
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

# 3. make sure everything works: formatting, linter, types, hooks, tests
uv run ruff format --check
uv run ruff check
uv run ty check
uv run pre-commit run --all-files
uv run pytest

# 4. run one solution together with its tests
uv run python src/leet_code/arrays_and_hashing/1-easy-two-sum.py

# 5. after you change something: fix what can be fixed automatically, then check again
uv run ruff check --fix
uv run ruff format
uv run pytest
```

There is no environment to activate: `uv run <command>` runs the command inside the project environment (`.venv/`) and first makes sure that environment matches `uv.lock`.

## 🧰 Command Reference

Run `make help` to print the list of targets.

### The same task with make and with uv

| Task | make | uv |
| --- | --- | --- |
| Create or refresh the environment, install the git hooks | `make install` | `uv sync`<br>`uv run pre-commit install` |
| Upgrade every locked dependency | `make update` | `uv lock --upgrade`<br>`uv sync` |
| Format the code | `make format` | `uv run ruff format` |
| Auto-fix lint issues, then format | `make fix` | `uv run ruff check --fix`<br>`uv run ruff format` |
| Check formatting, lint rules and types, change nothing | `make lint` | `uv run ruff format --check`<br>`uv run ruff check`<br>`uv run ty check` |
| Run every pre-commit hook on every file | `make hooks` | `uv run pre-commit run --all-files` |
| Run all tests | `make test` | `uv run pytest` |
| Run the tests of one topic or one file | `make test ARGS=src/leet_code/stack` | `uv run pytest src/leet_code/stack` |
| Run the tests with the coverage table, and write the HTML report to `htmlcov/` | `make cov` | `uv run pytest --cov --cov-report=term --cov-report=html` |
| Run one solution together with its tests | `make run FILE=<path>` | `uv run python <path>` |
| Run everything CI runs | `make check` | the `lint`, `hooks` and `test` commands, one after another |

### Only with make

| Command | What it does |
| --- | --- |
| `make help` | Lists every target with a one-line description. |
| `make clean` | Deletes the caches and the coverage data: `.pytest_cache`, `.ruff_cache`, `.coverage`, `htmlcov`, `__pycache__`. |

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
| `uv run <command>` | Runs any command in the project environment: `uv run python`, `uv run jupyter lab`, `uv run pre-commit run ruff-check --all-files`. |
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
- **Cover more than the LeetCode examples:** empty or single-element input, duplicates, negative numbers, the boundaries from the constraints, and every branch of the solution. The coverage table of `make cov` lists the lines no test reaches.
- **Do not assert an order the problem does not promise.** When "any order" is accepted, compare with `assertCountEqual` or sort both sides first.
- **Test the error path** with `assertRaises` when the solution raises.
- **Several implementations, one table:** when a file keeps a brute-force and an optimal version, loop over both with the same cases.
- **No code at module level** besides imports and constants: prints and demo calls run on import, so they also run under pytest.

pytest collects the `unittest` classes from every file under `src/`, so there is no separate `tests/` folder.

## 🤖 Automation

The same checks run in three places, each one a safety net for the previous.

| When | What runs | Configured in |
| --- | --- | --- |
| Before every commit, on the staged files | the pre-commit hooks | [.pre-commit-config.yaml](./.pre-commit-config.yaml) |
| On every push to `main` and every pull request | CI: the **Lint** job (`make lint`, `make hooks`) and the **Test** job (`make cov`, plus the coverage table in the run summary) | [.github/workflows/ci.yml](./.github/workflows/ci.yml) |
| Every Monday | Dependabot opens pull requests with updates: Python packages, GitHub Actions, hook versions | [.github/dependabot.yml](./.github/dependabot.yml) |

### The pre-commit hooks

| Hook | What it does |
| --- | --- |
| `trailing-whitespace`, `end-of-file-fixer` | Remove spaces at the end of lines and make every file end with one newline. |
| `check-merge-conflict`, `check-case-conflict` | Stop a commit that contains conflict markers or two file names that differ only by letter case. |
| `check-toml`, `check-yaml` | Stop a commit with a broken TOML or YAML file. |
| `check-added-large-files` | Stops a commit that adds a file larger than 500 KB. |
| `debug-statements` | Stops a commit with a forgotten `breakpoint()` or debugger import. |
| `detect-private-key` | Stops a commit that contains a private key. |
| `check-github-workflows`, `check-dependabot` | Validate the files in `.github/` against the official schemas. |
| `ruff-check`, `ruff-format` | Lint with auto-fix and format the Python files and notebooks. |
| `uv-lock` | Keeps `uv.lock` in step with `pyproject.toml`. |

Ruff and uv run from the project environment, so a commit, `make`, and CI all use the one version pinned in `uv.lock`.

Good to know:

- When a hook fails or changes a file, the commit is not created. Look at the output, stage the changed files again and repeat the commit.
- A plain `uv run ruff check` only reports, as `make lint` and CI do. `--fix` applies the safe fixes: `make fix` and the hook pass it.
- `uv run ty check` checks the types with the rules of `pyproject.toml`; the editor reads the same table.
- Every warning raised during the tests is an error (`filterwarnings` in `pyproject.toml`). A warning of a third-party package is silenced there by name, one line each.
- Unused imports are reported but never removed automatically (`unfixable = ["F401"]`); delete them by hand.
- To skip one hook once: `SKIP=ruff-check git commit -m "..."`. To skip all of them: `git commit --no-verify`. CI still runs them.
- The actions in the workflow are pinned to a full commit hash, with the version in a comment. Dependabot updates both.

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

`.editorconfig`, [.gitattributes](./.gitattributes) and [.gitignore](./.gitignore) are the files of my templates. What differs in this project goes into a `leet-code` section, which only `.editorconfig` needs today; the general part stays as the template has it.

## 📦 Dependencies

- Add or remove packages with `uv add` and `uv remove`; never edit `uv.lock` by hand.
- Commit `pyproject.toml` and `uv.lock` together. CI installs with `uv sync --locked` and fails when they disagree.
- Dependabot proposes updates once a week, one pull request per group (Python packages, actions, hooks), a week after a release at the earliest. Merge it when CI is green.
- To update right now, without waiting for Dependabot: `make update`, then `make check`.

## 💬 Commit Messages

A commit subject starts with one emoji for the type of the change, followed by a short imperative summary.

| Emoji | Type | Use it for | Example |
| --- | --- | --- | --- |
| ✨ | feat | a new solution | `✨ add 206 reverse linked list` |
| 🐛 | fix | a wrong answer or a bug | `🐛 handle duplicates in 15 3sum` |
| ⚡ | perf | a faster or lighter solution, same result | `⚡ solve 1 two sum in one pass` |
| ♻️ | refactor | restructured code, same behaviour | `♻️ rewrite 150 with match` |
| ✅ | test | tests only | `✅ add edge cases for 704` |
| 📝 | docs | README, tracker, changelog, this file | `📝 update tracker` |
| 🎨 | style | formatting, no change of logic | `🎨 format stack solutions` |
| 👷 | ci, build | workflows, tooling, dependencies | `👷 add dependabot` |
| 🔧 | chore | configuration and housekeeping | `🔧 tune ruff rules` |
| 🚀 | release | a release commit | `🚀 release 0.1.0` |

One emoji per commit, the same emoji for the same type every time.

## 📓 Changelog

[CHANGELOG.md](./CHANGELOG.md) records changes to the repository itself — layout, tooling, conventions. Add a line under `Unreleased` when you change one of those. Solved problems go to the tracker, not to the changelog.

To make a release:

1. Move the `Unreleased` entries into a new section `## [X.Y.Z] - YYYY-MM-DD` and add its link at the bottom of the file.
2. Set the same `version` in `pyproject.toml` and run `uv lock`.
3. Commit as `🚀 release X.Y.Z`, tag the commit `vX.Y.Z` and push both.
4. Publish a GitHub release for the tag with the notes of that section.

## 🩹 Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| `make: command not found` | `make` is not installed. Use the `uv` commands from the [Command Reference](#-command-reference). |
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
uv sync        # 2. create it again from uv.lock (or: make install)
```

The environment does not have to live in the repository. To keep it in any other folder, create it there and leave a link named `.venv` in the repository; uv, the git hooks and every `make` target follow the link:

```bash
rm -rf .venv                     # 1. delete the environment in the repository
uv venv ~/.venvs/leet-code       # 2. create a new one in the folder you want
ln -s ~/.venvs/leet-code .venv   # 3. leave a link to it in the repository
uv sync                          # 4. install the dependencies into it
```

If the editor loses the interpreter after a rebuild, select `.venv/bin/python` again.
