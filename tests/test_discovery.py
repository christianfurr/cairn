import json
import subprocess
import sys
from pathlib import Path

from support import CairnTestCase, REPO_ROOT


class DiscoveryTests(CairnTestCase):
    def test_context_follows_blockers_and_marks_truncation(self):
        self.cairn('new', 'Prerequisite', '--acceptance', 'Works.')
        self.cairn('new', 'Dependent', '--acceptance', 'Works.', '--blocked-by', '1')
        result = self.cairn('context', '2', '--format', 'json', '--max-bytes', '4096')
        data = json.loads(result.stdout)
        self.assertEqual(len(data['documents']), 4)
        self.assertIn('CN-002', data['documents'][0]['path'])
        self.assertIn('CN-001', data['documents'][1]['path'])
        path = self.issue_path('CN-002')
        path.write_text(path.read_text() + '\n' + '日本語' * 4000)
        result = self.cairn('context', '2', '--format', 'json', '--max-bytes', '1024')
        data = json.loads(result.stdout)
        self.assertLessEqual(len(result.stdout.encode()), 1024)
        self.assertTrue(data['truncated'])

    def test_search_does_not_follow_external_symlink(self):
        outside = self.repo / 'secret.md'
        outside.write_text('private-needle')
        (self.repo / '.cairn/features/escape').mkdir()
        (self.repo / '.cairn/features/escape/PRD.md').symlink_to(outside)
        self.assertEqual(json.loads(self.cairn('search', 'private-needle', '--json').stdout), [])
        self.cairn('new', 'Public needle', '--acceptance', 'Works.')
        results = json.loads(self.cairn('search', 'needle', '--json', '--kind', 'issues').stdout)
        self.assertTrue(results)
        self.assertTrue(all('/issues/' in r['path'] for r in results))

    def test_map_hints_never_stamp(self):
        path = self.repo / '.cairn/MAP.md'
        before = path.read_bytes()
        (self.repo / 'untracked.py').write_text('pass')
        data = json.loads(self.cairn('map', '--changes').stdout)
        self.assertIn('untracked.py', data['untracked'])
        self.assertEqual(path.read_bytes(), before)

    def test_doctor_does_not_require_claude(self):
        result = json.loads(self.cairn('doctor', '--json').stdout)
        runner = next(c for c in result['checks'] if c['name'] == 'claude')
        self.assertFalse(runner['required'])

    def test_user_install_is_repeatable_and_refuses_conflicts(self):
        prefix = self.repo / 'user prefix'
        skill = prefix / 'skills/cairn'
        command = [sys.executable, str(REPO_ROOT / 'scripts/install.py'),
                   '--prefix', str(prefix), '--skill-dir', str(skill)]
        for _ in range(2):
            subprocess.run(command, check=True, capture_output=True)
        subprocess.run([sys.executable, str(prefix / 'bin/cairn'), 'doctor', '--json'],
                       cwd=self.repo, env=self.env, capture_output=True, check=True)
        target = prefix / 'bin/cairn'
        target.write_text('my own executable')
        result = subprocess.run(command, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(target.read_text(), 'my own executable')
