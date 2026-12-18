<div align="center">

# 🧠 LeetCode

My Python solutions to [LeetCode](https://leetcode.com/) problems, organized by topic.
One file per problem: the statement, the solution and its unit tests.

[![CI](https://github.com/DmytroPalahin/leet-code/actions/workflows/ci.yml/badge.svg)](https://github.com/DmytroPalahin/leet-code/actions/workflows/ci.yml)
[![Python 3.12](https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)
[![pre-commit](https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white)](./.pre-commit-config.yaml)
[![Dependabot](https://img.shields.io/badge/dependabot-enabled-025E8C?logo=dependabot&logoColor=white)](./.github/dependabot.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)

[![Solved](https://img.shields.io/badge/solved-24%20%2F%20150-brightgreen)](./TRACKER.md)
[![Easy](https://img.shields.io/badge/easy-6-00B8A3)](./TRACKER.md)
[![Medium](https://img.shields.io/badge/medium-16-FFC01E)](./TRACKER.md)
[![Hard](https://img.shields.io/badge/hard-2-FF375F)](./TRACKER.md)
[![Last commit](https://img.shields.io/github/last-commit/DmytroPalahin/leet-code)](https://github.com/DmytroPalahin/leet-code/commits/main)

</div>

<!--
## 📈 Progress

**24 / 150** problems solved — every one of them is listed with links in the [📊 Tracker](./TRACKER.md).

```mermaid
flowchart TD
    AH["Arrays & Hashing"]:::done ==> TP["Two Pointers"]:::done
    AH ==> ST["Stack"]:::done
    TP ==> BS["Binary Search"]:::wip
    TP ==> SW["Sliding Window"]
    TP ==> LL["Linked List"]
    BS ==> TR["Trees"]
    LL ==> TR
    TR ==> TRI["Tries"]
    TR ==> HP["Heap / Priority Queue"]
    TR ==> BT["Backtracking"]
    HP ==> IN["Intervals"]
    HP ==> GR["Greedy"]
    HP ==> AG["Advanced Graphs"]
    BT ==> G["Graphs"]
    BT ==> DP1["1-D DP"]
    G ==> AG
    G ==> DP2["2-D DP"]
    G ==> MG["Math & Geometry"]
    DP1 ==> DP2
    DP1 ==> BM["Bit Manipulation"]
    BM ==> MG

    classDef done fill:#2ea043,stroke:#238636,color:#ffffff
    classDef wip fill:#d29922,stroke:#9e6a03,color:#ffffff
```

🟩 completed · 🟨 in progress · ⬜ not started
-->

Every solved problem is listed with links in the [📊 Tracker](./TRACKER.md).

## 🚀 Getting Started

You need [git](https://git-scm.com/downloads) and [uv](https://docs.astral.sh/uv/getting-started/installation/). uv downloads the right Python and every tool the project uses.

```bash
git clone https://github.com/DmytroPalahin/leet-code.git
cd leet-code
make setup
```

Without `make`: `uv sync`, then `uv run pre-commit install`.

## 📚 Usage

Every task has a short `make` target and a command without it.

| Task | make | Without make |
| --- | --- | --- |
| Run one solution with its tests | `make run FILE=<path>` | `uv run python <path>` |
| Run all tests | `make test` | `uv run pytest` |
| Run the tests with the coverage report | `make coverage` | `uv run pytest --cov` |
| Run the tests of one topic | `make test ARGS=src/leet_code/stack` | `uv run pytest src/leet_code/stack` |
| Auto-fix lint issues and format | `make fix` | `uv run ruff check --fix`<br>`uv run ruff format` |
| Run every hook on every file, except the tests | `make lint` | `SKIP=pytest uv run pre-commit run --all-files` |
| Check the commit messages of the branch | `make commits` | `uv run python -m tools.commit_msg --range origin/main..HEAD` |
| Run everything CI runs | `make check` | see [CONTRIBUTING.md](./CONTRIBUTING.md#-command-reference) |

`make help` lists every target. The full command reference, with a [first run, step by step](./CONTRIBUTING.md#first-run-step-by-step) and what each command prints, is in [CONTRIBUTING.md](./CONTRIBUTING.md).

## 🗂️ Repository Layout

```text
leet-code/
├── src/leet_code/                # solutions, one folder per topic
│   ├── arrays_and_hashing/
│   ├── two_pointers/
│   ├── stack/
│   ├── binary_search/
│   └── ...
├── tools/                        # the tooling: commit messages, changelog, social preview
├── tests/                        # the tests of the repository itself, not of the solutions
├── notebooks/                    # scratch notebooks for experiments
├── docs/ARCHITECTURE.md          # how the repository is built, and why
├── roadmap/                      # roadmap screenshots, one per topic
├── social-preview/               # the image a shared link to the repository shows, and its source
├── .github/
│   ├── workflows/
│   │   ├── ci.yml                # the hooks, the commit messages and the tests, on every push
│   │   ├── release.yml           # a tag vX.Y.Z publishes a release, with its notes
│   │   └── links.yml             # every link of the Markdown files, once a week
│   ├── ISSUE_TEMPLATE/           # the forms of a new issue
│   ├── PULL_REQUEST_TEMPLATE.md  # the description a pull request starts from
│   ├── CODEOWNERS                # who is asked for a review
│   ├── rulesets/                 # the rules of main and of the release tags, as GitHub holds them
│   └── dependabot.yml            # dependency updates, twice a month
├── .pre-commit-config.yaml       # checks that run before every commit
├── .markdownlint-cli2.yaml       # rules of the Markdown files
├── .lychee.toml                  # settings of the link check
├── .editorconfig                 # how the editor writes each type of file
├── .gitattributes                # line endings, binary files, diff settings
├── .gitignore                    # what git leaves out of the repository
├── Makefile                      # short names for the everyday commands
├── pyproject.toml                # uv project, Ruff, ty, pytest and coverage config
├── uv.lock                       # exact versions of every dependency
├── TRACKER.md                    # solved problems with links
├── CONTRIBUTING.md               # commands, conventions, solution template
├── CODE_OF_CONDUCT.md            # what is expected of everyone who takes part
├── SECURITY.md                   # how to report a weakness privately
└── CHANGELOG.md                  # changes to layout and tooling
```

## 🧩 Conventions

- **File name:** `<id>-<difficulty>-<kebab-case-title>.py`, for example `875-medium-koko-eating-bananas.py`.
- **Folder:** the topic in `snake_case`, for example `binary_search/`.
- **File anatomy:** problem statement as a comment → `Solution` class → `TestSolution` test class → `unittest.main()` guard.
- **Naming:** LeetCode's `camelCase` method names are rewritten in `snake_case`.
- **Tests:** a table of cases with one `subTest` per case, covering the LeetCode examples and the edge cases.
- **Commits:** `<emoji> <type>(<scope>): <summary>`, for example `✨ feat(stack): add 155 min stack`.

The full template and the testing guidelines are in [CONTRIBUTING.md](./CONTRIBUTING.md).

## 🛠️ Tooling

| Tool | Role |
| --- | --- |
| [uv](https://docs.astral.sh/uv/) | Python version, virtual environment, dependencies, lock file |
| [Ruff](https://docs.astral.sh/ruff/) | Linter and formatter |
| [ty](https://docs.astral.sh/ty/) | Type checker |
| [pytest](https://docs.pytest.org/) | Test runner, with coverage on request (collects the `unittest` classes inside each solution) |
| [pre-commit](https://pre-commit.com/) | Runs the file checks, Ruff, ty, the tests, markdownlint, actionlint and zizmor before every commit, and checks its message |
| [GitHub Actions](./.github/workflows/) | Runs the hooks on every file, the check of the commit messages and the tests on every push and pull request; publishes a release from a version tag; checks the links once a week |
| [Dependabot](./.github/dependabot.yml) | Opens pull requests twice a month that update the actions, the packages and the hooks |
| [make](./Makefile) | Short names for the everyday commands |

## 🚀 CI/CD

GitHub Actions runs the same commands as a contributor: [ci.yml](./.github/workflows/ci.yml) runs every hook on every file, checks the commit messages and runs the tests, on every pull request and on `main`; [release.yml](./.github/workflows/release.yml) publishes a release for every version tag, once the same checks passed on the tagged commit; [links.yml](./.github/workflows/links.yml) requests every link of the Markdown files.

```text
push / PR to main  ->  Lint + Test  ->  CI          the one check main requires
git tag vX.Y.Z     ->  the same checks  ->  version and notes  ->  GitHub release
PR, every Monday   ->  links of the Markdown files (lychee)
```

| Check | Tool | Result |
| --- | --- | :---: |
| Every solution passes its tests; the coverage of `src/` and `tools/` is printed in the summary of the run | pytest | ❌ fails the run |
| Lint, formatting and types of the Python code | Ruff, ty | ❌ fails the run |
| File hooks: YAML, TOML and JSON syntax, conflict markers, large files, private keys, end of file, line endings and trailing spaces, Markdown, the form of the changelog | [pre-commit](./.pre-commit-config.yaml) | ❌ fails the run |
| The messages of the commits of a pull request | [commit_msg.py](./tools/commit_msg.py) | ❌ fails the run |
| The workflows themselves: schema, syntax, expressions, shell of the steps, security rules | check-jsonschema, [actionlint](https://github.com/rhysd/actionlint), [zizmor](https://docs.zizmor.sh/) | ❌ fails the run |
| The rulesets, the workflows, the hooks, the `Makefile` and the links between the documents, read as files | pytest ([tests/](./tests)) | ❌ fails the run |
| Every link of the Markdown files opens (weekly, and on a pull request that changes one) | [lychee](https://lychee.cli.rs/) | ❌ fails its own run |

`make check` runs the same checks locally, before the push. After `make setup`, git runs the hooks itself on the files and the message of each commit. `main` only changes through a pull request whose **CI** check passed, with signed commits; a tag `v*` is never moved or deleted. [Dependabot](./.github/dependabot.yml) proposes the updates of the actions, the packages and the hooks.

## 🤝 Contributing

This is a personal learning repository, but suggestions are welcome — a missed edge case, a cleaner approach, a typo. [Open an issue](https://github.com/DmytroPalahin/leet-code/issues/new/choose) with one of its forms, and see [CONTRIBUTING.md](./CONTRIBUTING.md) for the rest.

| Document | What it holds |
| --- | --- |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | the manual of the repository: setup, commands, conventions, rules of `main`, releases |
| [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) | how the repository is built, and why |
| [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md) | what is expected of everyone who takes part |
| [SECURITY.md](./SECURITY.md) | how to report a weakness privately, and how the repository is protected |
| [CHANGELOG.md](./CHANGELOG.md) | the changes of the repository itself: layout, tooling, conventions |

## 📋 Changelog

The changes of the repository itself (layout, tooling, conventions) are listed in [CHANGELOG.md](./CHANGELOG.md); the solved problems are in the [tracker](./TRACKER.md).

## 📄 License and Credits

Released under the [MIT License](./LICENSE). Problem statements belong to [LeetCode](https://leetcode.com/). The order of the topics and the screenshots in `roadmap/` come from the [NeetCode](https://neetcode.io/roadmap) roadmap.

---

<div align="center">

Happy coding! 💻🤗

</div>
