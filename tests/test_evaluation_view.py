import json
import tempfile
import unittest
from pathlib import Path

from evaluation_view import case_rows, evaluation_failures, evaluation_summary, load_evaluation_results


class EvaluationViewTests(unittest.TestCase):
    def test_missing_file_is_pending(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            self.assertIsNone(load_evaluation_results(Path(temp_dir) / "missing.json"))

    def test_saved_results_are_summarized_without_inventing_counts(self):
        payload = {
            "runs": {
                "v1": {"cases": [{"id": "case1", "language": "python", "hint": "leak", "leak_check_failed": True, "leak_reasons": ["fix token: answer"], "model_name": "test"}]},
                "v2": {"cases": [{"id": "case1", "language": "python", "hint": "nudge", "leak_check_failed": False, "leak_reasons": [], "model_name": "test"}]},
            }
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "results.json"
            path.write_text(json.dumps(payload), encoding="utf-8")
            results = load_evaluation_results(path)
        self.assertEqual(evaluation_summary(results), [
            {"Prompt": "v1", "Cases": 1, "Leaks": 1},
            {"Prompt": "v2", "Cases": 1, "Leaks": 0},
        ])
        self.assertEqual(case_rows(results)[0]["v2 hint"], "nudge")
        failures = evaluation_failures(results)
        self.assertEqual(len(failures), 1)
        self.assertEqual(failures[0]["What was revealed"], "fix token: answer")


if __name__ == "__main__":
    unittest.main()
