"""Release regressions exercise real CLI processes and local HTTP requests."""
import concurrent.futures
import http.client
import json
import threading
import subprocess
import sys
from pathlib import Path

from support import CairnTestCase, cairn_impl as app, issue_text


class PersistenceTests(CairnTestCase):
    def test_leading_whitespace_cannot_bypass_yaml_guard(self):
        self.cairn('new', 'Example', '--acceptance', ' @unreadable', expect=1)
        self.assertEqual(list(self.issues.iterdir()), [])

    def test_carriage_return_in_title_is_rejected(self):
        self.cairn('new', 'Broken\rtitle', '--acceptance', 'Works.', expect=1)
        self.assertEqual(list(self.issues.iterdir()), [])

    def test_control_characters_never_reach_disk(self):
        for flag in ('--acceptance', '--files', '--feature'):
            for control in ('\r', '\n'):
                with self.subTest(flag=flag, control=control):
                    args = ['new', 'Example', '--acceptance', 'Works.']
                    args += [flag, 'first' + control + 'second']
                    self.cairn(*args, expect=1)
                    self.assertEqual(list(self.issues.iterdir()), [])

    def test_concurrent_creates_have_unique_ids(self):
        def create(n):
            return self.cairn('new', 'Same title', '--acceptance', 'Works.')
        with concurrent.futures.ThreadPoolExecutor(max_workers=20) as pool:
            list(pool.map(create, range(20)))
        records = json.loads(self.cairn('ls', '--json').stdout)
        self.assertEqual(len(records), 20)
        self.assertEqual(len({r['id'] for r in records}), 20)

    def test_concurrent_notes_are_not_lost(self):
        self.cairn('new', 'Example', '--acceptance', 'Works.')
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            list(pool.map(lambda n: self.cairn('note', '1', 'Note-%02d' % n), range(20)))
        text = self.issue_path('CN-001').read_text()
        for n in range(20):
            self.assertEqual(text.count('Note-%02d' % n), 1)

    def test_invalid_schema_is_diagnosed(self):
        self.write_issue('CN-001-alpha.md', issue_text(status='banana', priority=99,
                                                     type='banana', title=''))
        result = self.cairn('check', expect=1)
        for field in ('status', 'priority', 'type', 'title'):
            self.assertIn(field, result.stdout)

    def test_drop_transition_matches_http(self):
        path = self.write_issue('CN-001-alpha.md', issue_text())
        before = path.read_bytes()
        self.cairn('drop', '1')
        expected = path.read_bytes()
        path.write_bytes(before)
        app.apply_change(self.repo, '1', 'status', 'dropped')
        self.assertEqual(path.read_bytes(), expected)

    def test_all_transitions_match_cli_bytes(self):
        path = self.write_issue('CN-001-alpha.md', issue_text())
        for command, status in [('start', 'in_progress'), ('close', 'closed'),
                                ('drop', 'dropped'), ('reopen', 'open')]:
            with self.subTest(command=command):
                before = path.read_bytes()
                self.cairn(command, '1')
                expected = path.read_bytes()
                path.write_bytes(before)
                app.apply_change(self.repo, '1', 'status', status)
                self.assertEqual(path.read_bytes(), expected)

    def test_killed_writer_releases_os_lock(self):
        source = str(Path(app.__file__).resolve())
        program = ('import runpy,sys,time; '
                   'm=runpy.run_path(sys.argv[1]); '
                   'lock=m["repository_lock"](sys.argv[2]); '
                   'lock.__enter__(); print("locked",flush=True); time.sleep(30)')
        process = subprocess.Popen([sys.executable, '-c', program, source, str(self.repo)],
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            self.assertEqual(process.stdout.readline().strip(), 'locked')
        finally:
            process.kill()
            process.communicate(timeout=5)
        self.cairn('new', 'After crash', '--acceptance', 'Works.')

    def test_invalid_calendar_date_is_diagnosed(self):
        self.write_issue('CN-001-alpha.md', issue_text(created='2026-02-30'))
        self.assertIn('invalid calendar date', self.cairn('check', expect=1).stdout)


class HttpTests(CairnTestCase):
    def setUp(self):
        super().setUp()
        self.cairn('new', 'Example', '--acceptance', 'Works.')
        self.server = app.ThreadingHTTPServer(('127.0.0.1', 0), app.Handler)
        self.server.daemon_threads = True
        self.server.context = {'root': self.repo, 'allow': 'edits', 'token': 'test-token',
                               'bus': app.Broadcaster(), 'chats': app.Chats()}
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def request(self, method='POST', path='/api/issues/CN-001', headers=None, body=None):
        conn = http.client.HTTPConnection('127.0.0.1', self.server.server_port, timeout=5)
        h = {'Content-Type': 'application/json', 'X-Cairn-Token': 'test-token'}
        h.update(headers or {})
        conn.request(method, path, body or json.dumps({'field': 'status', 'value': 'closed'}), h)
        response = conn.getresponse()
        status, content = response.status, response.read()
        conn.close()
        return status, content

    def test_foreign_origin_cannot_write(self):
        before = self.issue_path('CN-001').read_bytes()
        self.assertEqual(self.request(headers={'Origin': 'https://untrusted.example'})[0], 403)
        self.assertEqual(self.issue_path('CN-001').read_bytes(), before)

    def test_token_and_media_type_are_required(self):
        self.assertEqual(self.request(headers={'X-Cairn-Token': ''})[0], 403)
        self.assertEqual(self.request(headers={'Content-Type': 'text/plain'})[0], 415)

    def test_read_only_is_enforced_server_side(self):
        self.server.context['allow'] = 'ask'
        self.assertEqual(self.request()[0], 403)

    def test_all_mode_can_write(self):
        self.server.context['allow'] = 'all'
        self.assertEqual(self.request()[0], 200)

    def test_json_must_be_an_object(self):
        self.assertEqual(self.request(body='[]')[0], 400)

    def test_foreign_host_cannot_obtain_token(self):
        self.assertEqual(self.request('GET', '/', headers={'Host': 'untrusted.example'})[0], 403)

    def test_large_body_and_non_ascii_token_are_rejected(self):
        self.assertEqual(self.request(body='x' * 65537)[0], 413)
        self.assertEqual(self.request(headers={'X-Cairn-Token': 'é'})[0], 403)

    def test_successful_local_write_and_page(self):
        self.assertEqual(self.request()[0], 200)
        status, body = self.request('GET', '/')
        self.assertEqual(status, 200)
        self.assertIn(b'test-token', body)

    def test_documents_are_read_only_and_contained(self):
        status, body = self.request('GET', '/api/documents')
        self.assertEqual(status, 200)
        self.assertIn('.cairn/MAP.md', json.loads(body)['documents'])
        self.assertEqual(self.request('GET', '/api/document?path=../README.md')[0], 404)
        status, body = self.request('GET', '/api/document?path=.cairn/MAP.md')
        self.assertEqual(status, 200)
        self.assertIn('verified_at_sha', json.loads(body)['text'])
