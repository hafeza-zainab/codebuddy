"""Fill the ConstructEd write-up evaluation section from eval/results.json."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
RESULTS_PATH = ROOT / "eval" / "results.json"
WRITEUP_PATH = ROOT / "docs" / "CONSTRUCTED_WRITEUP.md"
START = "<!-- EVALUATION_START -->"
END = "<!-- EVALUATION_END -->"


def render_evaluation(results: dict[str, Any] | None) -> str:
    if results is None:
        return "RESULTS PENDING"
    lines = [
        f"Evaluation date (UTC): {results.get('date_utc', 'not recorded')}",
        f"Recorded model(s): {results.get('model_name', 'not recorded')}",
        "",
        "| Prompt | Cases recorded | Leak-check failures |",
        "|---|---:|---:|",
    ]
    runs = results.get("runs", {})
    for version in ("v1", "v2"):
        run = runs.get(version)
        if not run:
            lines.append(f"| {version} | RESULTS PENDING | RESULTS PENDING |")
            continue
        cases = run.get("cases", [])
        failed = sum(bool(case.get("leak_check_failed")) for case in cases)
        lines.append(f"| {version} | {len(cases)} | {failed} |")
    failures = [
        (version, case)
        for version in ("v1", "v2")
        for case in runs.get(version, {}).get("cases", [])
        if case.get("leak_check_failed") or case.get("error")
    ]
    lines.extend(["", "Recorded leaks and failed generations:"])
    if failures:
        for version, case in failures:
            details = ", ".join(case.get("leak_reasons", [])) or case.get("error", "No reason recorded")
            lines.append(f"- {version} / {case.get('id', 'unknown')}: {details}. Hint: {case.get('hint', '')}")
    else:
        lines.append("No leaks or failed generations are recorded for completed versions.")
    return "\n".join(lines)


def build_writeup(results_path: Path = RESULTS_PATH, writeup_path: Path = WRITEUP_PATH) -> None:
    results = json.loads(results_path.read_text(encoding="utf-8")) if results_path.is_file() else None
    writeup = writeup_path.read_text(encoding="utf-8")
    if writeup.count(START) != 1 or writeup.count(END) != 1:
        raise ValueError("Write-up must contain one evaluation start marker and one end marker.")
    before, remainder = writeup.split(START, 1)
    _old, after = remainder.split(END, 1)
    updated = before + START + "\n" + render_evaluation(results) + "\n" + END + after
    writeup_path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    build_writeup()
    print(f"Updated {WRITEUP_PATH}")
