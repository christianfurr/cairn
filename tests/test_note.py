"""note appends a dated bullet under ## Notes and disturbs nothing else."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import CairnTestCase, issue_text, today  # noqa: E402


class NoteTests(CairnTestCase):

    def seed(self, body):
        self.text = issue_text(body=body)
        self.path = self.write_issue("CN-001-alpha.md", self.text)
        return self.path

    def after(self):
        return self.read(self.path)

    def test_note_creates_the_heading_when_the_body_is_empty(self):
        self.seed("\n")
        self.cairn("note", "1", "First finding")
        self.assertEqual(self.body_of(self.after()),
                         "\n## Notes\n\n- %s First finding\n" % today())

    def test_note_creates_the_heading_after_existing_prose(self):
        self.seed("\nContext the planner wrote.\n")
        self.cairn("note", "1", "First finding")
        self.assertEqual(self.body_of(self.after()),
                         "\nContext the planner wrote.\n\n## Notes\n\n"
                         "- %s First finding\n" % today())

    def test_note_reuses_an_existing_heading(self):
        self.seed("\n## Notes\n\n- 2026-08-01 Older.\n")
        self.cairn("note", "1", "Newer")
        after = self.after()
        self.assertEqual(after.count("## Notes"), 1)
        self.assertEqual(self.body_of(after),
                         "\n## Notes\n\n- 2026-08-01 Older.\n- %s Newer\n" % today())

    def test_note_appends_after_the_last_bullet(self):
        self.seed("\n## Notes\n\n- 2026-08-01 One.\n- 2026-08-02 Two.\n")
        self.cairn("note", "1", "Three")
        self.assertEqual(self.body_of(self.after()),
                         "\n## Notes\n\n- 2026-08-01 One.\n- 2026-08-02 Two.\n"
                         "- %s Three\n" % today())

    def test_note_inserts_before_a_following_heading(self):
        self.seed("\n## Notes\n\n- 2026-08-01 One.\n\n## Afterwards\n\nTail prose.\n")
        self.cairn("note", "1", "Two")
        self.assertEqual(self.body_of(self.after()),
                         "\n## Notes\n\n- 2026-08-01 One.\n- %s Two\n"
                         "\n## Afterwards\n\nTail prose.\n" % today())

    def test_note_adds_a_blank_line_under_a_bare_heading(self):
        self.seed("\n## Notes\n")
        self.cairn("note", "1", "First")
        self.assertEqual(self.body_of(self.after()),
                         "\n## Notes\n\n- %s First\n" % today())

    def test_note_does_not_disturb_prose_above_the_heading(self):
        self.seed("\nContext line one.\n\nContext line two.\n\n## Notes\n\n- 2026-08-01 A.\n")
        self.cairn("note", "1", "B")
        after = self.after()
        self.assertTrue(self.body_of(after).startswith(
            "\nContext line one.\n\nContext line two.\n\n## Notes\n"))
        self.assertIn("- 2026-08-01 A.\n- %s B\n" % today(), after)

    def test_note_leaves_the_frontmatter_byte_identical(self):
        self.seed("\nContext.\n")
        self.cairn("note", "1", "Anything")
        self.assertEqual(self.frontmatter(self.text), self.frontmatter(self.after()))

    def test_the_bullet_carries_today(self):
        self.seed("\n")
        self.cairn("note", "1", "Dated")
        self.assertIn("- %s Dated" % today(), self.after())

    def test_note_strips_surrounding_whitespace_from_the_text(self):
        self.seed("\n")
        self.cairn("note", "1", "   padded   ")
        self.assertIn("- %s padded\n" % today(), self.after())

    def test_repeated_notes_stack_in_order(self):
        self.seed("\n")
        self.cairn("note", "1", "One")
        self.cairn("note", "1", "Two")
        self.cairn("note", "1", "Three")
        self.assertEqual(self.body_of(self.after()),
                         "\n## Notes\n\n- {0} One\n- {0} Two\n- {0} Three\n".format(today()))

    def test_note_on_a_missing_issue_writes_nothing(self):
        self.seed("\n")
        done = self.cairn("note", "9", "Nope", expect=1)
        self.assertIn("no such issue", done.stderr)
        self.assertEqual(self.after(), self.text)


if __name__ == "__main__":
    unittest.main()
