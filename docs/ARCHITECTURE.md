# 🧱 Architecture

How the repository is built, and why it is built this way. [CONTRIBUTING.md](../CONTRIBUTING.md) is the manual: the commands, the conventions, the rules of the repository, the settings of GitHub.

**Contents:** [Goals and non-goals](#-goals-and-non-goals) · [Repository layout](#-repository-layout) · [A solution file](#-a-solution-file) · [The tools](#-the-tools) · [Quality gates](#-quality-gates) · [CI/CD](#-cicd) · [Versioning and releases](#-versioning-and-releases) · [Design decisions](#-design-decisions)

## 🎯 Goals and non-goals

### Goals

- **One problem, one file.** The statement, the solution and its tests sit in the same file, which runs on its own: nothing has to be opened next to it to read, run or check a solution.
- **A solution that stays right.** Every solution carries its tests, and one command runs them all. A change of a helper, of Python or of a dependency that breaks an old solution is seen at the next commit.
- **A map of the progress.** One folder per topic of the roadmap, a file name that gives the number, the difficulty and the title, and a tracker that lists what is solved.
- **Nothing to install by hand.** uv downloads Python 3.14, the version of `.python-version`, and every tool at the versions of `uv.lock`: the same ones on every machine and in CI.
- **The same standard as a product repository.** Typed and tested tooling, pinned dependencies, a protected `main`, checks before a commit and before a merge.

### Non-goals

- **No package to publish.** The project is installed in its own environment only, so that a helper can be imported. A release names a state of the repository, with its notes, and delivers nothing.
- **No framework around the solutions.** A solution imports the standard library and, when several problems need it, a small helper. No base class, no runner, no fixture file.
- **No pytest style inside the solutions.** Their tests are `unittest` classes on purpose: `python <file>` runs them, without pytest and without the project.
- **No solutions from other people.** The repository is a record of my own practice: a correction is welcome, a new solution is not.

## 📁 Repository layout

```text
leet-code/
├── src/leet_code/              # the solutions: one folder per topic, one file per problem
├── tools/                      # the tooling of the repository, a package imported from its root
│   ├── __init__.py             # the root of the repository, its address, the version of the project
│   ├── commit_msg.py           # the convention of the commit messages
│   ├── changelog.py            # the form of CHANGELOG.md, and the notes of a release
│   ├── social.py               # the social preview: one page, one image per theme
│   ├── chrome.py               # the browser that draws it
│   └── slug.py                 # the anchor GitHub gives a heading
├── tests/                      # the tests of the repository itself: the tools and the files no run checks
├── social-preview/             # the page of the social preview and its two images
├── notebooks/                  # scratch notebooks for experiments
├── roadmap/                    # roadmap screenshots, one per topic
├── docs/ARCHITECTURE.md        # this document
├── .github/
│   ├── workflows/              # ci.yml, release.yml, links.yml
│   ├── rulesets/               # the rules of main and of the release tags, as GitHub holds them
│   ├── ISSUE_TEMPLATE/         # the forms of a new issue
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── CODEOWNERS
│   ├── actionlint.yaml         # one exception of actionlint, with its reason
│   └── dependabot.yml          # the updates of the actions, the packages and the hooks
├── .pre-commit-config.yaml     # the hooks of a commit and of its message
├── .markdownlint-cli2.yaml     # the rules of the Markdown files
├── .lychee.toml                # the settings of the link check
├── .editorconfig, .gitattributes, .gitignore
├── Makefile                    # one name for each command, on a machine and in CI
├── pyproject.toml              # the project, and the rules of Ruff, ty, pytest and coverage
├── uv.lock                     # every package, at its exact version
├── .python-version             # the Python of the environment: Python 3.14
└── README.md, TRACKER.md, CONTRIBUTING.md, CHANGELOG.md, SECURITY.md, CODE_OF_CONDUCT.md, LICENSE
```

Three kinds of Python live here, and each one has its own rules in `pyproject.toml`:

| Code | Where | Rules |
| --- | --- | --- |
| Solutions | `src/leet_code/` | the rules of Ruff, less the ones a puzzle cannot follow: a name given by LeetCode, a magic value, an `assert` of `unittest` |
| Tooling | `tools/` | every rule, with no exception: typed, no `print`, covered by tests |
| Tests of the repository | `tests/` | every rule, less the ones a test cannot follow: `assert`, a value written in an assertion |

## 🧩 A solution file

```text
src/leet_code/<topic>/<id>-<difficulty>-<kebab-case-title>.py
```

A file has four parts, always in this order: the statement as a comment, the `Solution` class with the time and space cost of each method, the `TestSolution` class, and the `unittest.main()` guard. The [template](../CONTRIBUTING.md#-solution-template) shows them.

A file is run in two ways, and both run the same tests:

| Command | Who runs the tests | What it needs |
| --- | --- | --- |
| `python <file>` (`make run FILE=<file>`) | `unittest.main()`, at the end of the file | Python alone |
| `pytest` (`make test`) | pytest, which collects the `unittest` classes of every file | the environment of the project |

Three lines of `[tool.pytest]` make the second one possible:

- `testpaths = ["src", "tests"]` and `python_files = ["*.py"]`: every file under `src/` is a test module, whatever its name.
- `--import-mode=importlib`: pytest imports a file by its path. `1-easy-two-sum.py` starts with a digit and holds hyphens, so it is no module name and could not be imported the usual way. Nothing imports a solution; it only has to be run.
- `pythonpath = ["."]`: the tests of `tests/` import `tools` from the root of the repository.

`uv sync` installs the project itself in editable mode, with `uv_build`. This is what lets a solution write `from leet_code.common.linked_list import ListNode` once several problems share a helper.

Coverage is measured on `src/` and `tools/`, with branches, and only on request (`make coverage`): a debugger started on a test in the editor then stops at its breakpoints.

## 🧰 The tools

| Module | What it does | Who calls it |
| --- | --- | --- |
| `tools.commit_msg` | reads one commit message, or the messages of a range of commits, against the convention | the `commit-msg` hook; `make commits`; the Lint job of CI |
| `tools.changelog` | `check` reads the form of `CHANGELOG.md`; `notes <version>` prints the section of a version | the `changelog` hook; `make changelog`; `make notes` and `make release-check`; the Release workflow |
| `tools.social`, `tools.chrome` | has Chrome draw `social-preview/social-preview.html` into one image per theme, and checks the size and the weight GitHub accepts | `make social` |
| `tools.slug` | the anchor GitHub gives a heading | `tests/test_docs.py`, which follows every link of the documents |
| `tools` | the root of the repository, its address on GitHub, the version of `pyproject.toml` | the other modules; `make release-check` |

- The tools write with `sys.stdout.write` and `sys.stderr.write`: the rule of Ruff that forbids `print` has no exception for them.
- `tools` and `tools.changelog` import the standard library only. The job that publishes a release runs them with the Python of the runner and installs nothing; a test reads their imports.
- A tool returns a list of problems, and its `main` prints them: the tests call the function, and the hook, the Makefile and CI call the module.

### The social preview

The card a shared link shows is drawn from one page, `social-preview/social-preview.html`: the dark theme is the page as it opens, the light one the page opened with `#light`. The page repeats what the documents say (the title and the sentence of `README.md`, lines of the solution template, the colours of the badges), and `tests/test_social.py` compares them: the card cannot say something the repository no longer says. Chrome draws the images, so no test builds them; the tests read the committed files. [CONTRIBUTING.md](../CONTRIBUTING.md#social-preview) says how to build and upload them.

## 🚦 Quality gates

| Gate | What it stops |
| --- | --- |
| The file hooks of pre-commit | a file that is not YAML, TOML or JSON; a conflict marker; a file over 1 MB; a private key; a missing final newline, a `CRLF`, a space at the end of a line |
| Ruff, ty | style, likely bugs, a signature without types, a forgotten `breakpoint()`; the rules are in `pyproject.toml` |
| pytest | a solution that no longer passes its tests; a tool; a link between the documents; the workflows, the rulesets, the hooks and the `Makefile`, read as files |
| markdownlint | a Markdown file that does not follow the rules of `.markdownlint-cli2.yaml` |
| check-jsonschema, actionlint with shellcheck, zizmor | a workflow or a `dependabot.yml` GitHub would refuse; a mistake in an expression or in the shell of a step; a security weakness of a workflow |
| `tools.changelog check` | a heading of `CHANGELOG.md` a release could not read, a version out of its order, a group with another name, a missing link reference |
| `tools.commit_msg` | a commit message that does not follow the convention, on the machine and for every commit of a pull request |
| `make release-check` | a tag that names another version than `pyproject.toml`, has no notes, or is not on `main` |
| lychee | a link of a Markdown file that no longer opens |

The tests of `tests/` read what no run checks: that every action is pinned to a commit, that the check the ruleset of `main` requires is a job of the workflow, that a tag `v*` cannot be moved, that the job that publishes installs nothing, that the tests start before a commit that changes a file they read, that every `make <target>` written in a document exists.

The same gates stand in three places, each one a net under the one before: the hooks before a commit, `make check` before a push, CI before a merge. They are the same commands: CI calls `make lint`, `make commits` and `make coverage`, and a test compares the workflow with the `Makefile`.

## 🚀 CI/CD

| Workflow | Runs | Jobs |
| --- | --- | --- |
| [ci.yml](../.github/workflows/ci.yml) | on every pull request and on `main`; called by `release.yml` | **Lint** (every hook on every file, the commit messages), **Test** (pytest with coverage, its table in the summary of the run), then **CI**, which passes when both passed |
| [release.yml](../.github/workflows/release.yml) | on a version tag `vX.Y.Z` | **Checks** (the jobs of `ci.yml`, on the tagged commit), then **Publish the release** (`make release-check`, the notes of the version, the release created with `gh`) |
| [links.yml](../.github/workflows/links.yml) | on a pull request that changes Markdown, and every Monday | lychee on every link of the Markdown files |

```text
push / PR to main  ->  Lint + Test  ->  CI          the one check main requires
git tag vX.Y.Z     ->  the same checks  ->  version and notes  ->  GitHub release
PR, every Monday   ->  links of the Markdown files (lychee)
```

- Every action is pinned to a commit, and a workflow gives its token no right by default. One job asks to write: the one that creates a release.
- Nothing is built and nothing is deployed: merging into `main` is the publication. A tag then names that state.
- The ruleset of `main` requires the **CI** job, signed commits and a pull request, and a second ruleset keeps a tag `v*` on its commit: [Branch and Tag Rules](../CONTRIBUTING.md#-branch-and-tag-rules).
- Dependabot opens grouped pull requests for the actions, the Python packages and the hooks on the 1st and the 15th of each month, a week after a release at the earliest, and a security update as soon as an advisory is published.

## 🔖 Versioning and releases

- The version is the one of `pyproject.toml`, three numbers `X.Y.Z` as [Semantic Versioning](https://semver.org/spec/v2.0.0.html) writes them. It counts the changes of the repository itself: layout, tooling, conventions. A solved problem is no release.
- `CHANGELOG.md` follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The changes made before the first release close the file, grouped by date.
- A release is a pull request (`🚀 chore(release): X.Y.Z`: the section of the changelog, the version, `uv.lock`), then a signed tag `vX.Y.Z` on its merge commit. The tag starts the Release workflow.
- A tag is never moved or deleted. `make release-check` says before the tag whether it can be pushed, and the workflow asks again before it publishes: a mistake costs a version number, not a wrong release.

[Make a release](../CONTRIBUTING.md#make-a-release) gives every step.

## 🧭 Design decisions

| Decision | Why |
| --- | --- |
| The tests of a solution are in its file, as `unittest` classes | A solution is read, run and checked as one thing, and `python <file>` is enough to do it. pytest collects the same classes, so nothing is written twice. |
| The file name carries the number, the difficulty and the title | A folder sorts and reads without opening a file. The price is a name Python cannot import, paid once with `--import-mode=importlib`. |
| LeetCode's `camelCase` names become `snake_case` | The solutions follow the naming of Python; the rule of Ruff stays on for my own names and is off for the ones a problem gives. |
| Ruff, ty, pytest, zizmor and actionlint are local hooks started with `uv run` | They run at the versions of `uv.lock`, the same as in the editor and in CI, and a commit stops when the lock file is out of date. |
| `.python-version`, `requires-python` and Ruff's `target-version` name the same Python | It is a Python that still receives bug fixes, the same one on every machine and in CI. ty and Ruff check the code against the version that runs the tests: no older Python is promised that no test runs on. The bound of my template is 3.12: this project raises it. |
| CI calls the targets of the `Makefile` | A check written twice drifts: `make check` on a machine is what CI runs. |
| One job, `CI`, is the only required check | The other jobs can be renamed, split or added without a change of the ruleset. |
| The rulesets are files, compared with GitHub by `make rulesets-check` | A rule of `main` can be read, reviewed and applied again; a change made on GitHub by hand is seen. |
| The job that publishes a release installs nothing | It is the only one whose token can write: no package and no third-party action runs next to that token. |
| The tools write with `sys.stdout.write` | `print` stays forbidden in the tooling without an exception in `pyproject.toml`. |
| Commit messages are `<emoji> <type>(<scope>): <summary>`, checked by a tool of the repository | The history reads at a glance and by type; the check needs no dependency and runs where the commit is made and in CI. |
| The history before the convention is not rewritten | A published commit keeps its hash. `make commits` reads the commits a branch adds to `main`, never the old ones. |
| `.gitignore`, `.gitattributes`, `.editorconfig` and the rules of `pyproject.toml` are my templates | The same rules in every repository of mine; what differs here is a few lines, each one named in [CONTRIBUTING.md](../CONTRIBUTING.md#editor-settings). |
