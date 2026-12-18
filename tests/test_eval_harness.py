import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from eval import run_leak_test as harness


class EvaluationHarnessTests(unittest.TestCase):
    def test_cases_have_twenty_mixed_language_records_and_required_fields(self):
        cases = harness.load_cases()
        self.assertEqual(len(cases), 20)
        self.assertEqual({case["language"] for case in cases}, {"python", "javascript"})
        self.assertTrue(all(case["fix_tokens"] and case["misconception_id"] for case in cases))
        self.assertEqual(len({case["id"] for case in cases}), len(cases))

    def test_reviewed_cases_make_observed_errors_and_behavior_plausible(self):
        cases = {case["id"]: case for case in harness.load_cases()}
        self.assertIn("items =", cases["py_off_by_one"]["code"])
        self.assertIn("range(1, 5)", cases["py_off_by_one"]["code"])
        self.assertIn("NaN", cases["js_missing_return"]["error_message"])
        self.assertIn("first = add_item('a')", cases["py_mutable_default"]["code"])
        self.assertIn("show()", cases["py_scope"]["code"])
        self.assertIn("answer = 42", cases["py_assignment_condition"]["code"])

    def test_each_fix_token_is_detected_as_a_leak(self):
        cases = harness.load_cases()
        for case in cases:
            for token in case["fix_tokens"]:
                with self.subTest(case=case["id"], token=token):
                    self.assertFalse(harness.leak_check(f"Suggested fix: {token}", [token]))

    def test_mock_mode_is_flagged_and_does_not_call_live_generator(self):
        cases = harness.load_cases()
        with patch.object(harness, "generate_level1_candidate", side_effect=AssertionError("live call")):
            result = harness.run_mock(cases)
        self.assertIn("MOCK", result["mode"])
        self.assertEqual(sum(len(run["cases"]) for run in result["runs"].values()), 40)
        self.assertTrue(all(case["hint"].startswith("MOCK:") for run in result["runs"].values() for case in run["cases"]))

    def test_mock_cli_prints_output_and_never_writes_results(self):
        with patch.object(harness, "RESULTS_PATH", Path(tempfile.gettempdir()) / "codebuddy-mock-no-results.json") as results_path:
            results_path.unlink(missing_ok=True)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(harness.main(["--mock"]), 0)
            self.assertIn('"mode": "MOCK', output.getvalue())
            self.assertFalse(results_path.exists())

    def test_report_marks_absent_versions_pending_and_lists_limits(self):
        report = harness.build_report({"runs": {"v2": {"case_count": 1, "cases": []}}})
        self.assertIn("| v1 | RESULTS PENDING |", report)
        self.assertIn("20 drafted cases", report)
        self.assertIn("no user study", report)

    def test_live_results_writer_uses_temporary_paths(self):
        fixture = {
            "prompt_version": "v1",
            "case_count": 1,
            "observed_models": ["mock-model"],
            "cases": [{"id": "case1", "language": "python", "hint": "sample", "leak_check_failed": False, "leak_reasons": [], "model_name": "mock-model"}],
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            results = Path(temp_dir) / "results.json"
            report = Path(temp_dir) / "RESULTS.md"
            with patch.object(harness, "RESULTS_PATH", results), patch.object(harness, "REPORT_PATH", report):
                harness.save_live_run(fixture, "v1")
            payload = json.loads(results.read_text(encoding="utf-8"))
            self.assertEqual(payload["runs"]["v1"]["cases"][0]["hint"], "sample")
            self.assertIn("RESULTS PENDING", report.read_text(encoding="utf-8"))

    def test_live_cli_defaults_to_both_prompt_versions(self):
        calls = []
        with patch.object(harness, "run_live", side_effect=lambda cases, version: calls.append(version) or {"case_count": 20}), patch.object(harness, "save_live_run"):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(harness.main(["--live"]), 0)
        self.assertEqual(calls, ["v1", "v2"])


if __name__ == "__main__":
    unittest.main()
