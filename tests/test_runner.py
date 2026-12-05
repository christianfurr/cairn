import os
import sys
import threading
from unittest import mock

from support import CairnTestCase, cairn_impl as app


class RunnerTests(CairnTestCase):
    def run_fake(self, program, cancel=False):
        executable = self.repo / 'fake-agent'
        executable.write_text('#!' + sys.executable + '\n' + program)
        executable.chmod(0o700)
        chats = app.Chats(self.repo)
        created = chats.create()
        chat, error = chats.claim(created['id'])
        self.assertIsNone(error)
        bus = app.Broadcaster()
        events = bus.subscribe()
        with mock.patch.object(app, 'AGENT_BINARY', str(executable)):
            thread = threading.Thread(target=app.run_agent,
                                      args=(self.repo, 'test', bus, chats, chat))
            thread.start()
            if cancel:
                self.assertIsNone(chats.stop(chat['id']))
            thread.join(timeout=10)
            if thread.is_alive():
                chats.stop(chat['id'])
                thread.join(timeout=5)
            self.assertFalse(thread.is_alive(), 'runner hung')
        self.assertEqual(chats.running_count(), 0)
        records = []
        while not events.empty():
            records.append(events.get())
        self.assertTrue(any('"kind": "end"' in e for e in records))
        with app.repository_lock(self.repo, 'runner', blocking=False):
            pass
        return records

    def test_full_stderr_and_malformed_events_do_not_hang(self):
        records = self.run_fake('import sys\nsys.stderr.write("x" * 1048576)\nsys.stderr.flush()\n'
                                'print("[]")\nprint("not json")\n'
                                'print(\'{"type":"result","is_error":false}\')\n')
        self.assertTrue(any('"kind": "result"' in e for e in records))

    def test_early_cancel_releases_busy_state(self):
        self.run_fake('import time\ntime.sleep(30)\n', cancel=True)

    def test_two_registries_cannot_run_in_same_repository(self):
        first, second = app.Chats(self.repo), app.Chats(self.repo)
        a, b = first.create(), second.create()
        chat, error = first.claim(a['id'])
        try:
            self.assertIsNone(error)
            self.assertIsNotNone(second.claim(b['id'])[1])
        finally:
            chat['lease'].__exit__(None, None, None)

    def test_spawn_failure_releases_repo(self):
        chats = app.Chats(self.repo)
        chat, error = chats.claim(chats.create()['id'])
        with mock.patch.object(app, 'AGENT_BINARY', '/nonexistent/cairn-agent'):
            app.run_agent(self.repo, 'test', app.Broadcaster(), chats, chat)
        self.assertEqual(chats.running_count(), 0)
        with app.repository_lock(self.repo, 'runner', blocking=False):
            pass
