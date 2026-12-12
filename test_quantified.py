import unittest,copy
from tep_quantified import prove,unify
from tep_quantified_verify import verify
from tep_quantified_millennium import run
class Tests(unittest.TestCase):
    def setUp(self):
        self.f=[['edge','a','b'],['edge','b','c']]
        self.r=[([['edge','?x','?y']],['path','?x','?y']),([['path','?x','?y'],['edge','?y','?z']],['path','?x','?z'])]
        self.g=['path','a','c']
    def test_transitive(self):
        p=prove(self.f,self.r,self.g); self.assertEqual(p['status'],'PROVED_LOCAL'); self.assertTrue(verify(self.f,self.r,self.g,p['proof']))
    def test_wrong_goal(self):
        self.assertEqual(prove(self.f,self.r,['path','c','a'])['status'],'NOT_ENTAILED_IN_HORN_MODEL')
    def test_budget(self): self.assertEqual(prove(self.f,self.r,self.g,0)['status'],'UNKNOWN_BUDGET')
    def test_repeated_variable(self): self.assertIsNone(unify(['p','?x','?x'],['p','a','b'],{}))
    def test_unbound(self):
        with self.assertRaises(ValueError): prove(self.f,[([],['p','?x'])],self.g)
    def test_tampered(self):
        p=prove(self.f,self.r,self.g)['proof']; p[-1]['atom']=['path','c','a']; self.assertFalse(verify(self.f,self.r,self.g,p))
    def test_fake_premise(self):
        p=prove(self.f,self.r,self.g)['proof']; self.assertFalse(verify([],self.r,self.g,p))
    def test_seven(self):
        r=run(); self.assertEqual(len(r),7); self.assertTrue(all(x['global_status']=='NOT_PROVED_BY_TEP' for x in r.values()))
    def test_existential_witness(self):
        # A ground instance supplies a witness for existence, not a universal claim.
        self.assertTrue(verify(self.f,[],['edge','a','b'],[]))
    def test_no_universal_from_instance(self):
        self.assertEqual(prove([['p','a']],[],['p','fresh'])['status'],'NOT_ENTAILED_IN_HORN_MODEL')
