"""start, close, and reopen change exactly their own fields.

Each assertion compares the frontmatter line by line, so a command that
reorders fields, reformats an untouched value, or writes a field it has no
business writing fails here rather than in someone's git diff.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import CairnTestCase, cairn_impl, issue_text, today  # noqa: E402


class TransitionTests(CairnTestCase):

    def setUp(self):
        super().setUp()
        self.text = issue_text(body="\nContext.\n\n## Notes\n\n- 2026-08-24 Kept.\n")
        self.path = self.write_issue("CN-001-alpha.md", self.text)

    def after(self):
        return self.read(self.path)

    def test_start_changes_only_status_and_assignee(self):
        done = self.cairn("start", "1")
        after = self.after()
        self.assertEqual(self.changed_fields(self.text, after), {"status", "assignee"})
        self.assertIn("status: in_progress", after)
        self.assertIn("assignee: Test User", after)
        self.assertEqual(self.body_of(self.text), self.body_of(after))
        self.assertEqual(done.stdout.strip(), "CN-001 in_progress, assignee Test User")

    def test_close_changes_only_status_and_closed(self):
        done = self.cairn("close", "1")
        after = self.after()
        self.assertEqual(self.changed_fields(self.text, after), {"status", "closed"})
        self.assertIn("status: closed", after)
        self.assertIn("closed: %s" % today(), after)
        self.assertEqual(self.body_of(self.text), self.body_of(after))
        self.assertEqual(done.stdout.strip(), "CN-001 closed %s" % today())

    def test_reopen_changes_only_status_and_closed(self):
        self.cairn("close", "1")
        closed_text = self.after()
        done = self.cairn("reopen", "1")
        after = self.after()
        self.assertEqual(self.changed_fields(closed_text, after), {"status", "closed"})
        self.assertIn("status: open", after)
        self.assertEqual(done.stdout.strip(), "CN-001 open")

    def test_reopen_clears_the_closed_date(self):
        self.cairn("close", "1")
        self.cairn("reopen", "1")
        self.assertIn("\nclosed:\n", self.after())
        self.assertNotIn("closed: 2", self.after())

    def test_close_then_reopen_returns_to_the_original_bytes(self):
        self.cairn("start", "1")
        started = self.after()
        self.cairn("close", "1")
        self.cairn("reopen", "1")
        self.assertEqual(self.after(), started.replace(
            "status: in_progress", "status: open"))

    def test_a_transition_never_reorders_the_frontmatter(self):
        self.cairn("start", "1")
        self.cairn("close", "1")
        self.cairn("reopen", "1")
        keys = [line.split(":")[0] for line in self.frontmatter(self.after())]
        self.assertEqual(keys, list(cairn_impl.ISSUE_ORDER))

    def test_a_transition_leaves_the_body_untouched(self):
        for command in ("start", "close", "reopen"):
            with self.subTest(command=command):
                self.cairn(command, "1")
                self.assertEqual(self.body_of(self.after()),
                                 self.body_of(self.text))

    def test_start_keeps_an_unmodelled_field_byte_identical(self):
        text = issue_text(extra=["owner:  Someone Else", "sprint:   7"],
                          body="\nContext.\n")
        self.write_issue("CN-002-beta.md",
                         text.replace("id: CN-001", "id: CN-002"))
        self.cairn("start", "2")
        after = self.read(self.issue_path("CN-002"))
        self.assertIn("owner:  Someone Else", after)
        self.assertIn("sprint:   7", after)

    def test_a_field_the_file_lacks_is_appended_rather_than_inserted(self):
        """Field order carries no meaning, so set appends what is missing."""
        text = ("---\nid: CN-002\ntitle: Beta\nstatus: open\npriority: 2\n"
                "type: task\ncreated: 2026-08-24\n---\n\nBody.\n")
        self.write_issue("CN-002-beta.md", text)
        self.cairn("start", "2")
        after = self.read(self.issue_path("CN-002"))
        keys = [line.split(":")[0] for line in self.frontmatter(after)]
        self.assertEqual(keys, ["id", "title", "status", "priority", "type",
                                "created", "assignee"])
        self.assertEqual(self.body_of(after), "\nBody.\n")

    def test_start_fails_when_git_user_name_is_unset(self):
        self.git("config", "--unset", "user.name")
        before = self.after()
        done = self.cairn("start", "1", expect=1)
        self.assertIn("git config user.name is unset", done.stderr)
        self.assertEqual(self.after(), before)

    def test_start_does_not_overwrite_an_existing_assignee_field_position(self):
        self.cairn("start", "1")
        self.git("config", "user.name", "Second Person")
        self.cairn("start", "1")
        after = self.after()
        self.assertIn("assignee: Second Person", after)
        self.assertEqual(after.count("assignee:"), 1)

    def test_a_missing_issue_is_refused_before_any_write(self):
        done = self.cairn("close", "9", expect=1)
        self.assertIn("no such issue", done.stderr)
        self.assertEqual(self.after(), self.text)


class DepEdgeTests(CairnTestCase):

    def setUp(self):
        super().setUp()
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("new", "Beta", "--acceptance", "B.")
        self.cairn("new", "Gamma", "--acceptance", "G.")

    def test_dep_changes_only_blocked_by(self):
        before = self.read(self.issue_path("CN-002"))
        self.cairn("dep", "2", "--on", "1")
        after = self.read(self.issue_path("CN-002"))
        self.assertEqual(self.changed_fields(before, after), {"blocked_by"})
        self.assertIn("blocked_by: [CN-001]", after)

    def test_dep_appends_rather_than_replaces(self):
        self.cairn("dep", "3", "--on", "1")
        self.cairn("dep", "3", "--on", "2")
        self.assertIn("blocked_by: [CN-001, CN-002]", self.read(self.issue_path("CN-003")))

    def test_a_repeated_dep_is_a_no_op(self):
        self.cairn("dep", "2", "--on", "1")
        before = self.read(self.issue_path("CN-002"))
        done = self.cairn("dep", "2", "--on", "1")
        self.assertEqual(done.stdout.strip(), "CN-002 already blocked_by CN-001")
        self.assertEqual(self.read(self.issue_path("CN-002")), before)

    def test_dep_remove_deletes_one_edge_and_keeps_the_rest(self):
        self.cairn("dep", "3", "--on", "1")
        self.cairn("dep", "3", "--on", "2")
        self.cairn("dep", "3", "--remove", "--on", "1")
        self.assertIn("blocked_by: [CN-002]", self.read(self.issue_path("CN-003")))

    def test_dep_remove_of_an_absent_edge_is_refused(self):
        before = self.read(self.issue_path("CN-002"))
        done = self.cairn("dep", "2", "--remove", "--on", "1", expect=1)
        self.assertIn("is not in blocked_by", done.stderr)
        self.assertEqual(self.read(self.issue_path("CN-002")), before)

    def test_removing_the_last_edge_writes_an_empty_field(self):
        self.cairn("dep", "2", "--on", "1")
        self.cairn("dep", "2", "--remove", "--on", "1")
        self.assertIn("\nblocked_by:\n", self.read(self.issue_path("CN-002")))


if __name__ == "__main__":
    unittest.main()
