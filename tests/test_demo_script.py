import unittest

from demo_script import DEMO_STEPS, SAMPLE_NOTE


class GuidedDemoTests(unittest.TestCase):
    def test_demo_adds_all_four_v11_features_before_closing(self):
        panels = [step.get("feature_panel") for step in DEMO_STEPS if step.get("feature_panel")]
        self.assertEqual(panels, ["whats_new", "evaluation"])
        self.assertIn("Likely misconception:", DEMO_STEPS[8]["response"])
        self.assertIn("leak guard rejected", DEMO_STEPS[9]["response"])
        self.assertTrue(DEMO_STEPS[-1]["caption"].startswith("The closing message"))

    def test_new_sample_is_explicitly_not_a_live_model_call(self):
        self.assertIn("not a live model call", DEMO_STEPS[9]["response"])
        self.assertIn("recorded sample responses", SAMPLE_NOTE)

    def test_feature_captions_match_the_visible_panel_and_pending_evaluation(self):
        whats_new = next(step for step in DEMO_STEPS if step.get("feature_panel") == "whats_new")
        evaluation = next(step for step in DEMO_STEPS if step.get("feature_panel") == "evaluation")
        self.assertIn("What's new panel", whats_new["caption"])
        self.assertIn("NEW", whats_new["caption"])
        self.assertIn("pending results", evaluation["caption"])

    def test_closing_keeps_its_original_audio_clip_mapping(self):
        self.assertEqual(DEMO_STEPS[-1]["narration_step"], 9)

    def test_every_step_has_a_caption_and_string_response(self):
        self.assertTrue(all(step.get("caption") and isinstance(step.get("response"), str) for step in DEMO_STEPS))


if __name__ == "__main__":
    unittest.main()
