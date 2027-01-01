"""The social preview: the images kept in the repository, and the page they are drawn from.

Chrome draws the images, so no test builds them: the tests read what is committed. The
page repeats what the documents say, and nothing but these tests keeps the two alike:
its title and its sentence are those of README.md, its rows are lines of the solution
template, its three colours are those of the badges, and its drawing is a real search.
"""

import html
from itertools import pairwise
import re
import struct
from typing import TYPE_CHECKING

import pytest

from tools import ROOT, social
from tools.social import (
    HEIGHT,
    MAX_BYTES,
    PNG_SIGNATURE,
    SCALE,
    SOURCE,
    THEMES,
    WIDTH,
    address_of,
    image_of,
    main,
    png_size,
    problems,
)

if TYPE_CHECKING:
    from pathlib import Path

README: Path = ROOT / "README.md"
CONTRIBUTING: Path = ROOT / "CONTRIBUTING.md"
# a row of the page: a line of a solution file, and what it is
ROW: re.Pattern[str] = re.compile(
    pattern=r"<code>(?P<line>.*?)</code>\s*<span>(?P<description>.*?)</span>"
)
# a custom property of a style sheet: its name, and its value up to the semicolon
PROPERTY: re.Pattern[str] = re.compile(pattern=r"(--[\w-]+):\s*([^;]+);")
# a colour written in a rule, and not taken from a property
COLOUR: re.Pattern[str] = re.compile(pattern=r"#[0-9a-fA-F]{3,8}\b|\brgba?\(|\bhsla?\(")
# a badge of README.md that counts the solved problems of a difficulty
BADGE: re.Pattern[str] = re.compile(
    pattern=r"badge/(?P<level>easy|medium|hard)-\d+-(?P<colour>[0-9A-Fa-f]{6})\)"
)
CELL: re.Pattern[str] = re.compile(
    pattern=r'<rect(?: class="(?P<kind>\w+)")? x="(?P<x>\d+)" y="\d+"'
    r' width="(?P<width>\d+)" height="\d+" rx="\d+" />'
)
TEXT: re.Pattern[str] = re.compile(
    pattern=r'<text(?: class="(?P<kind>[\w ]+)")? x="(?P<x>\d+)" y="\d+">(?P<text>[^<]+)</text>'
)


def page() -> str:
    return SOURCE.read_text(encoding="utf-8")


def properties(css: str, selector: str) -> dict[str, str]:
    """The custom properties of a block of a style sheet, each value on one line."""
    block: re.Match[str] | None = re.search(
        pattern=rf"(?ms)^ *{re.escape(pattern=selector)} \{{$(.*?)^ *\}}$", string=css
    )
    assert block, f"no block {selector}"
    plain: str = re.sub(pattern=r"/\*.*?\*/", repl="", string=block[1], flags=re.DOTALL)
    return {
        name: " ".join(value.split()) for name, value in PROPERTY.findall(string=plain)
    }


def plain(markup: str) -> str:
    """The text of a piece of the page, without its tags."""
    return html.unescape(s=re.sub(pattern=r"<[^>]+>", repl="", string=markup))


def fake_png(path: Path, width: int, height: int, padding: int = 0) -> Path:
    """A file with the header of a PNG of that size: enough for png_size and problems."""
    header: bytes = PNG_SIGNATURE + struct.pack(">I4sII", 13, b"IHDR", width, height)
    path.write_bytes(header + bytes(padding))
    return path


@pytest.mark.parametrize(argnames="theme", argvalues=THEMES)
def test_the_committed_image_fits_github(theme: str) -> None:
    image: Path = image_of(theme=theme)
    assert image.is_file(), f"{image.name} is missing: run `make social`"
    assert problems(image=image) == []


def test_png_size_reads_the_header(tmp_path: Path) -> None:
    image: Path = fake_png(path=tmp_path / "image.png", width=2560, height=1280)
    assert png_size(path=image) == (2560, 1280)


def test_png_size_refuses_another_file(tmp_path: Path) -> None:
    other: Path = tmp_path / "image.png"
    other.write_text(data="<svg/>", encoding="utf-8")
    with pytest.raises(expected_exception=ValueError, match="not a PNG"):
        png_size(path=other)


def test_an_image_of_another_size_is_a_problem(tmp_path: Path) -> None:
    image: Path = fake_png(path=tmp_path / "small.png", width=WIDTH, height=HEIGHT)
    found: list[str] = problems(image=image)
    assert len(found) == 1
    assert f"not {WIDTH * SCALE} x {HEIGHT * SCALE}" in found[0]


