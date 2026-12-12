import unittest, copy
from tep_research_matrix import run, MATRIX
from tep_research_matrix_verify import verify
class ResearchTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=run(1000)
    def test_valid(self): self.assertTrue(verify(self.r))
    def test_inventory(self): self.assertEqual(sum(map(len,MATRIX.values())),35)
    def test_forged_final(self):
        r=copy.deepcopy(self.r);r['integral_proofs']=7;self.assertFalse(verify(r))
    def test_tampering(self):
        changes={'Riemann':('h',999),'P_NP':('models',[]),'Navier_Stokes':('rows',[]),'Yang_Mills':('rows',[]),'BSD':('counts',[1,1,1]),'Hodge':('rows',[]),'Poincare':('facets',[])}
        for name,(key,value) in changes.items():
            with self.subTest(name=name):
                r=copy.deepcopy(self.r);r['results'][name][key]=value;self.assertFalse(verify(r))
