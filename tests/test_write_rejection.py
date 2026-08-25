"""A value the parser cannot read back must never reach the disk.

One bad character in frontmatter makes every later command fail on that file,
so the repo stays unreadable until a human edits it. The guard has to run
before the write, and a refused write must leave no trace at all.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import CairnTestCase, cairn_impl, issue_text  # noqa: E402


class WriteRejectionTests(CairnTestCase):

    def test_list_entry_with_a_bracket_is_rejected(self):
        done = self.cairn("new", "Bad files", "--files", "src/a[1].ts", expect=1)
        self.assertIn("contains a bracket or quote", done.stderr)
        self.assertEqual(sorted(self.issues.glob("*.md")), [])

    def test_list_entry_with_a_double_quote_is_rejected(self):
        done = self.cairn("new", "Bad files", "--files", 'src/say"hi".ts', expect=1)
        self.assertIn("contains a bracket or quote", done.stderr)
        self.assertEqual(sorted(self.issues.glob("*.md")), [])

    def test_list_entry_with_a_single_quote_is_rejected(self):
        done = self.cairn("new", "Bad files", "--files", "src/it's.ts", expect=1)
        self.assertIn("contains a bracket or quote", done.stderr)
        self.assertEqual(sorted(self.issues.glob("*.md")), [])

    def test_every_unsupported_leading_character_is_rejected(self):
        for char in "\"'&*!|>%@`{[":
            with self.subTest(char=char):
                done = self.cairn("new", "Leading char",
                                  "--acceptance", char + "value", expect=1)
                self.assertIn("which cairn would read back as YAML syntax", done.stderr)
                self.assertEqual(sorted(self.issues.glob("*.md")), [])

    def test_a_leading_character_in_the_title_is_rejected(self):
        done = self.cairn("new", "*starred title", expect=1)
        self.assertIn("title value", done.stderr)
        self.assertEqual(sorted(self.issues.glob("*.md")), [])

    def test_a_multi_line_scalar_is_rejected(self):
        done = self.cairn("new", "Multi line", "--acceptance", "first\nsecond", expect=1)
        self.assertIn("spans more than one line", done.stderr)
        self.assertEqual(sorted(self.issues.glob("*.md")), [])

    def test_a_rejected_new_consumes_no_id_and_writes_no_file(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("new", "Bad", "--acceptance", "@nope", expect=1)
        self.assertEqual([p.name for p in sorted(self.issues.glob("*.md"))],
                         ["CN-001-alpha.md"])
        done = self.cairn("new", "Beta", "--acceptance", "B.")
        self.assertTrue(done.stdout.startswith("CN-002 "), done.stdout)
        self.assertEqual([p.name for p in sorted(self.issues.glob("*.md"))],
                         ["CN-001-alpha.md", "CN-002-beta.md"])

    def test_start_refuses_an_unwritable_git_user_name(self):
        self.write_issue("CN-001-alpha.md", issue_text())
        before = self.read(self.issue_path("CN-001"))
        self.git("config", "user.name", "[Automation Bot]")
        done = self.cairn("start", "1", expect=1)
        self.assertIn("which cairn would read back as YAML syntax", done.stderr)
        self.assertEqual(self.read(self.issue_path("CN-001")), before)

    def test_a_value_the_guard_allows_survives_a_reparse(self):
        """The guard's job is not to be strict, it is to be exactly right."""
        for value in ("plain text", "2 spaces  inside", "a: colon inside",
                      "trailing space ", "-leading dash", "#hash", "?question"):
            with self.subTest(value=value):
                cairn_impl.reject_unwritable("acceptance", value, "probe")

    def test_the_guard_runs_on_every_field_new_writes(self):
        # --body is not a frontmatter field, so a leading @ is fine there.
        # Every case supplies --acceptance because new now requires one, which
        # would otherwise mask the rejection this test is about.
        for flag in ("--acceptance", "--feature", "--body"):
            with self.subTest(flag=flag):
                expect = 1 if flag != "--body" else 0
                args = ["new", "Guarded", flag, "@nope"]
                if flag != "--acceptance":
                    args += ["--acceptance", "It works."]
                done = self.cairn(*args, expect=expect)
                if expect == 1:
                    self.assertIn("YAML syntax", done.stderr)
        self.assertEqual([p.name for p in sorted(self.issues.glob("*.md"))],
                         ["CN-001-guarded.md"])


if __name__ == "__main__":
    unittest.main()
