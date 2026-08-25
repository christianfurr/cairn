"""blocked and blocks are computed, never stored.

DESIGN.md refuses both fields on the same ground: a second copy of a fact the
graph already holds will disagree with the graph eventually, and an agent that
reads the stale copy stops working. Read-time resolution is deliberately
permissive, so a dangling id must not freeze anything.
"""

import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import CairnTestCase, issue_text  # noqa: E402


class NothingDerivedIsStoredTests(CairnTestCase):

    def frontmatter_keys(self, path):
        return [line.split(":")[0] for line in self.frontmatter(self.read(path))]

    def test_blocked_is_never_written_to_a_file(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("new", "Beta", "--acceptance", "B.")
        self.cairn("dep", "2", "--on", "1")
        self.cairn("start", "2")
        self.cairn("note", "2", "waiting")
        for path in sorted(self.issues.glob("*.md")):
            self.assertNotIn("blocked", self.frontmatter_keys(path),
                             "%s stored a derived blocked field" % path.name)

    def test_blocks_is_never_written_to_a_file(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("new", "Beta", "--acceptance", "B.")
        self.cairn("dep", "2", "--on", "1")
        self.cairn("close", "1")
        self.cairn("reopen", "1")
        for path in sorted(self.issues.glob("*.md")):
            self.assertNotIn("blocks", self.frontmatter_keys(path),
                             "%s stored a derived blocks field" % path.name)

    def test_only_blocked_by_is_stored_for_an_edge(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("new", "Beta", "--acceptance", "B.")
        self.cairn("dep", "2", "--on", "1")
        self.assertIn("blocked_by: [CN-001]", self.read(self.issue_path("CN-002")))
        self.assertIn("blocked_by:\n", self.read(self.issue_path("CN-001")))


class DerivationTests(CairnTestCase):

    def build(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("new", "Beta", "--acceptance", "B.")
        self.cairn("dep", "2", "--on", "1")

    def payload(self, key):
        done = self.cairn("show", key, "--json")
        return json.loads(done.stdout)

    def test_json_derives_blocked_from_the_graph(self):
        self.build()
        self.assertTrue(self.payload("2")["blocked"])
        self.assertFalse(self.payload("1")["blocked"])

    def test_json_derives_the_reverse_edge(self):
        self.build()
        self.assertEqual(self.payload("1")["blocks"], ["CN-002"])
        self.assertEqual(self.payload("2")["blocks"], [])

    def test_ls_marks_a_blocked_issue_as_blocked(self):
        self.build()
        done = self.cairn("ls")
        self.assertIn("CN-002  blocked", done.stdout)
        self.assertIn("CN-001  open", done.stdout)

    def test_an_in_progress_issue_is_never_reported_blocked(self):
        """DESIGN.md computes blocked from status open only."""
        self.build()
        self.cairn("start", "2")
        self.assertFalse(self.payload("2")["blocked"])
        self.assertIn("nothing blocked", self.cairn("blocked").stdout)

    def test_closing_the_last_real_blocker_moves_an_issue_to_ready(self):
        self.build()
        self.assertNotIn("CN-002", self.cairn("ready").stdout)
        self.cairn("close", "1")
        ready = self.cairn("ready").stdout
        self.assertIn("CN-002", ready)
        self.assertIn("nothing blocked", self.cairn("blocked").stdout)

    def test_one_open_blocker_still_blocks_after_another_closes(self):
        self.build()
        self.cairn("new", "Gamma", "--acceptance", "G.")
        self.cairn("dep", "2", "--on", "3")
        self.cairn("close", "1")
        self.assertTrue(self.payload("2")["blocked"])
        self.assertIn("waiting on CN-003", self.cairn("blocked").stdout)

    def test_a_dropped_blocker_does_not_block(self):
        self.build()
        path = self.issue_path("CN-001")
        path.write_bytes(self.read(path).replace(
            "status: open", "status: dropped").encode("utf-8"))
        self.assertFalse(self.payload("2")["blocked"])
        self.assertIn("CN-002", self.cairn("ready").stdout)

    def test_reopening_a_blocker_blocks_again(self):
        self.build()
        self.cairn("close", "1")
        self.assertFalse(self.payload("2")["blocked"])
        self.cairn("reopen", "1")
        self.assertTrue(self.payload("2")["blocked"])


class DanglingReferenceTests(CairnTestCase):
    """Write time rejects an unknown id. Read time must not freeze on one."""

    def test_dep_rejects_an_unknown_blocker_id(self):
        self.write_issue("CN-001-alpha.md", issue_text())
        before = self.read(self.issue_path("CN-001"))
        done = self.cairn("dep", "1", "--on", "99", expect=1)
        self.assertIn("no such issue", done.stderr)
        self.assertEqual(self.read(self.issue_path("CN-001")), before)

    def test_a_dangling_blocked_by_does_not_block(self):
        self.write_issue("CN-001-alpha.md", issue_text(blocked_by=["CN-099"]))
        done = self.cairn("show", "1", "--json")
        self.assertFalse(json.loads(done.stdout)["blocked"])
        self.assertIn("CN-001", self.cairn("ready").stdout)
        self.assertIn("nothing blocked", self.cairn("blocked").stdout)

    def test_a_dangling_id_beside_a_real_one_still_blocks(self):
        self.write_issue("CN-001-alpha.md",
                         issue_text(blocked_by=["CN-099", "CN-002"]))
        self.write_issue("CN-002-beta.md", issue_text(id="CN-002", title="Beta"))
        done = self.cairn("blocked")
        self.assertIn("waiting on CN-002", done.stdout)
        self.assertNotIn("CN-099", done.stdout)

    def test_check_reports_a_dangling_blocked_by(self):
        self.write_issue("CN-001-alpha.md", issue_text(blocked_by=["CN-099"]))
        done = self.cairn("check", expect=1)
        self.assertIn("dangling blocked_by: CN-001 points at CN-099", done.stdout)
        self.assertEqual(self.check_counts(done), (1, 1))

    def test_a_dangling_reference_survives_deleting_the_blocker(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("new", "Beta", "--acceptance", "B.")
        self.cairn("dep", "2", "--on", "1")
        self.issue_path("CN-001").unlink()
        self.assertIn("CN-002", self.cairn("ready").stdout)
        done = self.cairn("check", expect=1)
        self.assertIn("dangling blocked_by: CN-002 points at CN-001", done.stdout)


class IdTokenTests(CairnTestCase):

    def test_bare_and_prefixed_and_lowercase_tokens_all_resolve(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("new", "Beta", "--acceptance", "B.")
        for token in ("1", "CN-001", "cn-1", "CN-1", "001"):
            with self.subTest(token=token):
                done = self.cairn("show", token)
                self.assertIn("id: CN-001", done.stdout)

    def test_a_token_that_is_not_an_id_is_refused(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        done = self.cairn("show", "alpha", expect=1)
        self.assertIn("is not an issue id", done.stderr)

    def test_an_issue_cannot_block_itself(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        before = self.read(self.issue_path("CN-001"))
        done = self.cairn("dep", "1", "--on", "1", expect=1)
        self.assertIn("cannot block itself", done.stderr)
        self.assertEqual(self.read(self.issue_path("CN-001")), before)


if __name__ == "__main__":
    unittest.main()