def test_an_image_github_refuses_is_a_problem(tmp_path: Path) -> None:
    image: Path = fake_png(
        path=tmp_path / "heavy.png",
        width=WIDTH * SCALE,
        height=HEIGHT * SCALE,
        padding=MAX_BYTES,
    )
    found: list[str] = problems(image=image)
    assert len(found) == 1
    assert f"the limit is {MAX_BYTES}" in found[0]


def test_the_light_theme_is_the_page_with_a_fragment() -> None:
    assert address_of(theme="dark").endswith("/social-preview.html")
    assert address_of(theme="light").endswith("/social-preview.html#light")
    assert '<html lang="en" id="light">' in page()
    assert ":root:target" in page()


def test_the_title_and_the_sentence_of_the_page_are_those_of_the_readme() -> None:
    title: re.Match[str] | None = re.search(pattern=r"<h1>(.*?)</h1>", string=page())
    sentence: re.Match[str] | None = re.search(
        pattern=r'<p class="lead">(.*?)</p>', string=page()
    )
    # the README has an emoji before its title, as every heading of the documents
    written: re.Match[str] | None = re.search(
        pattern=r"(?m)^# \S+ (.+)$\n\n^(.+)$", string=README.read_text(encoding="utf-8")
    )
    assert title
    assert sentence
    assert written
    # the README links the name of the site; an image has no link
    without_link: str = re.sub(
        pattern=r"\[([^\]]+)\]\([^)]+\)", repl=r"\1", string=written[2]
    )
    assert (title[1], plain(markup=sentence[1])) == (written[1], without_link)


def test_the_rows_of_the_page_are_lines_of_the_solution_template() -> None:
    """The page shows the parts of a solution file, as CONTRIBUTING.md writes them."""
    manual: str = CONTRIBUTING.read_text(encoding="utf-8")
    template: re.Match[str] | None = re.search(
        pattern=r"(?ms)^## 🧱 Solution Template$.*?^```python$(.*?)^```$", string=manual
    )
    assert template
    written: set[str] = {line.strip() for line in template[1].splitlines()}
    targets: set[str] = set(
        re.findall(
            pattern=r"(?m)^([a-z][a-z0-9-]*):",
            string=(ROOT / "Makefile").read_text(encoding="utf-8"),
        )
    )
    rows: list[str] = [plain(markup=row["line"]) for row in ROW.finditer(string=page())]
    assert len(rows) == 4
    for row in rows:
        if row.startswith("make "):
            assert row.removeprefix("make ") in targets, f"no target `{row}`"
        else:
            assert row in written, f"the template has no line `{row}`"


@pytest.mark.parametrize(argnames="theme", argvalues=THEMES)
def test_the_page_draws_both_themes_with_the_same_properties(theme: str) -> None:
    drawn: dict[str, str] = properties(css=page(), selector=":root")
    if theme == "light":
        light: dict[str, str] = properties(css=page(), selector=":root:target")
        # the light theme changes colours of the dark one, and adds none
        assert set(light) <= set(drawn)
        drawn |= light
    assert {"--surface", "--ink", "--muted", "--font-sans", "--font-mono"} <= set(drawn)
    assert drawn["--surface"] != drawn["--ink"]


def test_the_colours_of_the_difficulties_are_those_of_the_badges() -> None:
    badges: dict[str, str] = {
        badge["level"]: f"#{badge['colour'].lower()}"
        for badge in BADGE.finditer(string=README.read_text(encoding="utf-8"))
    }
    assert set(badges) == {"easy", "medium", "hard"}
    drawn: dict[str, str] = properties(css=page(), selector=":root")
    assert {level: drawn[f"--{level}"] for level in badges} == badges


def test_the_page_has_no_colour_of_its_own() -> None:
    """Outside the two blocks of properties, a rule names a property, never a colour."""
    rest: str = re.sub(
        pattern=r"(?ms)^ *:root(?::target)? \{$.*?^ *\}$", repl="", string=page()
    )
    assert ":root" not in rest
    # the mask of the search: opaque is written as black, and draws no black
    assert COLOUR.findall(string=rest) == ["#000"]
    assert "mask-image: linear-gradient(to right, transparent, #000 45%);" in rest


