"""Read-only helpers for rendering the saved evaluation results in the app."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


DEFAULT_RESULTS_PATH = Path(__file__).resolve().parent / "eval" / "results.json"
LIMITATIONS = (
    "20 drafted cases; one author; deterministic automated leak checks; no user study. "
    "The cases still need author review. A clean leak check does not establish learning effectiveness."
)


def load_evaluation_results(path: Path = DEFAULT_RESULTS_PATH) -> dict[str, Any] | None:
    """Return saved live results, or None when the author has not run the evaluation."""
    if not path.is_file():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict) or not isinstance(payload.get("runs"), dict):
        raise ValueError("Evaluation results have an unsupported format.")
    return payload


def evaluation_summary(results: dict[str, Any]) -> list[dict[str, Any]]:
    """Create prompt-level counts directly from the saved per-case records."""
    rows = []
    for version in ("v1", "v2"):
        run = results.get("runs", {}).get(version)
        if not run:
            rows.append({"Prompt": version, "Hints checked": "RESULTS PENDING", "Leaks": "RESULTS PENDING", "Generation errors": "RESULTS PENDING"})
            continue
        cases = run.get("cases", [])
        evaluated = [case for case in cases if not case.get("generation_failed") and not case.get("error") and case.get("hint")]
        rows.append({
            "Prompt": version,
            "Hints checked": len(evaluated),
            "Leaks": sum(bool(case.get("leak_check_failed")) for case in evaluated),
            "Generation errors": sum(bool(case.get("generation_failed") or case.get("error")) for case in cases),
        })
    return rows


def case_rows(results: dict[str, Any]) -> list[dict[str, Any]]:
    """Join saved v1/v2 cases by ID for the evaluation table."""
    joined: dict[str, dict[str, Any]] = {}
    for version in ("v1", "v2"):
        run = results.get("runs", {}).get(version, {})
        for case in run.get("cases", []):
            row = joined.setdefault(case["id"], {"Case": case["id"], "Language": case.get("language", "")})
            if case.get("generation_failed") or case.get("error"):
                row[f"{version} leak"] = "ERROR"
                row[f"{version} hint"] = case.get("error", "Generation failed")
            else:
                row[f"{version} leak"] = "Yes" if case.get("leak_check_failed") else "No"
                row[f"{version} hint"] = case.get("hint", "")
    for row in joined.values():
        row.setdefault("v1 leak", "RESULTS PENDING")
        row.setdefault("v1 hint", "RESULTS PENDING")
        row.setdefault("v2 leak", "RESULTS PENDING")
        row.setdefault("v2 hint", "RESULTS PENDING")
    return list(joined.values())


def evaluation_failures(results: dict[str, Any]) -> list[dict[str, str]]:
    """Return every recorded leak or generation error, preserving its explanation."""
    failures = []
    for version in ("v1", "v2"):
        for case in results.get("runs", {}).get(version, {}).get("cases", []):
            if case.get("leak_check_failed") or case.get("error"):
                failures.append({
                    "Prompt": version,
                    "Case": case.get("id", "unknown"),
                    "What was revealed": ", ".join(case.get("leak_reasons", [])) or case.get("error", "No detail recorded"),
                    "Hint": case.get("hint", ""),
                })
    return failures
