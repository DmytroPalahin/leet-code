"""CHANGELOG.md gives the notes of a release: its form is checked like code."""

from typing import TYPE_CHECKING, LiteralString

import pytest

from tools import changelog, project_version
from tools.changelog import CHANGELOG, main, notes, problems, sections

if TYPE_CHECKING:
    from pathlib import Path

SAMPLE = """# Changelog

## [Unreleased]

### Added

- Something new.

## [1.1.0] - 2026-02-01

### Fixed

- A bug.

## [1.0.0] - 2026-01-01

### Added

- First release.

## 2025-07-29

### Changed

- The layout.

## 2024-10-28

### Added

- The repository.

[Unreleased]: https://example.com/compare/v1.1.0...HEAD
[1.1.0]: https://example.com/compare/v1.0.0...v1.1.0
[1.0.0]: https://example.com/releases/tag/v1.0.0
"""


def test_notes_of_a_release() -> None:
    assert notes(text=SAMPLE, version="v1.1.0") == "### Fixed\n\n- A bug.\n"


def test_notes_of_the_first_release_stop_before_the_earlier_changes() -> None:
    """The changes made before the first release are not the notes of that release."""
    assert notes(text=SAMPLE, version="1.0.0") == "### Added\n\n- First release.\n"


def test_notes_of_the_last_section_exclude_the_links() -> None:
    without_history: str = SAMPLE.replace(
        "## 2025-07-29\n\n### Changed\n\n- The layout.\n\n", ""
    ).replace("## 2024-10-28\n\n### Added\n\n- The repository.\n\n", "")
    assert "## 20" not in without_history
    assert notes(text=without_history, version="1.0.0") == (
        "### Added\n\n- First release.\n"
    )


def test_unknown_version_is_an_error() -> None:
    with pytest.raises(expected_exception=ValueError, match=r"no section for 2\.0\.0"):
        notes(text=SAMPLE, version="v2.0.0")


def test_a_section_without_text_has_no_notes() -> None:
    empty: str = SAMPLE.replace("### Fixed\n\n- A bug.\n\n", "")
    with pytest.raises(expected_exception=ValueError, match=r"1\.1\.0 is empty"):
        notes(text=empty, version="1.1.0")


def test_valid_changelog_has_no_problems() -> None:
    assert problems(text=SAMPLE) == []


def test_a_changelog_without_release_is_valid() -> None:
    fresh: str = (
        "# Changelog\n\n## [Unreleased]\n\n[Unreleased]: https://example.com/commits\n"
    )
    assert problems(text=fresh) == []


def test_dates_links_and_categories_are_checked() -> None:
    broken: LiteralString = (
        SAMPLE.replace("## [1.1.0] - 2026-02-01", "## [1.1.0]")
        .replace("### Fixed", "### Bugs")
        .replace("[1.0.0]: https://example.com/releases/tag/v1.0.0\n", "")
    )
    found: list[str] = problems(text=broken)
    assert any("no date" in issue for issue in found)
    assert any("unknown category" in issue for issue in found)
    assert any("no link reference" in issue for issue in found)


def test_the_first_section_is_unreleased() -> None:
    assert "the first section must be '## [Unreleased]'" in problems(
        text=SAMPLE.replace("## [Unreleased]\n\n### Added\n\n- Something new.\n\n", "")
    )


def test_a_version_is_a_semantic_version() -> None:
    named: LiteralString = SAMPLE.replace("[1.1.0]", "[next]")
    assert "[next] is not a semantic version" in problems(text=named)


def test_releases_go_from_the_newest_to_the_oldest() -> None:
    swapped: LiteralString = (
        SAMPLE.replace("## [1.1.0] - 2026-02-01", "## [0.9.0] - 2026-02-01")
        .replace("[1.1.0]: ", "[0.9.0]: ")
        .replace("v1.1.0", "v0.9.0")
    )
    assert "releases must be listed from the newest to the oldest" in problems(
        text=swapped
    )


@pytest.mark.parametrize(
    argnames="heading",
    argvalues=[
        "## [1.1.0] 2026-02-01",
        "## [1.1.0] \u2013 2026-02-01",  # an en dash
        "## 1.1.0 - 2026-02-01",
    ],
)
def test_a_heading_out_of_format_is_not_read_as_text(heading: str) -> None:
    found: list[str] = problems(text=SAMPLE.replace("## [1.1.0] - 2026-02-01", heading))
    assert any(issue.startswith(f"'{heading}' is not the heading") for issue in found)