def test_the_drawing_of_the_page_is_a_real_binary_search() -> None:
    """A sorted array, `lo` and `hi`, and `mid` between them: the cell in colour."""
    drawn: re.Match[str] | None = re.search(
        pattern=r'<svg class="search".*?</svg>', string=page(), flags=re.DOTALL
    )
    assert drawn
    cells: list[re.Match[str]] = list(CELL.finditer(string=drawn[0]))
    texts: list[re.Match[str]] = list(TEXT.finditer(string=drawn[0]))
    values: list[re.Match[str]] = [
        text for text in texts if "name" not in (text["kind"] or "")
    ]
    names: dict[str, int] = {
        text["text"]: int(text["x"]) for text in texts if "name" in (text["kind"] or "")
    }
    # one value per cell, at its middle; the cells are one step apart
    middles: list[int] = [int(cell["x"]) + int(cell["width"]) // 2 for cell in cells]
    assert [int(value["x"]) for value in values] == middles
    assert len({after - before for before, after in pairwise(middles)}) == 1
    numbers: list[int] = [int(value["text"]) for value in values]
    assert numbers == sorted(set(numbers)), "the array is not sorted"
    # the three names stand under a cell each
    assert set(names) == {"lo", "mid", "hi"}
    low, middle, high = (middles.index(names[name]) for name in ("lo", "mid", "hi"))
    assert middle == (low + high) // 2
    # the middle is the one cell in colour, and its value the one written on it
    assert [cell["kind"] for cell in cells].count("found") == 1
    assert cells[middle]["kind"] == "found"
    assert values[middle]["kind"] == "value"
    assert names["mid"] == middles[middle]
    # the last cell ends inside the drawing
    box: re.Match[str] | None = re.search(
        pattern=r'viewBox="0 0 (\d+) \d+"', string=drawn[0]
    )
    assert box
    assert int(cells[-1]["x"]) + int(cells[-1]["width"]) < int(box[1])


def test_the_page_names_the_python_and_the_tools_of_the_project() -> None:
    line: re.Match[str] | None = re.search(
        pattern=r'<p class="meta">\s*<span>(.*?)</span>', string=page()
    )
    assert line
    python, *tools = line[1].split(sep=" · ")
    pinned: str = (ROOT / ".python-version").read_text(encoding="utf-8").strip()
    assert python == f"Python {pinned}"
    # the tools are rows of the table "Tooling" of README.md
    listed: list[str] = re.findall(
        pattern=r"(?m)^\| \[([^\]]+)\]\(", string=README.read_text(encoding="utf-8")
    )
    assert tools
    assert set(tools) <= set(listed), f"README.md lists no {set(tools) - set(listed)}"


@pytest.fixture
def studio(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> list[str]:
    """An empty folder for the images, and a browser that draws a PNG of the right size
    without looking at the page. Returns the addresses it was given."""
    folder: Path = tmp_path / "social-preview"
    folder.mkdir()
    monkeypatch.setattr(target=social, name="ROOT", value=tmp_path)
    monkeypatch.setattr(target=social, name="FOLDER", value=folder)
    monkeypatch.setattr(target=social, name="find_chrome", value=lambda: "browser")
    drawn: list[str] = []

    def capture(
        chrome: str, address: str, image: Path, width: int, height: int, scale: int
    ) -> None:
        assert chrome == "browser"
        drawn.append(address)
        fake_png(path=image, width=width * scale, height=height * scale)

    monkeypatch.setattr(target=social, name="capture", value=capture)
    return drawn


def test_the_tool_draws_the_page_once_per_theme(
    studio: list[str], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert main(argv=[]) == 0
    assert [address.rpartition("/")[2] for address in studio] == [
        "social-preview.html",
        "social-preview.html#light",
    ]
    for theme in THEMES:
        assert (tmp_path / "social-preview" / f"social-preview-{theme}.png").is_file()
    assert capsys.readouterr().out.splitlines() == [
        "✓ social-preview/social-preview-dark.png (0 kB)",
        "✓ social-preview/social-preview-light.png (0 kB)",
    ]


def test_one_theme_can_be_drawn_alone(studio: list[str], tmp_path: Path) -> None:
    assert main(argv=["--theme", "light"]) == 0
    assert len(studio) == 1
    assert not (tmp_path / "social-preview" / "social-preview-dark.png").exists()


@pytest.mark.usefixtures("studio")
def test_an_unfit_image_fails_the_tool(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(
        target=social,
        name="problems",
        value=lambda image: problems(image=image, limit=1),
    )
    assert main(argv=["--theme", "dark"]) == 1
    assert capsys.readouterr().err == (
        "error: social-preview-dark.png weighs 24 bytes, the limit is 1\n"
    )
