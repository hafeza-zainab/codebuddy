import tempfile
import unittest
from pathlib import Path

from tools.build_writeup import END, START, build_writeup, render_evaluation


class BuildWriteupTests(unittest.TestCase):
    def test_missing_results_stays_pending(self):
        self.assertEqual(render_evaluation(None), "RESULTS PENDING")

    def test_rendered_counts_and_failures_come_from_supplied_results(self):
        results = {
            "date_utc": "2030-01-01T00:00:00+00:00",
            "model_name": "test-model",
            "runs": {
                "v1": {"cases": [{"id": "a", "leak_check_failed": True, "leak_reasons": ["fenced code block"], "hint": "sample block"}]},
                "v2": {"cases": [{"id": "a", "leak_check_failed": False, "leak_reasons": [], "hint": "safe sample"}]},
            },
        }
        rendered = render_evaluation(results)
        self.assertIn("| v1 | 1 | 1 |", rendered)
        self.assertIn("| v1 | 1 | 1 | 0 |", rendered)
        self.assertIn("| v2 | 1 | 0 | 0 |", rendered)
        self.assertIn("v1 / a: fenced code block", rendered)

    def test_generation_errors_are_not_reported_as_zero_leaks_over_cases(self):
        results = {"runs": {"v1": {"case_count": 2, "cases": [
            {"id": "a", "hint": "", "error": "busy", "generation_failed": True, "leak_check_failed": None},
            {"id": "b", "hint": "", "error": "busy", "generation_failed": True, "leak_check_failed": None},
        ]}}}
        rendered = render_evaluation(results)
        self.assertIn("| v1 | 0 | 0 | 2 |", rendered)
        self.assertNotIn("| v1 | 2 | 0 |", rendered)

    def test_build_updates_only_between_markers(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            writeup = root / "writeup.md"
            writeup.write_text(f"before\n{START}\nold\n{END}\nafter\n", encoding="utf-8")
            results = root / "missing.json"
            build_writeup(results, writeup)
            content = writeup.read_text(encoding="utf-8")
        self.assertIn("before\n", content)
        self.assertIn("RESULTS PENDING", content)
        self.assertTrue(content.endswith("after\n"))


if __name__ == "__main__":
    unittest.main()
