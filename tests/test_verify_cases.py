import unittest

from eval.verify_cases import verify_case


class VerifyCasesTests(unittest.TestCase):
    def test_two_matching_snippets_and_one_mismatch(self):
        python_match = {
            "id": "py_name_error",
            "language": "python",
            "code": "subtotal = 5\nprint(total)",
            "error_message": "NameError: name 'total' is not defined",
        }
        js_match = {
            "id": "js_string_number",
            "language": "javascript",
            "code": "const age = '12'; console.log(age + 1);",
            "error_message": "The result is '121' instead of 13",
        }
        known_bad = {
            **python_match,
            "error_message": "TypeError: this snippet should raise a different error",
        }

        self.assertEqual(verify_case(python_match)["status"], "MATCH")
        js_result = verify_case(js_match)
        if js_result["status"] == "SKIPPED":
            self.skipTest("Node.js is not installed")
        self.assertEqual(js_result["status"], "MATCH")
        self.assertEqual(verify_case(known_bad)["status"], "MISMATCH")


if __name__ == "__main__":
    unittest.main()
