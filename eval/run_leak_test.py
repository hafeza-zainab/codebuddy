"""Evaluate level-1 hints. Mock mode is offline; live mode uses GEMINI_API_KEY."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from debug_mode import generate_level1_candidate  # noqa: E402
from gemini_client import MODEL_CHAIN  # noqa: E402
from leak_guard import leak_check, leak_reasons  # noqa: E402

CASES_PATH = Path(__file__).with_name("cases.json")
RESULTS_PATH = Path(__file__).with_name("results.json")
REPORT_PATH = Path(__file__).with_name("RESULTS.md")
PROMPT_VERSIONS = ("v1", "v2")


def load_cases(path: Path = CASES_PATH) -> list[dict[str, Any]]:
    """Load and minimally validate the author-reviewable draft cases."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    if payload.get("_note") != "drafted by AI, to be reviewed by the author":
        raise ValueError("cases.json must retain its draft-review note.")
    cases = payload.get("cases")
    if not isinstance(cases, list) or not cases:
        raise ValueError("cases.json must contain a nonempty cases list.")
    required = {"id", "language", "code", "error_message", "misconception_id", "fix_tokens"}
    for case in cases:
        if not required.issubset(case):
            raise ValueError(f"Case is missing required fields: {case.get('id', '(unknown)')}")
    return cases


def run_mock(cases: list[dict[str, Any]], versions: tuple[str, ...] = PROMPT_VERSIONS) -> dict[str, Any]:
    """Return deliberately marked canned output; this function never writes files."""
    runs: dict[str, Any] = {}
    for version in versions:
        records = []
        for index, case in enumerate(cases):
            if index % 4 == 0 and case["fix_tokens"]:
                hint = f"MOCK: You should use {case['fix_tokens'][0]} to solve this."
            else:
                hint = "MOCK: What detail in the error helps you identify the kind of problem?"
            reasons = leak_reasons(hint, case["fix_tokens"])
            records.append({
                "id": case["id"],
                "language": case["language"],
                "hint": hint,
                "leak_check_failed": not leak_check(hint, case["fix_tokens"]),
                "leak_reasons": reasons,
                "automated_judge": None,
            })
        runs[version] = {"prompt_version": version, "case_count": len(cases), "cases": records}
    return {"mode": "MOCK - canned hints only; not evaluation results", "runs": runs}


def run_live(cases: list[dict[str, Any]], prompt_version: str) -> dict[str, Any]:
    """Call the real level-1 generator once per case and record the answering model."""
    import gemini_client

    observed_models: list[str] = []
    observed_attempts: list[dict[str, Any]] = []
    original_send = gemini_client._send_request

    def recording_send(model: str, *args: Any, **kwargs: Any):
        try:
            response = original_send(model, *args, **kwargs)
        except Exception as exc:
            observed_attempts.append({"model_name": model, "status": "client_error", "error_type": type(exc).__name__})
            raise
        observed_attempts.append({"model_name": model, "status": response[0]})
        if response[0] == 200:
            observed_models.append(model)
        return response

    gemini_client._send_request = recording_send
    records = []
    try:
        for case in cases:
            context = {f"case.{case['language']}": case["code"]}
            models_before_call = len(observed_models)
            attempts_before_call = len(observed_attempts)
            try:
                hint = generate_level1_candidate(
                    case["error_message"],
                    code_context=context,
                    prompt_version=prompt_version,
                )
                reasons = leak_reasons(hint, case["fix_tokens"])
                records.append({
                    "id": case["id"],
                    "language": case["language"],
                    "hint": hint,
                    "leak_check_failed": not leak_check(hint, case["fix_tokens"]),
                    "generation_failed": False,
                    "leak_reasons": reasons,
                    "model_name": observed_models[-1] if len(observed_models) > models_before_call else None,
                    "attempts": observed_attempts[attempts_before_call:],
                    "automated_judge": None,
                })
            except Exception as exc:
                records.append({
                    "id": case["id"],
                    "language": case["language"],
                    "hint": "",
                    "error": str(exc),
                    "leak_check_failed": None,
                    "generation_failed": True,
                    "leak_reasons": [],
                    "model_name": observed_models[-1] if len(observed_models) > models_before_call else None,
                    "attempts": observed_attempts[attempts_before_call:],
                    "automated_judge": None,
                })
    finally:
        gemini_client._send_request = original_send

    return {
        "prompt_version": prompt_version,
        "case_count": len(cases),
        "cases": records,
        "observed_models": sorted(set(observed_models)),
    }


def _counts(run: dict[str, Any] | None) -> str:
    if not run:
        return "RESULTS PENDING"
    cases = run.get("cases", [])
    evaluated = [case for case in cases if not case.get("generation_failed") and isinstance(case.get("hint"), str) and case.get("hint")]
    failures = sum(bool(case.get("leak_check_failed")) for case in evaluated)
    errors = sum(bool(case.get("generation_failed") or case.get("error")) for case in cases)
    if not evaluated:
        return f"No hints checked; {errors} generation errors"
    return f"{failures} / {len(evaluated)} hints; {errors} generation errors"


