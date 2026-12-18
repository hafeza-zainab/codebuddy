"""Parser for the project's Keep a Changelog release notes."""

from __future__ import annotations

import re
from pathlib import Path

CHANGELOG_PATH = Path(__file__).resolve().parent / "CHANGELOG.md"
_RELEASE_HEADING = re.compile(r"^## \[(\d+\.\d+\.\d+)\](?:\s+-\s+(.+))?\s*$")
_SECTION_HEADING = re.compile(r"^### (.+?)\s*$")


def parse_changelog(text: str) -> list[dict[str, object]]:
    """Parse version entries and their section text in document order."""
    releases: list[dict[str, object]] = []
    current: dict[str, object] | None = None
    section_name: str | None = None
    section_lines: list[str] = []

    def flush_section() -> None:
        if current is not None and section_name is not None:
            sections = current["sections"]
            assert isinstance(sections, dict)
            value = "\n".join(section_lines).strip()
            if value:
                sections[section_name] = value

    for line in text.splitlines():
        release_match = _RELEASE_HEADING.match(line)
        if release_match:
            flush_section()
            current = {
                "version": release_match.group(1),
                "date": (release_match.group(2) or "").strip(),
                "sections": {},
            }
            releases.append(current)
            section_name = None
            section_lines = []
            continue

        if current is None:
            continue
        section_match = _SECTION_HEADING.match(line)
        if section_match:
            flush_section()
            section_name = section_match.group(1).strip()
            section_lines = []
            continue
        if section_name is not None:
            section_lines.append(line)
    flush_section()
    return releases


def read_changelog(path: Path = CHANGELOG_PATH) -> list[dict[str, object]]:
    return parse_changelog(path.read_text(encoding="utf-8"))


def latest_version(releases: list[dict[str, object]]) -> str:
    if not releases:
        raise ValueError("CHANGELOG.md must contain at least one version entry.")
    return str(releases[0]["version"])


RELEASES = read_changelog()
VERSION = latest_version(RELEASES)
