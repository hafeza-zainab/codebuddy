"""Run the reviewed eval snippets and compare their observed behavior to the case notes."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CASES_PATH = ROOT / "eval" / "cases.json"
REPORT_PATH = ROOT / "eval" / "verify_report.md"
TIMEOUT_SECONDS = 5


def _tail(handle: Any, limit: int = 8192) -> str:
    handle.flush()
    handle.seek(0, 2)
    size = handle.tell()
    handle.seek(max(0, size - limit))
    return handle.read().decode("utf-8", errors="replace")


def run_snippet(case: dict[str, Any], timeout: int = TIMEOUT_SECONDS) -> dict[str, Any]:
    """Execute exactly the case code in a bounded subprocess; no shell is involved."""
    language = case.get("language")
    code = case.get("code")
    if not isinstance(code, str) or language not in {"python", "javascript"}:
        return {"status": "MISMATCH", "detail": "Unsupported language or missing code."}

    if language == "python":
        command = [sys.executable, "-I", "-u", "-c", code]
        stdin = "12\n" if case.get("id") == "py_type_concat" else ""
    else:
        node = shutil.which("node")
        if not node:
            return {"status": "SKIPPED", "detail": "Node.js is not installed."}
        command = [node, "-e", code]
        stdin = ""

    try:
        with tempfile.TemporaryFile() as stdout_file, tempfile.TemporaryFile() as stderr_file:
            try:
                completed = subprocess.run(
                    command,
                    input=stdin,
                    text=True,
                    stdout=stdout_file,
                    stderr=stderr_file,
                    timeout=timeout,
                    check=False,
                    shell=False,
                )
                timed_out = False
                return_code = completed.returncode
            except subprocess.TimeoutExpired:
                timed_out = True
                return_code = None
            stdout = _tail(stdout_file)
            stderr = _tail(stderr_file)
    except OSError as exc:
        return {"status": "MISMATCH", "detail": f"Could not run snippet: {type(exc).__name__}."}

    observed = stderr.strip().splitlines()
    error_line = next(
        (line.strip() for line in observed if re.match(r"^[A-Za-z]+(?:Error|Exception|SyntaxError):", line.strip())),
        "",
    )
    return {
        "timed_out": timed_out,
        "return_code": return_code,
        "stdout": stdout,
        "stderr": stderr,
        "error_line": error_line,
    }


def verify_case(case: dict[str, Any], timeout: int = TIMEOUT_SECONDS) -> dict[str, Any]:
    result = run_snippet(case, timeout=timeout)
    if result.get("status") in {"SKIPPED", "MISMATCH"}:
        return result

    expected = str(case.get("error_message", ""))
    error_match = re.search(r"(?:^|\n)([A-Za-z]+(?:Error|Exception)|SyntaxError):\s*([^\n;]+)", expected)
    if error_match:
        expected_type, expected_message = error_match.groups()
        expected_message = expected_message.split(" at ", 1)[0].strip()
        actual = result.get("error_line", "")
        actual_match = re.match(r"^([A-Za-z]+(?:Error|Exception)|SyntaxError):\s*(.*)$", actual)
        matches = bool(
            actual_match
            and actual_match.group(1) == expected_type
            and expected_message.casefold() in actual_match.group(2).casefold()
        )
        result["status"] = "MATCH" if matches else "MISMATCH"
        result["detail"] = f"Expected {expected_type}: {expected_message}; observed {actual or 'no exception'}."
        return result

    case_id = case.get("id")
    output = result.get("stdout", "")
    if case_id in {"py_loop", "js_loop"}:
        matches = result.get("timed_out") and output.count("0") >= 2
        observed_text = "timed out while printing 0 repeatedly" if matches else "did not show repeated output before timeout"
    elif case_id == "py_mutable_default":
        matches = "['a', 'b']" in output
        observed_text = output.strip() or "no visible output"
    elif case_id == "js_string_number":
        matches = "121" in output
        observed_text = output.strip() or "no visible output"
    elif case_id == "js_equality":
        matches = "yes" in output
        observed_text = output.strip() or "no visible output"
    elif case_id == "js_missing_return":
        matches = "NaN" in output
        observed_text = output.strip() or "no visible output"
    elif case_id == "js_function_call":
        matches = "function" in output.casefold() and "greet" in output.casefold()
        observed_text = output.strip() or "no visible output"
    elif case_id == "js_shared_reference":
        # The snippet changes the shared array but never prints or asserts its value.
        matches = False
        observed_text = "no visible output; the stated reference behavior is not observable"
    else:
        matches = False
        observed_text = output.strip() or "no visible output"

    result["status"] = "MATCH" if matches else "MISMATCH"
    result["detail"] = f"Expected behavior: {expected} Observed: {observed_text}."
    return result


def verify_all(cases: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {"id": case.get("id", "unknown"), "language": case.get("language", ""), **verify_case(case)}
        for case in cases
    ]


def render_report(results: list[dict[str, Any]]) -> str:
    lines = [
        "# Evaluation case verification",
        "",
        "Each reviewed snippet was executed in a subprocess with a five-second timeout and no shell. "
        "The verifier only runs the code stored in eval/cases.json; it does not add imports or network calls.",
        "",
        "| Case | Language | Result | Observed check |",
        "|---|---|---|---|",
    ]
    for result in results:
        detail = str(result.get("detail", "")).replace("|", "\\|").replace("\n", " ")
        lines.append(f"| {result['id']} | {result['language']} | {result['status']} | {detail} |")
    lines.extend(["", "Mismatches are listed for author review; this script never edits eval/cases.json."])
    return "\n".join(lines) + "\n"


def main() -> int:
    data = json.loads(CASES_PATH.read_text(encoding="utf-8"))
    results = verify_all(data.get("cases", []))
    REPORT_PATH.write_text(render_report(results), encoding="utf-8")
    print("| Case | Language | Result | Detail |")
    print("|---|---|---|---|")
    for result in results:
        print(f"| {result['id']} | {result['language']} | {result['status']} | {result.get('detail', '')} |")
    print(f"Report written to {REPORT_PATH}")
    return 1 if any(result["status"] == "MISMATCH" for result in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
