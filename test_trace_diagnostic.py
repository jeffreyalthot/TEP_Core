import json, hashlib, tempfile, unittest
from pathlib import Path
from tep_trace_diagnostic import execute, BRIDGES
class TraceTests(unittest.TestCase):
    def test_real_trace(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'session'; r=execute(p,10)
            self.assertTrue(r['local_checks_passed']); self.assertEqual(r['integral_proofs'],0)
            self.assertEqual(set(r['diagnostics']),set(BRIDGES))
            self.assertEqual(r['trace_sha256'],hashlib.sha256((p/'trace.jsonl').read_bytes()).hexdigest())
            events=[json.loads(s) for s in (p/'trace.jsonl').read_text().splitlines()]
            self.assertEqual([x['seq'] for x in events],list(range(1,r['trace_events']+1)))
            self.assertTrue(any(x['module']=='tep_core/__init__.py' for x in events))
            with self.assertRaises(FileExistsError): execute(p,10)
if __name__=='__main__': unittest.main()
