"""Tooling of the repository: the checks that its hooks, its Makefile and CI run."""

from pathlib import Path
import tomllib

ROOT: Path = Path(__file__).resolve().parent.parent


def project_version() -> str:
    """The version of pyproject.toml: the one a release tag must name."""
    return tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))[
        "project"
    ]["version"]
