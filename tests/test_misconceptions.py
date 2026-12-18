import unittest
from unittest.mock import patch

import debug_mode
from misconceptions import MISCONCEPTIONS


NAME_ERROR = "Traceback (most recent call last):\n  File \"sample.py\", line 2\nNameError: name 'user' is not defined"


class MisconceptionLabelTests(unittest.TestCase):
    def test_valid_model_id_is_rendered_after_hint(self):
        with patch.object(
            debug_mode,
            "generate_text",
            return_value="Check the value's origin.\nMISCONCEPTION_ID: wrong_variable",
        ):
            result = debug_mode.debug_error(NAME_ERROR, 1, api_key="mock-key")

        self.assertEqual(
            result,
            "Check the value's origin.\n\nLikely misconception: Wrong or undefined variable - "
            "A small spelling difference or a missing definition can make a name unavailable.",
        )
        self.assertNotIn("MISCONCEPTION_ID", result)

    def test_invalid_model_id_uses_error_type_mapping(self):
        error = "Traceback (most recent call last):\n  File \"sample.py\", line 2\nKeyError: 'email'"
        with patch.object(debug_mode, "generate_text", return_value="Look at the lookup.\nMISCONCEPTION_ID: made_up"):
            result = debug_mode.debug_error(error, 2, api_key="mock-key")

        self.assertIn("Likely misconception: Missing dictionary key -", result)
        self.assertNotIn("made_up", result)

    def test_unavailable_gemini_uses_error_type_mapping(self):
        error = "TypeError: cannot combine text and integer"
        with patch.object(debug_mode, "generate_text", side_effect=RuntimeError("Gemini is busy")):
            result = debug_mode.debug_error(error, 1, api_key="mock-key")

        self.assertIn("I couldn't generate a live debugging hint", result)
        self.assertIn("Likely misconception: String versus number confusion -", result)

    def test_unmapped_error_type_uses_not_sure(self):
        with patch.object(debug_mode, "generate_text", side_effect=RuntimeError("offline")):
            result = debug_mode.debug_error("OddError: unknown", 1, api_key="mock-key")

        self.assertIn("Likely misconception: Not sure -", result)

    def test_taxonomy_has_about_twelve_plain_language_entries(self):
        self.assertGreaterEqual(len(MISCONCEPTIONS), 12)
        self.assertTrue(all(len(item["explanation"].split()) < 30 for item in MISCONCEPTIONS.values()))


if __name__ == "__main__":
    unittest.main()
