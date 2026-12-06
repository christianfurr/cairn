import http.client
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path
from unittest import mock
from support import CairnTestCase, cairn_impl as app, CAIRN


class LifecycleTests(CairnTestCase):
    def manager(self):
        for name,file in [('First','first.py'),('Second','second.py'),('Overlap','first.py')]:
            self.cairn('new',name,'--acceptance','Checks pass.','--files',file)
        self.git('add','.');self.commit('Baseline')
        m=app.Coordinator(self.repo,owner=True,allow_parallel=True);self.addCleanup(m.close);return m

    def test_queued_task_uses_the_integrated_base(self):
        m=self.manager();a=m.assign('1');b=m.assign('2');c=m.assign('3')
        Path(a['workspace'],'first.py').write_text('value=1\n')
        m.submit(a['id']);ready=m.check(a['id'],[sys.executable,'-c','pass']);m.integrate(a['id'],ready['candidate_sha'])
        m.tick();new=m.get(c['id']);self.assertEqual(new['state'],'working');self.assertEqual(new['base'],self.git('rev-parse','HEAD'))
        self.assertEqual(Path(new['workspace'],'first.py').read_text(),'value=1\n')

    def test_two_results_recheck_the_combined_code(self):
        m=self.manager();a=m.assign('1');b=m.assign('2')
        Path(a['workspace'],'first.py').write_text('value=1\n');Path(b['workspace'],'second.py').write_text('value=2\n')
        m.submit(a['id']);m.submit(b['id'])
        first=m.check(a['id'],[sys.executable,'-c','import first; assert first.value==1']);m.integrate(a['id'],first['candidate_sha'])
        second=m.check(b['id'],[sys.executable,'-c','import first,second; assert first.value+second.value==3'])
        m.integrate(b['id'],second['candidate_sha']);self.assertTrue((self.repo/'first.py').exists());self.assertTrue((self.repo/'second.py').exists())

    def test_changed_acceptance_invalidates_submission(self):
        m=self.manager();a=m.assign('1');Path(a['workspace'],'first.py').write_text('value=1\n')
        path=self.issue_path('CN-001');path.write_text(path.read_text().replace('Checks pass.','Different acceptance.'))
        with self.assertRaises(app.CairnError):m.submit(a['id'])
        self.assertTrue(Path(a['workspace'],'first.py').exists())

    def test_worker_note_bridge_and_stale_attempt_denial(self):
        m=self.manager();a=m.assign('1')
        server=app.ThreadingHTTPServer(('127.0.0.1',0),app.Handler);server.daemon_threads=True
        server.context={'root':self.repo,'coordinator':m,'allow':'edits','token':'browser-token','bus':app.Broadcaster(),'chats':app.Chats(self.repo)}
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        config=m.home/'coordinator.json';data=json.loads(config.read_text());data['endpoint']='http://127.0.0.1:'+str(server.server_port);app.write_atomic(config,json.dumps(data))
        try:
            result=subprocess.run([sys.executable,str(CAIRN),'note','1','Canonical bridge note.'],cwd=a['workspace'],env=self.env,capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr);self.assertIn('Canonical bridge note.',self.issue_path('CN-001').read_text())
            m.reject(a['id'])
            connection=http.client.HTTPConnection('127.0.0.1',server.server_port,timeout=5)
            connection.request('POST','/api/worker/note',json.dumps({'note':'stale'}),{'Content-Type':'application/json','X-Cairn-Run':a['id'],'X-Cairn-Token':a['generation']})
            response=connection.getresponse();self.assertEqual(response.status,403);response.read();connection.close()
            self.assertNotIn('stale',self.issue_path('CN-001').read_text())
        finally:server.shutdown();server.server_close()

    def test_fake_provider_launch_and_cancellation(self):
        m=self.manager();binpath=self.repo/'bin';binpath.mkdir();fake=binpath/'codex'
        fake.write_text('#!'+sys.executable+'\nimport time\ntime.sleep(30)\n');fake.chmod(0o700)
        with mock.patch.dict(os.environ,{'PATH':str(binpath)+os.pathsep+os.environ['PATH']}):
            run=m.assign('1','codex')
            for _ in range(100):
                if m.get(run['id'])['state']=='running':break
                time.sleep(.02)
            self.assertEqual(m.get(run['id'])['state'],'running')
            m.stop(run['id'])
            for thread in m.threads:thread.join(timeout=5)
            self.assertEqual(m.get(run['id'])['state'],'interrupted')
            self.assertIn('status: in_progress',self.issue_path('CN-001').read_text())
            self.assertTrue(Path(run['workspace']).is_dir())

    def test_state_events_survive_a_new_read_client(self):
        m=self.manager();a=m.assign('1');m.stop(a['id'])
        reader=app.Coordinator(self.repo);events=reader.get(a['id'])['events']
        self.assertTrue(events);self.assertEqual([e['id'] for e in events],sorted(set(e['id'] for e in events)))
        self.assertEqual(events[-1]['state'],'interrupted')

    def test_restart_never_signals_an_unowned_reused_pid(self):
        m=self.manager();run=m.assign('1')
        m.update(run['id'],state='running',pid=os.getpid(),message='Simulated prior coordinator process record')
        m.close()
        restarted=app.Coordinator(self.repo,owner=True,allow_parallel=True);self.addCleanup(restarted.close)
        self.assertEqual(restarted.get(run['id'])['state'],'interrupted')
        with self.assertRaises(app.CairnError):restarted.stop(run['id'])
        with self.assertRaises(app.CairnError):restarted.reject(run['id'])
        self.assertTrue(Path(run['workspace']).exists())

    def test_concurrent_clients_claim_only_once(self):
        import concurrent.futures
        m=self.manager()
        def claim(_):
            try:return m.assign('1')['id']
            except app.CairnError:return None
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            ids=list(pool.map(claim,range(8)))
        self.assertEqual(len([key for key in ids if key]),1)
        self.assertEqual(len(m.list()),1)

    def test_failed_recheck_invalidates_previous_preparation(self):
        m=self.manager();run=m.assign('1');Path(run['workspace'],'first.py').write_text('value=1\n')
        m.submit(run['id']);old=m.check(run['id'],[sys.executable,'-c','pass'])
        with self.assertRaises(app.CairnError):
            m.check(run['id'],[sys.executable,'-c',"open('unexpected.py','w').write('changed')"])
        self.assertEqual(m.get(run['id'])['state'],'awaiting_review')
        with self.assertRaises(app.CairnError):m.integrate(run['id'],old['candidate_sha'])

    def test_batch_scheduling_is_stable_priority_order_and_deduplicated(self):
        m=self.manager();doc=app.parse_document(self.issue_path('CN-002'));doc.set('priority',0);app.save(doc)
        runs=m.assign_batch(['1','2','1'])
        self.assertEqual([r['issue'] for r in runs],['CN-002','CN-001'])
        self.assertEqual(len(m.list()),2)

    def test_event_history_is_bounded_and_monotonic(self):
        m=self.manager();run=m.assign('1')
        for n in range(120):m.update(run['id'],message='Progress '+str(n))
        result=m.get(run['id']);self.assertEqual(len(result['events']),100);self.assertTrue(result['events_truncated'])
        self.assertEqual(len({e['id'] for e in result['events']}),100)
        self.assertEqual(result['events'][-1]['id'],result['sequence'])

    def test_attempt_credentials_are_not_in_public_snapshots(self):
        m=self.manager();run=m.assign('1');public=app.public_payload({'runs':m.list()})
        self.assertNotIn('generation',public['runs'][0]);self.assertIn('generation',m.get(run['id']))

    def test_check_arguments_cannot_export_obvious_credential_literals(self):
        m=self.manager();run=m.assign('1');Path(run['workspace'],'first.py').write_text('value=1\n');m.submit(run['id'])
        with self.assertRaises(app.CairnError):m.check(run['id'],['example-tool','--token','not-a-real-token'])
        self.assertNotIn('not-a-real-token',m.get(run['id']).get('check_command',[]))
