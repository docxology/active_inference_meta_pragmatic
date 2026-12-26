"""Citation and release metadata distinguish current software 1.0.1 from archived 1.0.0."""
from __future__ import annotations

import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _field(text: str, key: str) -> str:
    match = re.search(rf"^{re.escape(key)}:\s*[\"']?([^\"'\n]+)[\"']?\s*$", text, re.MULTILINE)
    assert match, f"missing {key}"
    return match.group(1).strip()


def test_top_level_metadata_matches_current_software_release():
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert _field(citation, "version") == project["version"] == "1.0.1"
    assert _field(citation, "date-released") == "2026-12-26"
    pending = re.search(
        r"^preferred-citation:\s*$([\s\S]*?)(?=^\S)",
        citation,
        re.MULTILINE,
    )
    assert pending, "preferred-citation block missing"
    block = "\n".join(line[2:] if line.startswith("  ") else line for line in pending.group(1).splitlines())
    assert _field(block, "version") == "1.0.0"
    assert _field(block, "date-released") == "2026-10-15"
    assert "10.5281/zenodo.23397453" in block
    assert "1.0.1" in block and "1.0.0" in block
    changelog = (ROOT / "docs" / "changelog.md").read_text(encoding="utf-8")
    assert re.search(r"^## 1\.0\.0 \u2014 2026-10-15$", changelog, re.MULTILINE)


def test_readme_citation_names_both_versions():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    section = readme.split("## Citation and license", 1)[1]
    assert "current software release is version 1.0.1" in section
    assert "archived version 1.0.0 preprint" in section
    assert "10.5281/zenodo.23397453" in section
