"""Keep the planned software metadata and the archived preprint distinct."""

import json
import re
import tomllib
from datetime import date
from pathlib import Path

import yaml

import core

ROOT = Path(__file__).resolve().parents[1]
PREPRINT = "10.5281/zenodo.23397453"


def _read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def test_planned_version_matches_software_and_manuscript() -> None:
    """Check the editable package itself, including its actual runtime version."""
    project = tomllib.loads(_read("pyproject.toml"))["project"]
    lock = tomllib.loads(_read("uv.lock"))
    (editable,) = [p for p in lock["package"] if p["source"].get("editable") == "."]
    assert editable["name"] == project["name"]
    version = project["version"]
    assert re.fullmatch(r"\d{4}\.\d{2}\.\d{2}(?:\.[1-9]\d*)?", version)
    date.fromisoformat(version[:10].replace(".", "-"))
    assert editable["version"] == core.__version__ == version
    assert json.loads(_read("codemeta.json"))["version"] == version
    manuscript = yaml.safe_load(_read("docs/manuscript/config.yaml"))
    assert manuscript["paper"]["version"] == version
    assert manuscript["publication"]["release_status"] == "unreleased"
    changelog = _read("CHANGELOG.md").splitlines()
    headings = [line for line in changelog if re.match(r"^## \[\d", line)]
    assert headings[0] == f"## [{version}] (planned)"
    assert sum(line.startswith(f"## [{version}]") for line in headings) == 1
    assert "## [1.0.1] - 2026-12-26" in headings


def test_preferred_citation_keeps_archive_identity() -> None:
    """Parse nested YAML so the last field can also be the preferred citation."""
    citation = yaml.safe_load(_read("CITATION.cff"))
    assert citation["type"] == "software"
    assert citation["version"] == core.__version__
    assert not {"date-released", "doi"}.intersection(citation)
    archive = citation["preferred-citation"]
    assert archive["type"] == "article"
    assert archive["version"] == "1.0.0"
    assert archive["date-released"] == "2026-10-15"
    assert archive["doi"] == PREPRINT
    assert archive["url"] == "https://zenodo.org/records/23397453"
    assert "1.0.1" in archive["notes"] and "1.0.0" in archive["notes"]
    assert "## 1.0.0 — 2026-10-15" in _read("docs/changelog.md").splitlines()


def test_zenodo_describes_unreleased_software() -> None:
    """The development record must not inherit a historical deposit or date."""
    record = json.loads(_read(".zenodo.json"))
    assert record["version"] == core.__version__
    assert record["upload_type"] == "software"
    assert not {"publication_type", "publication_date", "doi"}.intersection(record)
    assert "preprint" not in record["description"].lower()
    assert PREPRINT not in json.dumps(record)
    for identifier in record.get("related_identifiers", []):
        assert "v1.0.0" not in identifier["identifier"]


def test_readme_citation_names_each_edition() -> None:
    """Readers can distinguish the package, software release and preprint."""
    section = _read("README.md").split("## Citation and license", 1)[1]
    assert f"development version {core.__version__}" in section
    assert "current software release is version 1.0.1 (2026-12-26)" in section
    assert "archived version 1.0.0 preprint" in section
    assert PREPRINT in section
