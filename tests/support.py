"""Shared scaffolding for the cairn test suite.

Every case builds its own throwaway git repo under a TemporaryDirectory and
drives the real CLI as a subprocess, so nothing here can touch the repo that
holds the tests. Git is isolated too: HOME, the global config, and the system
config all point inside the temp tree, so a developer's own git identity never
leaks into an assertion.
"""

import importlib.machinery
import importlib.util
import os
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
# CAIRN_BIN points the suite at a copy of the CLI. Mutation testing needs it:
# breaking a test's target must never mean editing the file in the working tree.
CAIRN = Path(os.environ.get("CAIRN_BIN") or (REPO_ROOT / "cairn"))

CHECK_RE = re.compile(r"^check: (\d+) problems? in (\d+) issues?$", re.M)


def load_cairn():
    """Import the extensionless CLI as a module for unit-level tests."""
    sys.dont_write_bytecode = True
    loader = importlib.machinery.SourceFileLoader("cairn_impl", str(CAIRN))
    spec = importlib.util.spec_from_loader("cairn_impl", loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


cairn_impl = load_cairn()


def today():
    return date.today().isoformat()


def issue_text(id="CN-001", title="Alpha", status="open", priority=2,
               type="task", body="\n", extra=(), acceptance="It works.",
               created=None, blocked_by=None, files=None, feature=None,
               assignee=None, closed=None):
    """Build one issue file's exact bytes, fields in ISSUE_ORDER."""
    fields = [
        "id: %s" % id,
        "title: %s" % title,
        "status: %s" % status,
        "priority: %s" % priority,
        "type: %s" % type,
        "feature:%s" % (" " + feature if feature else ""),
        "blocked_by:%s" % (" [%s]" % ", ".join(blocked_by) if blocked_by else ""),
        "files:%s" % (" [%s]" % ", ".join(files) if files else ""),
        "acceptance:%s" % (" " + acceptance if acceptance else ""),
        "assignee:%s" % (" " + assignee if assignee else ""),
        "created: %s" % (created or today()),
        "closed:%s" % (" " + closed if closed else ""),
    ]
    fields.extend(extra)
    return "---\n%s\n---\n%s" % ("\n".join(fields), body)


class CairnTestCase(unittest.TestCase):
    """A temp git repo with .cairn initialised and one commit on HEAD."""

    initial_commit = True
    run_init = True

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="cairn-test-")
        self.addCleanup(self._tmp.cleanup)
        base = Path(self._tmp.name)
        self.home = base / "home"
        self.repo = base / "repo"
        self.home.mkdir()
        self.repo.mkdir()
        (self.home / "gitconfig").write_text("")
        self.env = dict(os.environ)
        self.env.update({
            "HOME": str(self.home),
            "GIT_CONFIG_GLOBAL": str(self.home / "gitconfig"),
            "GIT_CONFIG_SYSTEM": str(self.home / "gitconfig-system"),
            "GIT_CONFIG_NOSYSTEM": "1",
            "PYTHONDONTWRITEBYTECODE": "1",
        })
        self.env.pop("GIT_AUTHOR_NAME", None)
        self.env.pop("GIT_COMMITTER_NAME", None)
        self.git("init", "-q", ".")
        self.git("config", "user.name", "Test User")
        self.git("config", "user.email", "test@example.invalid")
        if self.initial_commit:
            self.commit("first")
        if self.run_init:
            self.cairn("init")

    def git(self, *args):
        done = subprocess.run(("git",) + args, cwd=str(self.repo), env=self.env,
                              capture_output=True, text=True)
        if done.returncode != 0:
            raise AssertionError("git %s failed: %s" % (" ".join(args), done.stderr))
        return done.stdout.strip()

    def commit(self, message):
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "--short", "HEAD")

    def cairn(self, *args, expect=0):
        done = subprocess.run([sys.executable, str(CAIRN)] + list(args),
                              cwd=str(self.repo), env=self.env,
                              capture_output=True, text=True)
        if expect is not None and done.returncode != expect:
            raise AssertionError(
                "cairn %s exited %d, expected %d\nstdout:\n%s\nstderr:\n%s"
                % (" ".join(args), done.returncode, expect, done.stdout, done.stderr))
        return done

    # paths and file access -------------------------------------------------

    @property
    def issues(self):
        return self.repo / ".cairn" / "issues"

    def issue_path(self, key):
        matches = sorted(self.issues.glob("%s-*.md" % key))
        if len(matches) != 1:
            raise AssertionError("expected one file for %s, found %s" % (key, matches))
        return matches[0]

    def read(self, path):
        return Path(path).read_bytes().decode("utf-8")

    def write_issue(self, name, text):
        path = self.issues / name
        path.write_bytes(text.encode("utf-8"))
        return path

    # small parsers over CLI output ----------------------------------------

    def check_counts(self, done):
        """(problems, issues) as the check summary line reports them."""
        match = CHECK_RE.search(done.stdout)
        if not match:
            raise AssertionError("no check summary in:\n%s" % done.stdout)
        return int(match.group(1)), int(match.group(2))

    def problem_lines(self, done):
        """Every line check printed that is not the summary."""
        return [line for line in done.stdout.strip().split("\n")
                if line and not CHECK_RE.match(line)]

    def frontmatter(self, text):
        lines = text.split("\n")
        return lines[1:lines.index("---", 1)]

    def body_of(self, text):
        lines = text.split("\n")
        return "\n".join(lines[lines.index("---", 1) + 1:])

    def changed_fields(self, before, after):
        """Keys whose frontmatter line differs, asserting nothing moved."""
        old, new = self.frontmatter(before), self.frontmatter(after)
        self.assertEqual([line.split(":")[0] for line in old],
                         [line.split(":")[0] for line in new],
                         "field order or membership changed")
        return {old[i].split(":")[0] for i in range(len(old)) if old[i] != new[i]}

    def temp_leftovers(self):
        cairn_dir = self.repo / ".cairn"
        return sorted(str(p.relative_to(self.repo)) for p in cairn_dir.rglob("*")
                      if p.name.endswith(".tmp") or p.name.startswith(".cairn-"))


class BareRepoTestCase(CairnTestCase):
    """A git repo with no commit and no .cairn yet."""

    initial_commit = False
    run_init = False
