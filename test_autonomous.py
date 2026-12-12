import tempfile, unittest, json
from pathlib import Path
import sympy as s
from tep_autonomous import run, candidates, models, bound_certificate
from tep_proof import search

class AutonomousTests(unittest.TestCase):
    def test_residual(self):
        r,_=candidates(*models()['Riemann']); self.assertNotEqual(r,0)
    def test_local(self):
        r,_=candidates(*models()['P_NP']); self.assertEqual(r,0)
    def test_resume(self):
        with tempfile.TemporaryDirectory() as p:
            a=run(p,0,2); b=run(p,0,2)
            self.assertEqual(a['total_attempts'],2); self.assertEqual(b['total_attempts'],4)
            self.assertEqual(b['integral_proofs'],0)
    def test_binding(self):
        x=s.Symbol('x'); c=search((x,),[x],x,0)
        self.assertTrue(bound_certificate(c,(x,),[x],x))
        self.assertFalse(bound_certificate(c,(x,),[x-1],x))
    def test_tamper(self):
        with tempfile.TemporaryDirectory() as p:
            run(p,0,1); f=Path(p)/'state.json'; a=json.loads(f.read_text());a['model_hash']='bad';f.write_text(json.dumps(a))
            with self.assertRaises(ValueError): run(p,0,1)
    def test_seven(self):
        with tempfile.TemporaryDirectory() as p:
            a=run(p,0,1);self.assertEqual(len(a['problems']),7)
            self.assertTrue(all(v['full_statement']=='NOT_PROVED' for v in a['problems'].values()))
