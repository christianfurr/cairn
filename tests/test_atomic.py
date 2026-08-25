"""Every write lands whole or not at all, and leaves no litter behind.

write_atomic writes a temp file beside the target and renames it into place. A
half-written issue would take the whole repo down with it, and a stray .tmp in
.cairn/issues/ would break the next load, since load_issues parses every file
it finds there.
"""

import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import CairnTestCase, cairn_impl, issue_text  # noqa: E402


class AtomicWriteUnitTests(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="cairn-atomic-")
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)

    def leftovers(self):
        return sorted(p.name for p in self.dir.iterdir()
                      if p.name.startswith(".cairn-") or p.name.endswith(".tmp"))

    def test_a_failed_write_removes_its_temp_file(self):
        target = self.dir / "CN-001-alpha.md"
        target.write_text("original\n")
        with self.assertRaises(TypeError):
            cairn_impl.write_atomic(target, 42)
        self.assertEqual(self.leftovers(), [])
        self.assertEqual(target.read_text(), "original\n")

    def test_the_target_is_replaced_not_truncated_in_place(self):
        target = self.dir / "CN-001-alpha.md"
        cairn_impl.write_atomic(target, "first\n")
        before = target.stat().st_ino
        cairn_impl.write_atomic(target, "second\n")
        self.assertNotEqual(target.stat().st_ino, before,
                            "the file was written in place, so a crash could truncate it")
        self.assertEqual(target.read_text(), "second\n")

    def test_a_successful_write_leaves_no_temp_file(self):
        cairn_impl.write_atomic(self.dir / "CN-001-alpha.md", "text\n")
        self.assertEqual(self.leftovers(), [])

    def test_the_temp_file_is_created_beside_the_target(self):
        """A temp on another filesystem would make os.replace non-atomic."""
        seen = []
        real = cairn_impl.tempfile.mkstemp

        def spy(**kwargs):
            seen.append(kwargs["dir"])
            return real(**kwargs)

        cairn_impl.tempfile.mkstemp = spy
        self.addCleanup(setattr, cairn_impl.tempfile, "mkstemp", real)
        target = self.dir / "sub" / "CN-001-alpha.md"
        target.parent.mkdir()
        cairn_impl.write_atomic(target, "text\n")
        self.assertEqual(seen, [str(target.parent)])


class NoLitterTests(CairnTestCase):

    def test_no_temp_files_remain_after_a_full_command_sequence(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("new", "Beta", "--acceptance", "B.", "--files", "src/a.ts")
        self.cairn("dep", "2", "--on", "1")
        self.cairn("start", "1")
        self.cairn("note", "1", "Working on it")
        self.cairn("close", "1")
        self.cairn("reopen", "1")
        self.cairn("dep", "2", "--remove", "--on", "1")
        self.cairn("map", "--stamp")
        self.cairn("ls")
        self.cairn("tree")
        self.cairn("check")
        self.assertEqual(self.temp_leftovers(), [])

    def snapshot(self):
        return {p.name: p.read_bytes() for p in sorted(self.issues.iterdir())}

    def test_a_failing_command_writes_nothing_at_all(self):
        """Not merely no temp file: no change to the directory whatsoever."""
        self.write_issue("CN-001-alpha.md", issue_text())
        before = self.snapshot()
        for args in (("new", "Bad", "--acceptance", "@nope"),
                     ("new", "Bad list", "--files", "src/a[1].ts"),
                     ("dep", "1", "--on", "99"),
                     ("dep", "1", "--remove", "--on", "1"),
                     ("close", "9"),
                     ("note", "9", "text"),
                     ("show", "9")):
            with self.subTest(args=args):
                self.cairn(*args, expect=1)
                self.assertEqual(self.snapshot(), before)
        self.assertEqual(self.temp_leftovers(), [])

    def test_only_markdown_lands_in_the_issues_directory(self):
        self.cairn("new", "Alpha", "--acceptance", "A.")
        self.cairn("note", "1", "A note")
        self.assertEqual(sorted(p.suffix for p in self.issues.iterdir()), [".md"])


if __name__ == "__main__":
    unittest.main()
