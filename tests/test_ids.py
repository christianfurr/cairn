"""Ids come from the highest existing filename, never from a counter.

DESIGN.md accepts the collision risk on purpose: there is no counter file, so
there is no state to corrupt, and a deleted issue must never have its id handed
out again.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import CairnTestCase, issue_text  # noqa: E402


class IdDerivationTests(CairnTestCase):

    def new(self, title):
        return self.cairn("new", title, "--acceptance", "Done.").stdout.split()[0]

    def test_the_first_id_is_zero_padded_to_three(self):
        self.assertEqual(self.new("Alpha"), "CN-001")
        self.assertEqual(self.issue_path("CN-001").name, "CN-001-alpha.md")

    def test_ids_increment_by_one(self):
        self.assertEqual([self.new("Alpha"), self.new("Beta"), self.new("Gamma")],
                         ["CN-001", "CN-002", "CN-003"])

    def test_the_next_id_comes_from_the_highest_filename(self):
        self.write_issue("CN-042-hand-written.md",
                         issue_text(id="CN-042", title="Hand written"))
        self.write_issue("CN-007-lower.md", issue_text(id="CN-007", title="Lower"))
        self.assertEqual(self.new("After"), "CN-043")

    def test_deleting_a_middle_issue_does_not_reuse_its_id(self):
        self.new("Alpha")
        self.new("Beta")
        self.new("Gamma")
        self.issue_path("CN-002").unlink()
        self.assertEqual(self.new("Delta"), "CN-004")
        self.assertEqual([p.name for p in sorted(self.issues.glob("*.md"))],
                         ["CN-001-alpha.md", "CN-003-gamma.md", "CN-004-delta.md"])

    def test_deleting_the_highest_issue_does_reuse_its_id(self):
        """Documented consequence of filename derivation, not an accident."""
        self.new("Alpha")
        self.new("Beta")
        self.issue_path("CN-002").unlink()
        self.assertEqual(self.new("Gamma"), "CN-002")

    def test_ids_restart_after_every_issue_is_deleted(self):
        self.new("Alpha")
        self.new("Beta")
        for path in sorted(self.issues.glob("*.md")):
            path.unlink()
        self.assertEqual(self.new("Fresh"), "CN-001")

    def test_a_three_digit_id_keeps_growing_past_ninety_nine(self):
        self.write_issue("CN-099-high.md", issue_text(id="CN-099", title="High"))
        self.assertEqual(self.new("Next"), "CN-100")

    def test_only_cn_prefixed_filenames_feed_the_derivation(self):
        self.new("Alpha")
        (self.issues / "notes-500.md").write_text("not an issue\n")
        self.assertEqual(self.new("Beta"), "CN-002")

    def test_the_id_field_matches_the_filename_prefix(self):
        key = self.new("Alpha")
        self.assertIn("id: %s\n" % key, self.read(self.issue_path(key)))

    def test_the_slug_carries_no_meaning_and_can_be_renamed(self):
        self.new("Alpha")
        path = self.issue_path("CN-001")
        path.rename(path.parent / "CN-001-something-entirely-different.md")
        done = self.cairn("show", "1")
        self.assertIn("id: CN-001", done.stdout)
        self.assertEqual(self.cairn("check").returncode, 0)

    def test_a_slugless_filename_is_accepted(self):
        self.write_issue("CN-005.md", issue_text(id="CN-005", title="Bare"))
        self.assertEqual(self.cairn("check").returncode, 0)
        self.assertEqual(self.new("After"), "CN-006")


if __name__ == "__main__":
    unittest.main()
