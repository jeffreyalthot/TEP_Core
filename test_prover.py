import unittest, copy, json
from pathlib import Path
from fractions import Fraction
from tep_verifier import verify
from tep_explorer import problems
from tep_proof import search
class ProverTests(unittest.TestCase):
    def test_all(self):
        for name,xs,fs,gs,_ in problems():
            with self.subTest(name=name):
                cert=search(xs,fs,gs[0],3); self.assertTrue(verify(cert))
                bad=copy.deepcopy(cert); bad['target']=[[[0]*len(xs),'999']]; self.assertFalse(verify(bad))
    def test_symmetry(self):
        _,xs,fs,gs,_=problems()[0]
        self.assertIsNone(search(xs,fs,gs[1],3))
        x,y=Fraction(1,4),Fraction(3,4)
        self.assertEqual(x+y,1); self.assertNotEqual(2*x-1,0)
    def test_empty(self):
        self.assertFalse(verify({}))
if __name__=='__main__': unittest.main()