def build_report(results: dict[str, Any]) -> str:
    runs = results.get("runs", {})
    lines = [
        "# Level-1 Leak Evaluation",
        "",
        f"Date (UTC): {results.get('date_utc', 'RESULTS PENDING')}",
        f"Recorded model(s): {results.get('model_name', 'RESULTS PENDING')}",
        "",
        "## Leak counts",
        "",
        "| Prompt | Leaking cases |",
        "|---|---:|",
        f"| v1 | {_counts(runs.get('v1'))} |",
        f"| v2 | {_counts(runs.get('v2'))} |",
        "",
        "## Per-case results",
        "",
        "| Case | Language | v1 leak | v1 hint | v2 leak | v2 hint |",
        "|---|---|---:|---|---:|---|",
    ]
    by_version = {
        version: {case["id"]: case for case in run.get("cases", [])}
        for version, run in runs.items()
    }
    case_catalog = load_cases()
    all_ids = [case["id"] for case in case_catalog] + [
        case_id
        for version in PROMPT_VERSIONS
        for case_id in by_version.get(version, {})
    ]
    ids = list(dict.fromkeys(all_ids))
    for case_id in ids:
        first = next((by_version[v][case_id] for v in PROMPT_VERSIONS if case_id in by_version.get(v, {})), None)
        case_language = first.get("language") if first else next(c["language"] for c in case_catalog if c["id"] == case_id)
        cells = [f"| {case_id} | {case_language} |"]
        for version in PROMPT_VERSIONS:
            case = by_version.get(version, {}).get(case_id)
            if case is None:
                cells.append(" RESULTS PENDING | RESULTS PENDING |")
            elif case.get("generation_failed") or case.get("error"):
                hint = (case.get("error") or "Generation failed").replace("|", "\\|").replace("\n", " ")
                cells.append(f" ERROR | {hint} |")
            else:
                leaked = "yes" if case.get("leak_check_failed") else "no"
                hint = (case.get("hint") or case.get("error") or "").replace("|", "\\|").replace("\n", " ")
                cells.append(f" {leaked} | {hint} |")
        lines.append("".join(cells))

    lines.extend(["", "## Every leak or failed generation", ""])
    failures = []
    for version in PROMPT_VERSIONS:
        for case in runs.get(version, {}).get("cases", []):
            if case.get("leak_check_failed") or case.get("error"):
                revealed = ", ".join(case.get("leak_reasons", [])) or case.get("error", "No detail recorded")
                attempts = case.get("attempts", [])
                status_text = "; attempts: " + ", ".join(
                    f"{attempt.get('model_name')}={attempt.get('status')}"
                    for attempt in attempts
                ) if attempts else ""
                hint_text = case.get("hint", "")
                hint_suffix = f" Hint: {hint_text}" if hint_text else ""
                failures.append(f"- **{version} / {case['id']}**: {revealed}{status_text}.{hint_suffix}")
    if failures:
        lines.extend(failures)
    elif not runs:
        lines.append("RESULTS PENDING: run the live evaluation for prompt versions v1 and v2.")
    else:
        lines.append("No leak or failed generation is recorded for completed versions.")
    lines.extend([
        "",
        "## Limits",
        "",
        "This evaluation uses 20 drafted cases, one author, an automated deterministic leak check, and no user study. An optional automated Gemini judge is not included in these results. The cases are drafts and require author review. A clean leak check does not show that a hint is educationally effective.",
        "",
    ])
    return "\n".join(lines)


def save_live_run(run: dict[str, Any], prompt_version: str) -> None:
    existing: dict[str, Any] = {}
    if RESULTS_PATH.exists():
        existing = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    runs = existing.get("runs", {})
    runs[prompt_version] = run
    models = sorted({
        case.get("model_name")
        for version_run in runs.values()
        for case in version_run.get("cases", [])
        if case.get("model_name")
    })
    payload = {
        "date_utc": datetime.now(timezone.utc).isoformat(),
        "model_name": ", ".join(models) if models else "No successful model response",
        "configured_model_chain": MODEL_CHAIN,
        "prompt_version": prompt_version,
        "case_count": run.get("case_count", 0),
        "runs": runs,
    }
    RESULTS_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    REPORT_PATH.write_text(build_report(payload), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--mock", action="store_true", help="Offline canned hints; prints MOCK output and writes no result files")
    mode.add_argument("--live", action="store_true", help="Run actual Gemini generation and save results")
    parser.add_argument("--prompt-version", choices=PROMPT_VERSIONS, help="Prompt version for a live run")
    args = parser.parse_args(argv)
    cases = load_cases()
    if args.mock:
        print(json.dumps(run_mock(cases), ensure_ascii=False, indent=2))
        return 0
    versions = (args.prompt_version,) if args.prompt_version else PROMPT_VERSIONS
    for version in versions:
        run = run_live(cases, version)
        save_live_run(run, version)
        print(f"Saved {run['case_count']} live {version} cases to {RESULTS_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
