"""check must count what it prints, and its exit code must match the count.

The summary line and the exit code are two reports of the same number. They
drifted once already, when a stale map made check exit non-zero while the
summary said zero problems, so the accounting gets its own tests.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import BareRepoTestCase, CairnTestCase, issue_text  # noqa: E402


class CheckAccountingTests(CairnTestCase):

    def test_a_clean_repo_reports_zero_and_exits_zero(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        done = self.cairn("check")
        self.assertEqual(self.check_counts(done), (0, 1))
        self.assertEqual(done.returncode, 0)

    def test_the_count_matches_the_lines_printed(self):
        self.write_issue("CN-001-alpha.md",
                         issue_text(acceptance=None, blocked_by=["CN-099"]))
        self.write_issue("CN-999-mismatch.md",
                         issue_text(id="CN-003", title="Mismatched"))
        done = self.cairn("check", expect=1)
        problems, issues = self.check_counts(done)
        printed = [line for line in self.problem_lines(done)
                   if not line.startswith("map: 0 commits")]
        self.assertEqual(problems, len(printed), "\n".join(self.problem_lines(done)))
        self.assertEqual(problems, 3)
        self.assertEqual(issues, 2)

    def test_the_exit_code_is_one_whenever_the_count_is_not_zero(self):
        self.write_issue("CN-001-alpha.md", issue_text(acceptance=None))
        done = self.cairn("check", expect=1)
        self.assertEqual(self.check_counts(done)[0], 1)

    def test_a_fresh_map_is_reported_but_not_counted(self):
        done = self.cairn("check")
        self.assertIn("map: 0 commits behind HEAD since", done.stdout)
        self.assertEqual(self.check_counts(done), (0, 0))
        self.assertEqual(done.returncode, 0)

    def test_distance_from_head_is_reported(self):
        self.commit("second")
        self.commit("third")
        done = self.cairn("check")
        self.assertIn("map: 2 commits behind HEAD since", done.stdout)
        self.assertEqual(self.check_counts(done), (0, 0))

    def test_a_file_appearing_since_the_stamp_makes_the_map_stale(self):
        (self.repo / "brand_new.py").write_text("x = 1\n")
        self.git("add", "brand_new.py")
        self.commit("add a file")
        done = self.cairn("check", expect=1)
        self.assertIn("appeared or disappeared since", done.stdout)
        self.assertEqual(self.check_counts(done), (1, 0))

    def test_an_edit_only_commit_leaves_the_map_fresh(self):
        (self.repo / "brand_new.py").write_text("x = 1\n")
        self.git("add", "brand_new.py")
        self.commit("add a file")
        self.cairn("map", "--stamp")
        (self.repo / "brand_new.py").write_text("x = 2\n")
        self.git("add", "brand_new.py")
        self.commit("edit that file")
        done = self.cairn("check")
        self.assertNotIn("appeared or disappeared", done.stdout)
        self.assertEqual(self.check_counts(done), (0, 0))

    def test_an_unknown_verified_at_sha_counts_as_a_problem(self):
        path = self.repo / ".cairn" / "MAP.md"
        text = self.read(path)
        old = [line for line in text.split("\n") if line.startswith("verified_at_sha")][0]
        path.write_bytes(text.replace(old, "verified_at_sha: deadbee").encode("utf-8"))
        done = self.cairn("check", expect=1)
        self.assertIn("map: verified_at_sha deadbee is not a commit", done.stdout)
        self.assertEqual(self.check_counts(done), (1, 0))

    def test_a_missing_acceptance_on_an_open_issue_is_a_problem(self):
        self.write_issue("CN-001-alpha.md", issue_text(acceptance=None))
        done = self.cairn("check", expect=1)
        self.assertIn("no acceptance: CN-001 is open", done.stdout)
        self.assertEqual(self.check_counts(done), (1, 1))

    def test_a_closed_issue_without_acceptance_is_not_a_problem(self):
        self.write_issue("CN-001-alpha.md",
                         issue_text(acceptance=None, status="closed"))
        done = self.cairn("check")
        self.assertEqual(self.check_counts(done), (0, 1))

    def test_an_id_that_disagrees_with_the_filename_is_a_problem(self):
        self.write_issue("CN-999-wrong.md", issue_text(id="CN-001"))
        done = self.cairn("check", expect=1)
        self.assertIn("id mismatch: CN-999-wrong.md declares id CN-001", done.stdout)
        self.assertEqual(self.check_counts(done), (1, 1))

    def test_a_duplicate_id_is_refused_outright(self):
        self.write_issue("CN-001-alpha.md", issue_text())
        self.write_issue("CN-001-beta.md", issue_text(title="Beta"))
        done = self.cairn("check", expect=1)
        self.assertIn("is already used by", done.stderr)

    def test_problems_from_several_issues_all_appear(self):
        self.write_issue("CN-001-alpha.md", issue_text(acceptance=None))
        self.write_issue("CN-002-beta.md",
                         issue_text(id="CN-002", title="Beta", acceptance=None))
        done = self.cairn("check", expect=1)
        self.assertEqual(self.check_counts(done), (2, 2))


class CheckWithoutACommitTests(BareRepoTestCase):
    """The regression: a map with no sha is a problem, and must be counted."""

    def setUp(self):
        super().setUp()
        self.cairn("init")

    def test_a_map_with_no_verified_at_sha_counts_as_a_problem(self):
        done = self.cairn("check", expect=1)
        self.assertIn("map: no verified_at_sha; run cairn map --stamp", done.stdout)
        self.assertEqual(self.check_counts(done), (1, 0))

    def test_that_problem_is_counted_alongside_issue_problems(self):
        self.write_issue("CN-001-alpha.md", issue_text(acceptance=None))
        done = self.cairn("check", expect=1)
        self.assertEqual(self.check_counts(done), (2, 1))
        self.assertEqual(len(self.problem_lines(done)), 2)


if __name__ == "__main__":
    unittest.main()
