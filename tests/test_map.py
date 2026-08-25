"""map --stamp rewrites the freshness fields and nothing else.

A stale map is worse than no map because agents trust it, so the stamp has to
be cheap and safe to re-run. Rewriting the body along with it would make people
stop running it.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import BareRepoTestCase, CairnTestCase, today  # noqa: E402


class MapTests(CairnTestCase):

    @property
    def path(self):
        return self.repo / ".cairn" / "MAP.md"

    def test_map_prints_the_file_verbatim(self):
        done = self.cairn("map")
        self.assertEqual(done.stdout, self.read(self.path))

    def test_stamp_records_the_current_head_and_date(self):
        sha = self.commit("second")
        done = self.cairn("map", "--stamp")
        after = self.read(self.path)
        self.assertIn("verified_at_sha: %s" % sha, after)
        self.assertIn("verified_at: %s" % today(), after)
        self.assertEqual(done.stdout.strip(),
                         "MAP.md verified at %s on %s" % (sha, today()))

    def test_stamp_rewrites_only_the_frontmatter(self):
        body = "\n# What this repo is\nA hand written map.\n\n# Gotchas\nOne.\n"
        self.path.write_bytes(
            ("---\nverified_at_sha: 0000000\nverified_at: 2020-01-01\n---%s"
             % body).encode("utf-8"))
        before = self.read(self.path)
        self.commit("second")
        self.cairn("map", "--stamp")
        after = self.read(self.path)
        self.assertEqual(self.body_of(before), self.body_of(after))
        self.assertEqual(self.changed_fields(before, after),
                         {"verified_at_sha", "verified_at"})

    def test_stamp_keeps_an_unmodelled_frontmatter_field(self):
        self.path.write_bytes(
            ("---\nverified_at_sha: 0000000\nverified_at: 2020-01-01\n"
             "owner:  Someone Else\n---\n\n# Map\nBody.\n").encode("utf-8"))
        self.commit("second")
        self.cairn("map", "--stamp")
        self.assertIn("owner:  Someone Else", self.read(self.path))

    def test_stamp_is_idempotent_on_the_same_commit(self):
        self.cairn("map", "--stamp")
        first = self.read(self.path)
        self.cairn("map", "--stamp")
        self.assertEqual(self.read(self.path), first)

    def test_stamp_leaves_no_temp_file(self):
        self.cairn("map", "--stamp")
        self.assertEqual(self.temp_leftovers(), [])

    def test_map_is_missing_is_an_actionable_error(self):
        self.path.unlink()
        done = self.cairn("map", expect=1)
        self.assertIn("run cairn init", done.stderr)


class InitTests(BareRepoTestCase):

    def test_init_creates_the_layout(self):
        self.cairn("init")
        for relative in (".cairn", ".cairn/issues", ".cairn/features",
                         ".cairn/MAP.md", ".cairn/DECISIONS.md"):
            self.assertTrue((self.repo / relative).exists(), relative)

    def test_init_without_a_commit_leaves_the_sha_empty_and_says_so(self):
        done = self.cairn("init")
        self.assertIn("no verified_at_sha", done.stdout)
        self.assertIn("verified_at_sha:\n", self.read(self.repo / ".cairn" / "MAP.md"))

    def test_stamp_without_a_commit_is_refused(self):
        self.cairn("init")
        before = self.read(self.repo / ".cairn" / "MAP.md")
        done = self.cairn("map", "--stamp", expect=1)
        self.assertIn("commit at least once before stamping", done.stderr)
        self.assertEqual(self.read(self.repo / ".cairn" / "MAP.md"), before)

    def test_init_never_overwrites_an_edited_map(self):
        self.cairn("init")
        path = self.repo / ".cairn" / "MAP.md"
        path.write_bytes(b"---\nverified_at_sha:\n---\n\n# Mine\nHand written.\n")
        done = self.cairn("init")
        self.assertIn("kept    .cairn/MAP.md", done.stdout)
        self.assertIn("# Mine", self.read(path))

    def test_a_repo_without_cairn_gives_an_actionable_error(self):
        done = self.cairn("ls", expect=1)
        self.assertIn("run cairn init in the repo root", done.stderr)


if __name__ == "__main__":
    unittest.main()
