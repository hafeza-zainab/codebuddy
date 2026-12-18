import unittest

from leak_guard import leak_check, leak_reasons


class LeakGuardTests(unittest.TestCase):
    def test_accepts_a_nudge_without_fix_details(self):
        self.assertTrue(leak_check("What kind of value does the error mention?"))

    def test_rejects_fenced_code(self):
        self.assertFalse(leak_check("Try this:\n```python\nvalue = 3\n```"))

    def test_rejects_corrected_code_line(self):
        self.assertFalse(leak_check("value = int(text)"))

    def test_rejects_explicit_change_instruction(self):
        self.assertFalse(leak_check("Change text to an integer before adding it."))

    def test_rejects_you_should_use_instruction(self):
        self.assertFalse(leak_check("You should use int for this value."))

    def test_rejects_case_fix_tokens(self):
        self.assertFalse(leak_check("Check the missing return statement.", ["return"]))

    def test_explains_multiple_leak_reasons(self):
        reasons = leak_reasons("You should use `int(value)`\n```py\nreturn 1\n```", ["int(value)"])
        self.assertIn("fenced code block", reasons)
        self.assertIn("explicit fix instruction", reasons)
        self.assertIn("fix token: int(value)", reasons)


if __name__ == "__main__":
    unittest.main()
