import json
import subprocess
import sys
from pathlib import Path
from unittest import mock

from support import CairnTestCase, cairn_impl as app, CAIRN


class ParallelTests(CairnTestCase):
    def setup_manager(self):
        self.cairn('new','First','--acceptance','First works.','--files','first.py')
        self.cairn('new','Second','--acceptance','Second works.','--files','second.py')
        self.cairn('new','Overlap','--acceptance','Overlap works.','--files','first.py')
        self.git('add','.')
        self.commit('Task baseline')
        manager=app.Coordinator(self.repo,owner=True,allow_parallel=True)
        self.addCleanup(manager.close)
        return manager

    def test_two_workspaces_and_scope_queue(self):
        manager=self.setup_manager()
        first=manager.assign('1');second=manager.assign('2');third=manager.assign('3')
        self.assertEqual(first['state'],'working')
        self.assertEqual(second['state'],'working')
        self.assertEqual(third['state'],'queued')
        self.assertIn('scope',third['message'])
        self.assertNotEqual(first['workspace'],second['workspace'])
        Path(first['workspace'],'first.py').write_text('first=1\n')
        self.assertFalse((Path(second['workspace'])/'first.py').exists())
        self.assertFalse((self.repo/'first.py').exists())
        with self.assertRaises(app.CairnError):manager.assign('1')
        with self.assertRaises(app.CairnError):app.Coordinator(Path(first['workspace']),owner=True)

    def test_worker_cli_reads_canonical_and_cannot_close(self):
        manager=self.setup_manager();run=manager.assign('1')
        def call(*args):
            return subprocess.run([sys.executable,str(CAIRN),*args],cwd=run['workspace'],env=self.env,capture_output=True,text=True)
        self.assertIn('agent:'+run['id'],call('show','1').stdout)
        self.assertNotEqual(call('close','1').returncode,0)
        self.assertEqual(call('note','1','Worker finding.').returncode,0)
        self.assertIn('Worker finding.',self.issue_path('CN-001').read_text())
        self.assertNotEqual(call('note','2','Wrong task').returncode,0)

    def test_review_and_combined_integration(self):
        manager=self.setup_manager();run=manager.assign('1')
        Path(run['workspace'],'first.py').write_text('value=42\n')
        submitted=manager.submit(run['id'])
        self.assertEqual(submitted['state'],'awaiting_review')
        self.assertIn('value=42',manager.diff(run['id']))
        prepared=manager.check(run['id'],[sys.executable,'-c','import first; assert first.value == 42'])
        self.assertEqual(prepared['check_exit'],0)
        self.assertEqual(prepared['state'],'prepared')
        accepted=manager.integrate(run['id'],prepared['candidate_sha'])
        self.assertEqual(accepted['state'],'integrated')
        self.assertEqual((self.repo/'first.py').read_text(),'value=42\n')
        self.assertIn('status: closed',self.issue_path('CN-001').read_text())

    def test_out_of_scope_and_dirty_cleanup_preserve_work(self):
        manager=self.setup_manager();run=manager.assign('1')
        Path(run['workspace'],'private.txt').write_text('retain me')
        with self.assertRaises(app.CairnError):manager.submit(run['id'])
        manager.reject(run['id'])
        with self.assertRaises(app.CairnError):manager.cleanup(run['id'])
        self.assertEqual(Path(run['workspace'],'private.txt').read_text(),'retain me')
        with self.assertRaises(app.CairnError):manager.reject(run['id'])

    def test_moved_target_invalidates_approval(self):
        manager=self.setup_manager();run=manager.assign('1')
        Path(run['workspace'],'first.py').write_text('value=42\n')
        manager.submit(run['id'])
        prepared=manager.check(run['id'],[sys.executable,'-c','pass'])
        self.commit('Target changed')
        with self.assertRaises(app.CairnError):manager.integrate(run['id'],prepared['candidate_sha'])
        self.assertFalse((self.repo/'first.py').exists())

    def test_failed_check_never_closes_task(self):
        manager=self.setup_manager();run=manager.assign('1')
        Path(run['workspace'],'first.py').write_text('value=0\n')
        manager.submit(run['id'])
        result=manager.check(run['id'],[sys.executable,'-c','raise SystemExit(2)'])
        self.assertEqual(result['state'],'awaiting_review')
        with self.assertRaises(app.CairnError):manager.integrate(run['id'],result['candidate_sha'])
        self.assertIn('status: in_progress',self.issue_path('CN-001').read_text())

    def test_reconcile_after_git_success_and_ledger_failure(self):
        manager=self.setup_manager();run=manager.assign('1')
        Path(run['workspace'],'first.py').write_text('value=1\n')
        manager.submit(run['id']);result=manager.check(run['id'],[sys.executable,'-c','pass'])
        original=app.transition
        with mock.patch.object(app,'transition',side_effect=OSError('injected ledger failure')):
            with self.assertRaises(OSError):manager.integrate(run['id'],result['candidate_sha'])
        self.assertEqual(manager.get(run['id'])['state'],'reconciliation')
        self.assertEqual(manager.finalize(run['id'])['state'],'integrated')
        self.assertEqual(self.issue_path('CN-001').read_text().count('Accepted '),1)
