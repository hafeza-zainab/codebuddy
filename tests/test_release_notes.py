import unittest

from release_notes import RELEASES, VERSION, latest_version, parse_changelog


class ReleaseNotesTests(unittest.TestCase):
    def test_parser_returns_all_versions_newest_first(self):
        releases = parse_changelog("# Changelog\n\n## [2.0.0] - today\n### Added\n- New\n\n## [1.0.0] - yesterday\n### Fixed\n- Old\n")
        self.assertEqual([item["version"] for item in releases], ["2.0.0", "1.0.0"])
        self.assertEqual(releases[0]["sections"]["Added"], "- New")

    def test_parser_preserves_every_changelog_release(self):
        self.assertEqual([item["version"] for item in RELEASES], ["1.1.0", "1.0.0"])

    def test_app_version_is_top_changelog_version(self):
        self.assertEqual(VERSION, RELEASES[0]["version"])
        self.assertEqual(latest_version(RELEASES), "1.1.0")

    def test_empty_changelog_has_no_latest_version(self):
        with self.assertRaises(ValueError):
            latest_version([])


if __name__ == "__main__":
    unittest.main()
