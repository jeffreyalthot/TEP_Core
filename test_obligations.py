import copy, unittest
from tep_obligations import run
from tep_obligations_verify import verify

class ObligationsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.result=run(100)
    def test_all(self): self.assertTrue(all(verify(self.result).values()))
    def test_scope(self):
        r=copy.deepcopy(self.result);r['integral_proofs']=7
        self.assertFalse(verify(r)['scope'])
    def test_mutations(self):
        for key,field,value in [('Riemann','a','1/2'),('P_NP','cost',0),('Navier_Stokes','H2_squared','0'),('Yang_Mills','gap','0'),('BSD','multiple',['0','0']),('Hodge','type',[1,1]),('Poincare','x',[0,1,2,3,4])]:
            with self.subTest(key=key):
                r=copy.deepcopy(self.result);r['results'][key]['witness'][field]=value
                self.assertFalse(verify(r)[key])
    def test_bound(self):
        with self.assertRaises(ValueError):run(0)
