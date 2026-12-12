import unittest, tempfile, json
from pathlib import Path
import sympy as s
from tep_unbounded import sparse_search, run, monomials
from tep_autonomous import bound_certificate
class Tests(unittest.TestCase):
    def test_degree_above_old_cap(self):
        x=s.Symbol('x'); fs=[x]; g=x**8
        c,_=sparse_search((x,),fs,g,7); self.assertTrue(bound_certificate(c,(x,),fs,g)); self.assertEqual(c['degree'],7)
    def test_insufficient_degree(self):
        x=s.Symbol('x'); self.assertIsNone(sparse_search((x,),[x],x**8,6)[0])
    def test_monomials(self): self.assertEqual(len(list(monomials(3,7))),36)
    def test_nonmember(self):
        x,y=s.symbols('x y'); self.assertIsNone(sparse_search((x,y),[x+y-1],2*x-1,2)[0])
    def test_resume(self):
        with tempfile.TemporaryDirectory() as p:
            a=run(p,2); b=run(p,2); self.assertEqual(b['events'],a['events']+2); self.assertEqual(b['integral_proofs'],0)
    def test_tamper(self):
        with tempfile.TemporaryDirectory() as p:
            run(p,7); f=Path(p)/'progress.json'; a=json.loads(f.read_text()); c=next(iter(a['certificates'].values())); c['target']=[]; f.write_text(json.dumps(a)); self.assertRaises(ValueError,run,p,1)
if __name__=='__main__': unittest.main()
