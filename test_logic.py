import unittest
from tep_logic import prove
from tep_logic_verify import verify
from tep_logic_millennium import run
class LogicTests(unittest.TestCase):
    def test_chain(self):
        p=[[1],[-1,2],[-2,3]]; r=prove(p,3); self.assertTrue(verify(p,3,r['proof']))
    def test_open(self): self.assertEqual(prove([[1]],2)['status'],'NOT_ENTAILED_IN_MODEL')
    def test_budget(self): self.assertEqual(prove([[1],[-1,2]],2,0)['status'],'UNKNOWN_BUDGET')
    def test_forged(self): self.assertFalse(verify([[1]],2,[{'parents':[0,1],'pivot':1,'clause':[]}]))
    def test_wrong_goal(self): self.assertFalse(verify([[1]],2,prove([[1]],1)['proof']))
    def test_millennium(self):
        r=run(); self.assertEqual(len(r),7); self.assertTrue(all(x['global_status']=='NOT_PROVED_BY_TEP' for x in r.values()))
    def test_bad_index(self): self.assertFalse(verify([[1]],1,[{'parents':[-1,0],'pivot':1,'clause':[]}]))
if __name__=='__main__': unittest.main()
