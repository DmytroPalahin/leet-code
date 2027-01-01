"""The hooks of .pre-commit-config.yaml keep promises that no run of them checks.

A hook starts on the files of its pattern: a file that a test reads and the pattern
misses is committed without its test. A hook can also pass because it reads nothing.
"""

import re
from typing import TYPE_CHECKING

import pytest

from tools import ROOT

if TYPE_CHECKING:
    from pathlib import Path

HOOKS: Path = ROOT / ".pre-commit-config.yaml"
# the `files` pattern of the pytest hook
PYTEST: re.Pattern[str] = re.compile(
    pattern=r"- id: pytest\n(?: +(?!- id:).*\n)*? +files: (\S+)\n"
)
# a file a test reads by its name: ROOT / ".github" / "workflows"
READ: re.Pattern[str] = re.compile(pattern=r'ROOT((?: / "[^"]+")+)')


def started_by() -> re.Pattern[str]:
    """The files a commit must change for the tests to run before it."""
    hook: re.Match[str] | None = PYTEST.search(string=HOOKS.read_text(encoding="utf-8"))
    assert hook, "the hooks hold no pytest hook with a `files` pattern"
    return re.compile(pattern=hook[1])


def test_the_size_of_every_tracked_file_is_checked() -> None:
    """Without --enforce-all the hook reads the files a commit adds: none in CI."""
    assert re.search(
        pattern=r"- id: check-added-large-files\n(?: +#.*\n)* +args: \[.*--enforce-all.*\]",
        string=HOOKS.read_text(encoding="utf-8"),
    )


def test_the_message_of_a_commit_is_checked() -> None:
    """`pre-commit install` sets up the commit-msg hook only when the file asks for it."""
    hooks: str = HOOKS.read_text(encoding="utf-8")
    assert "default_install_hook_types: [pre-commit, commit-msg]" in hooks
    assert re.search(
        pattern=r"- id: commit-msg\n(?: +(?!- id:).*\n)*? +stages: \[commit-msg\]",
        string=hooks,
    )


def test_the_tests_run_before_a_commit_that_changes_a_file_they_read() -> None:
    """The pytest hook starts on files of its pattern: a file a test reads is one."""
    started: re.Pattern[str] = started_by()
    read: set[str] = set()
    for test in sorted((ROOT / "tests").glob(pattern="*.py")):
        for written in READ.findall(string=test.read_text(encoding="utf-8")):
            read.add("/".join(re.findall(pattern=r'"([^"]+)"', string=written)))
    # a file this search does not find is not checked: it has to find those this test
    # reads
    assert {"tests", ".pre-commit-config.yaml", "Makefile"} <= read
    for name in sorted(read):
        path: Path = ROOT / name
        assert path.exists(), name
        assert started.search(string=f"{name}/" if path.is_dir() else name), name


@pytest.mark.parametrize(argnames="folder", argvalues=["src", "tools", "tests"])
def test_the_tests_run_before_a_commit_that_changes_the_code(folder: str) -> None:
    """The solutions carry their tests, and the tools are read through `tools.ROOT`."""
    assert (ROOT / folder).is_dir()
    assert started_by().search(string=f"{folder}/file.py")


def test_a_document_starts_the_tests() -> None:
    """The tests read the documents: the targets they name, and later their links."""
    assert started_by().search(string="CONTRIBUTING.md")
