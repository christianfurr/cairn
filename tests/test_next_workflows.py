import json
import subprocess
import sys
from pathlib import Path
from support import CairnTestCase, cairn_impl as app, CAIRN, REPO_ROOT


class WorkflowTests(CairnTestCase):
    def test_disposable_demo_refuses_existing_directory(self):
        destination=self.repo/'demo'
        self.cairn('demo',str(destination))
        result=subprocess.run([sys.executable,str(CAIRN),'ready'],cwd=destination,capture_output=True,text=True)
        self.assertEqual(result.returncode,0)
        self.assertIn('CN-001',result.stdout);self.assertNotIn('CN-002',result.stdout)
        before=(destination/'README.md').read_bytes()
        self.cairn('demo',str(destination),expect=1)
        self.assertEqual(before,(destination/'README.md').read_bytes())

    def test_handoff_is_bounded_and_records_no_runtime_initialization(self):
        self.cairn('new','Task','--acceptance','Works.')
        before={p:p.read_bytes() for p in (self.repo/'.cairn').rglob('*.md')}
        result=self.cairn('handoff','1','--format','json','--max-bytes','2048')
        data=json.loads(result.stdout)
        self.assertIn('CN-001',data['next_ready']);self.assertLessEqual(len(result.stdout.encode()),2048)
        self.assertFalse((self.repo/'.git/cairn/runtime').exists())
        self.assertEqual(before,{p:p.read_bytes() for p in (self.repo/'.cairn').rglob('*.md')})

    def test_map_proposal_preserves_stamp_and_rejects_stale_source(self):
        path=self.repo/'.cairn/MAP.md'
        path.write_text(path.read_text()+'\nMissing code at `src/missing.py`.\n')
        original=app.parse_document(path).get('verified_at_sha')
        plan=json.loads(self.cairn('map','--suggest').stdout)
        self.assertTrue(plan['proposals'])
        proposal=self.repo/'proposal.json';proposal.write_text(json.dumps(plan))
        self.cairn('map','--apply',str(proposal),'--select','0')
        self.assertEqual(app.parse_document(path).get('verified_at_sha'),original)
        self.cairn('map','--apply',str(proposal),'--select','0',expect=1)

    def test_repair_preserves_original_bytes_and_detects_intervening_edits(self):
        self.cairn('new','Task','--acceptance','Works.')
        path=self.issue_path('CN-001');original=path.read_bytes().replace(b'\n',b'\r\n');path.write_bytes(original)
        plan=json.loads(self.cairn('repair').stdout);self.assertEqual(plan['manual_review'],[])
        proposal=self.repo/'repair.json';proposal.write_text(json.dumps(plan))
        self.cairn('repair','--apply',str(proposal))
        self.assertNotIn(b'\r',path.read_bytes())
        journal=next((self.repo/'.git/cairn/runtime').glob('repair-*.json'))
        self.assertEqual(json.loads(journal.read_text())['edits'][0]['before'].encode(),original)
        path.write_bytes(path.read_bytes()+b'\nUser change.\n')
        self.cairn('repair','--resume',str(journal),expect=1)
        self.assertIn(b'User change',path.read_bytes())

    def test_codex_skill_install_is_explicit_and_preserves_owner_instructions(self):
        owner=self.repo/'AGENTS.md';owner.write_text('Owner instructions.')
        command=[sys.executable,str(REPO_ROOT/'scripts/install.py'),'--prefix',str(self.home/'tools'),'--agent','codex']
        subprocess.run(command,env=self.env,check=True,capture_output=True)
        self.assertTrue((self.home/'.agents/skills/cairn/SKILL.md').is_file())
        self.assertEqual(owner.read_text(),'Owner instructions.')

    def test_interrupted_multi_file_repair_resumes_without_losing_originals(self):
        import argparse,contextlib,io
        from unittest import mock
        for title in ('First','Second'):self.cairn('new',title,'--acceptance','Works.')
        for path in self.issues.glob('*.md'):path.write_bytes(path.read_bytes().replace(b'\n',b'\r\n'))
        plan=json.loads(self.cairn('repair').stdout);proposal=self.repo/'plan.json';proposal.write_text(json.dumps(plan))
        original=app.write_atomic;counter=[0]
        def fail_second(path,text):
            if Path(path).parent==self.issues:
                counter[0]+=1
                if counter[0]==2:raise OSError('injected interruption')
            return original(path,text)
        with mock.patch.object(app,'find_root',return_value=self.repo),mock.patch.object(app,'write_atomic',side_effect=fail_second),contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(OSError):app.cmd_repair(argparse.Namespace(apply=str(proposal),resume=None))
        journal=next((self.repo/'.git/cairn/runtime').glob('repair-*.json'))
        self.cairn('repair','--resume',str(journal))
        self.assertTrue(all(b'\r' not in p.read_bytes() for p in self.issues.glob('*.md')))
        self.assertEqual(len(json.loads(journal.read_text())['edits']),2)

    def test_duplicate_identity_preview_lists_affected_references(self):
        self.cairn('new','First','--acceptance','Works.')
        original=self.issue_path('CN-001');(self.issues/'CN-001-duplicate.md').write_bytes(original.read_bytes())
        self.cairn('new','Dependent','--acceptance','Works.','--blocked-by','1')
        plan=json.loads(self.cairn('repair').stdout)
        self.assertTrue(plan['manual_review']);self.assertEqual(plan['reference_review'][0]['id'],'CN-001')
        self.assertEqual(len(plan['reference_review'][0]['duplicate_records']),2)
        self.assertTrue(plan['reference_review'][0]['dependency_users'])

    def test_scaffold_map_is_not_reported_as_verified_guidance(self):
        result=json.loads(self.cairn('doctor','--json').stdout)
        check=next(c for c in result['checks'] if c['name']=='map')
        self.assertFalse(check['ok']);self.assertFalse(check['required'])
        self.assertIn('template only',check['message'])
        context=json.loads(self.cairn('context','--format','json').stdout)
        self.assertTrue(any('template only' in warning for warning in context['warnings']))