def test_a_date_that_does_not_exist_is_reported() -> None:
    assert problems(text=SAMPLE.replace("2026-02-01", "2026-13-45")) == [
        "[1.1.0] has a date that does not exist: 2026-13-45"
    ]


def test_a_release_without_entry_is_reported() -> None:
    assert problems(text=SAMPLE.replace("- A bug.\n", "")) == [
        "[1.1.0] has no entry: a release lists what it changes"
    ]


def test_an_empty_unreleased_section_is_valid() -> None:
    assert (
        problems(text=SAMPLE.replace("### Added\n\n- Something new.\n\n", "", 1)) == []
    )


def test_the_changes_before_the_first_release_close_the_file() -> None:
    moved: str = SAMPLE.replace("## 2025-07-29\n\n### Changed\n\n- The layout.\n\n", "")
    moved = moved.replace(
        "## [1.0.0] - 2026-01-01",
        "## 2025-07-29\n\n### Changed\n\n- The layout.\n\n## [1.0.0] - 2026-01-01",
    )
    assert problems(text=moved) == [
        (
            "'## 2025-07-29' is above a release:"
            " the changes made before the first release close the file"
        )
    ]


def test_the_dates_before_the_first_release_are_checked() -> None:
    assert problems(text=SAMPLE.replace("## 2025-07-29", "## 2025-02-30")) == [
        "'## 2025-02-30' is a date that does not exist"
    ]
    assert problems(text=SAMPLE.replace("## 2024-10-28", "## 2025-07-29")) == [
        "the dates before the first release go from the newest to the oldest"
    ]


def test_the_version_of_the_project_is_the_newest_release() -> None:
    """A tag must find its notes: the pull request of a release changes both files."""
    released: list[str] = [
        version
        for version, _, _ in sections(text=CHANGELOG.read_text(encoding="utf-8"))
        if version != "Unreleased"
    ]
    assert project_version() == released[0]


def test_the_repository_changelog_is_valid() -> None:
    assert problems(text=CHANGELOG.read_text(encoding="utf-8")) == []


def test_a_link_to_the_wrong_tags_is_reported() -> None:
    wrong: LiteralString = SAMPLE.replace(
        "compare/v1.0.0...v1.1.0", "compare/v1.0.0...v1.2.0"
    )
    assert problems(text=wrong) == [
        "[1.1.0] link should end with /compare/v1.0.0...v1.1.0"
    ]


def test_unreleased_compares_with_the_latest_release() -> None:
    stale: LiteralString = SAMPLE.replace(
        "compare/v1.1.0...HEAD", "compare/v1.0.0...HEAD"
    )
    assert problems(text=stale) == [
        "[Unreleased] link should end with /compare/v1.1.0...HEAD"
    ]


@pytest.fixture
def sample(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    path: Path = tmp_path / "CHANGELOG.md"
    path.write_text(data=SAMPLE, encoding="utf-8")
    monkeypatch.setattr(target=changelog, name="CHANGELOG", value=path)
    return path


def test_check_exits_with_0_on_a_valid_file(
    sample: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert sample.is_file()
    assert main(argv=["check"]) == 0
    assert capsys.readouterr().out.startswith("✓")


def test_check_exits_with_1_and_names_each_problem(
    sample: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    sample.write_text(data=SAMPLE.replace("### Fixed", "### Bugs"), encoding="utf-8")
    assert main(argv=["check"]) == 1
    assert "✗ CHANGELOG.md: [1.1.0] unknown category" in capsys.readouterr().err


def test_notes_exits_with_1_when_the_release_has_no_section(
    sample: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert sample.is_file()
    assert main(argv=["notes", "v1.1.0"]) == 0
    assert capsys.readouterr().out == "### Fixed\n\n- A bug.\n"
    assert main(argv=["notes", "v9.9.9"]) == 1
    assert capsys.readouterr().err.startswith("error: no section for 9.9.9")


def test_another_command_exits_with_2(
    sample: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert sample.is_file()
    assert main(argv=["release"]) == 2
    assert "python -m tools.changelog check" in capsys.readouterr().err
    # without arguments given, the tool reads the ones of its command
    monkeypatch.setattr(target=changelog.sys, name="argv", value=["changelog.py"])
    assert main() == 2
