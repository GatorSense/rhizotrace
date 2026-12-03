"""The citation file and the package metadata name the same version."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _field(path, pattern):
    if not path.exists():
        pytest.skip(f"{path.name} not present")
    return re.search(pattern, path.read_text(), re.M).group(1)


def test_citation_version_matches_package():
    package = _field(ROOT / "pyproject.toml", r'^version = "([^"]+)"')
    citation = _field(ROOT / "CITATION.cff", r"^version: (\S+)")
    assert citation == package
