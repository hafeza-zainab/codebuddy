import unittest
from unittest.mock import patch

import debug_mode


ERROR = "NameError: name 'user' is not defined"
SAFE = "What part of the error helps you identify the kind of problem?"
LEAK = "You should use `user` instead."


class DebugLeakGuardTests(unittest.TestCase):
    def test_safe_first_response_is_returned_without_retry(self):
        with patch.object(debug_mode, "generate_text", return_value=SAFE + "\nMISCONCEPTION_ID: wrong_variable") as client:
            result = debug_mode.debug_error(ERROR, 1, api_key="mock", fix_tokens=["missing_name"])
        self.assertEqual(client.call_count, 1)
        self.assertTrue(result.startswith(SAFE))

    def test_leak_regenerates_once_and_returns_safe_retry(self):
        with patch.object(
            debug_mode,
            "generate_text",
            side_effect=[LEAK + "\nMISCONCEPTION_ID: wrong_variable", SAFE + "\nMISCONCEPTION_ID: wrong_variable"],
        ) as client:
            result = debug_mode.debug_error(ERROR, 1, api_key="mock", fix_tokens=["user"])
        self.assertEqual(client.call_count, 2)
        self.assertTrue(result.startswith(SAFE))

    def test_two_leaks_fall_back_to_safe_misconception_nudge(self):
        with patch.object(
            debug_mode,
            "generate_text",
            side_effect=[LEAK + "\nMISCONCEPTION_ID: wrong_variable", LEAK + "\nMISCONCEPTION_ID: wrong_variable"],
        ) as client:
            result = debug_mode.debug_error(ERROR, 1, api_key="mock", fix_tokens=["user"])
        self.assertEqual(client.call_count, 2)
        self.assertIn("This may involve wrong or undefined variable.", result)
        self.assertNotIn("You should use", result)

    def test_fallback_nudge_does_not_repeat_fix_token_from_misconception_name(self):
        error = "TypeError: unsupported operation"
        with patch.object(
            debug_mode,
            "generate_text",
            side_effect=[
                "You should use another value.\nMISCONCEPTION_ID: missing_return",
                "You should use return.\nMISCONCEPTION_ID: missing_return",
            ],
        ):
            result = debug_mode.debug_error(error, 1, api_key="mock", fix_tokens=["return"])
        hint = result.split("\n\nLikely misconception:", 1)[0]
        self.assertNotIn("return", hint.casefold())
        self.assertTrue(debug_mode.leak_check(hint, ["return"]))

    def test_prompt_versions_are_selectable(self):
        with patch.object(debug_mode, "generate_text", return_value=SAFE + "\nMISCONCEPTION_ID: wrong_variable") as client:
            debug_mode.generate_level1_candidate(ERROR, api_key="mock", prompt_version="v1")
            debug_mode.generate_level1_candidate(ERROR, api_key="mock", prompt_version="v2")
        prompts = [call.args[1] for call in client.call_args_list]
        self.assertIn("one reflective question", prompts[0])
        self.assertIn("one short plain-language observation", prompts[1])

    def test_invalid_prompt_version_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "v1 or v2"):
            debug_mode.generate_level1_candidate(ERROR, api_key="mock", prompt_version="v3")


if __name__ == "__main__":
    unittest.main()
