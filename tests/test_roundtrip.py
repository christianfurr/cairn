"""Parse a file and write it back: the bytes must not move.

DESIGN.md makes markdown the only source of truth, so a write that reformats
anything cairn does not model silently damages hand-written content. These are
the tests every other guarantee stands on.
"""

import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from support import CairnTestCase, cairn_impl, issue_text  # noqa: E402


class RoundTripUnitTests(unittest.TestCase):
    """parse_document then render, byte for byte, with no CLI in the way."""

    def setUp(self):
        import tempfile
        self._tmp = tempfile.TemporaryDirectory(prefix="cairn-rt-")
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)

    def round_trip(self, text, name="CN-001-case.md"):
        path = self.dir / name
        path.write_bytes(text.encode("utf-8"))
        doc = cairn_impl.parse_document(path)
        rendered = doc.render()
        self.assertEqual(rendered.encode("utf-8"), text.encode("utf-8"))
        return doc

    def test_prose_body_round_trips(self):
        body = "\nContext the next agent needs.\n\nA second paragraph.\n"
        self.round_trip(issue_text(body=body))

    def test_notes_section_round_trips(self):
        body = ("\nSome context.\n\n## Notes\n\n"
                "- 2026-08-24 Found the listener already there.\n"
                "- 2026-08-25 Reused it.\n")
        self.round_trip(issue_text(body=body))

    def test_empty_body_round_trips(self):
        self.round_trip(issue_text(body=""))

    def test_whitespace_only_body_round_trips(self):
        self.round_trip(issue_text(body="\n"))

    def test_body_containing_a_horizontal_rule_round_trips(self):
        body = "\nBefore the rule.\n\n---\n\nAfter the rule.\n"
        doc = self.round_trip(issue_text(body=body))
        self.assertEqual(doc.body, body)

    def test_unicode_body_and_fields_round_trip(self):
        body = "\nCafé naïve —→ 日本語 \U0001f5ff\n"
        self.round_trip(issue_text(title="Fix the café naïve path", body=body))

    def test_missing_trailing_newline_round_trips(self):
        self.round_trip(issue_text(body="\nNo newline at the end of this file"))

    def test_body_with_several_trailing_newlines_round_trips(self):
        self.round_trip(issue_text(body="\nText.\n\n\n\n"))

    def test_hand_written_field_spacing_is_preserved(self):
        text = ("---\nid: CN-001\ntitle:   Odd   spacing kept\nstatus: open\n"
                "priority:   3\ntype: task\nfiles:  [a.ts,   b.ts]\n"
                "owner:  Someone Else\ncreated: 2026-08-24\n---\n\nBody.\n")
        doc = self.round_trip(text)
        self.assertEqual(doc.get("priority"), 3)
        self.assertEqual(doc.get("files"), ["a.ts", "b.ts"])

    def test_touching_one_field_leaves_every_other_line_alone(self):
        text = ("---\nid: CN-001\ntitle:   Odd   spacing kept\nstatus: open\n"
                "priority:   3\ntype: task\nfiles:  [a.ts,   b.ts]\n"
                "owner:  Someone Else\ncreated: 2026-08-24\n---\n\nBody.\n")
        path = self.dir / "CN-001-case.md"
        path.write_bytes(text.encode("utf-8"))
        doc = cairn_impl.parse_document(path)
        doc.set("status", "closed")
        self.assertEqual(doc.render(), text.replace("status: open", "status: closed"))

    def test_crlf_file_is_refused_rather_than_rewritten(self):
        path = self.dir / "CN-001-crlf.md"
        path.write_bytes(issue_text().replace("\n", "\r\n").encode("utf-8"))
        with self.assertRaises(cairn_impl.CairnError) as caught:
            cairn_impl.parse_document(path)
        self.assertIn("CRLF", str(caught.exception))


class RoundTripThroughTheCliTests(CairnTestCase):
    """The same property, proved against the shipped command line."""

    def test_show_prints_the_file_bytes_unchanged(self):
        text = issue_text(body="\nProse.\n\n---\n\nMore 日本語 prose.\n")
        self.write_issue("CN-001-alpha.md", text)
        done = self.cairn("show", "1")
        self.assertTrue(done.stdout.startswith(text),
                        "show did not reproduce the file: %r" % done.stdout[:200])

    def test_a_write_leaves_untouched_lines_byte_identical(self):
        text = ("---\nid: CN-001\ntitle:   Spaced   title\nstatus: open\n"
                "priority:   1\ntype: task\nblocked_by:\nfiles:  [a.ts,   b.ts]\n"
                "acceptance: It works.\nassignee:\ncreated: 2026-08-24\nclosed:\n"
                "owner:  Someone Else\n---\n\nProse.\n\n## Notes\n\n- 2026-08-24 Kept.\n")
        path = self.write_issue("CN-001-alpha.md", text)
        self.cairn("close", "1")
        after = self.read(path)
        self.assertEqual(self.changed_fields(text, after), {"status", "closed"})
        self.assertEqual(self.body_of(text), self.body_of(after))
        self.assertIn("files:  [a.ts,   b.ts]", after)
        self.assertIn("owner:  Someone Else", after)


if __name__ == "__main__":
    unittest.main()
