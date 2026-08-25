"""Dependency cycles must be found before an agent walks into one.

find_cycles scans only work that is not done, because a closed or dropped issue
cannot be waited on and a historical loop is not a problem anyone can act on.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import CairnTestCase, issue_text  # noqa: E402


class CycleTests(CairnTestCase):

    def make(self, count):
        for index in range(1, count + 1):
            self.cairn("new", "Issue %d" % index, "--acceptance", "Done.")

    def test_a_two_node_cycle_is_found(self):
        self.make(2)
        self.cairn("dep", "1", "--on", "2")
        self.cairn("dep", "2", "--on", "1")
        done = self.cairn("cycle", expect=1)
        self.assertEqual(done.stdout.strip(), "CN-001 -> CN-002 -> CN-001")

    def test_a_three_node_cycle_is_found(self):
        self.make(3)
        self.cairn("dep", "1", "--on", "2")
        self.cairn("dep", "2", "--on", "3")
        self.cairn("dep", "3", "--on", "1")
        done = self.cairn("cycle", expect=1)
        self.assertEqual(done.stdout.strip(), "CN-001 -> CN-002 -> CN-003 -> CN-001")

    def test_a_clean_graph_reports_no_cycles_and_exits_zero(self):
        self.make(3)
        self.cairn("dep", "2", "--on", "1")
        self.cairn("dep", "3", "--on", "2")
        done = self.cairn("cycle")
        self.assertEqual(done.stdout.strip(), "no cycles among open work")

    def test_a_diamond_is_not_a_cycle(self):
        self.make(4)
        self.cairn("dep", "2", "--on", "1")
        self.cairn("dep", "3", "--on", "1")
        self.cairn("dep", "4", "--on", "2")
        self.cairn("dep", "4", "--on", "3")
        done = self.cairn("cycle")
        self.assertEqual(done.stdout.strip(), "no cycles among open work")

    def test_a_closed_issue_is_excluded_from_cycle_scanning(self):
        self.make(3)
        self.cairn("dep", "1", "--on", "2")
        self.cairn("dep", "2", "--on", "3")
        self.cairn("dep", "3", "--on", "1")
        self.cairn("cycle", expect=1)
        self.cairn("close", "3")
        done = self.cairn("cycle")
        self.assertEqual(done.stdout.strip(), "no cycles among open work")

    def test_a_dropped_issue_is_excluded_from_cycle_scanning(self):
        self.make(3)
        self.cairn("dep", "1", "--on", "2")
        self.cairn("dep", "2", "--on", "3")
        self.cairn("dep", "3", "--on", "1")
        path = self.issue_path("CN-003")
        path.write_bytes(self.read(path).replace(
            "status: open", "status: dropped").encode("utf-8"))
        done = self.cairn("cycle")
        self.assertEqual(done.stdout.strip(), "no cycles among open work")

    def test_a_dangling_edge_never_makes_a_cycle(self):
        self.write_issue("CN-001-alpha.md", issue_text(blocked_by=["CN-099"]))
        done = self.cairn("cycle")
        self.assertEqual(done.stdout.strip(), "no cycles among open work")

    def test_check_reports_a_cycle_and_counts_it(self):
        self.make(2)
        self.cairn("dep", "1", "--on", "2")
        self.cairn("dep", "2", "--on", "1")
        done = self.cairn("check", expect=1)
        self.assertIn("cycle: CN-001 -> CN-002 -> CN-001; break one edge", done.stdout)
        self.assertEqual(self.check_counts(done), (1, 2))

    def test_tree_marks_the_repeat_and_does_not_recurse_forever(self):
        self.make(2)
        self.cairn("dep", "1", "--on", "2")
        self.cairn("dep", "2", "--on", "1")
        done = self.cairn("tree")
        self.assertIn("(cycle)", done.stdout)
        self.assertLessEqual(len(done.stdout.strip().split("\n")), 8)


if __name__ == "__main__":
    unittest.main()
