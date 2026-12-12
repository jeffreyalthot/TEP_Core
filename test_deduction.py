import unittest
from tep_deduction_verify import check,subst
from tep_deduction import prove
P=lambda x: ('p','P',x)
class Deduction(unittest.TestCase):
    def test_universal(self):
        g=('all','?x',('imp',P('?x'),P('?x')))
        self.assertEqual(prove([],g)['status'],'PROVED_CONDITIONAL')
    def test_existential(self):
        self.assertEqual(prove([P('0')],('ex','?x',P('?x')))['status'],'PROVED_CONDITIONAL')
    def test_bad_generalization(self):
        self.assertFalse(check([P('?v')],('all','?x',P('?x')),('all_i','?v',('hyp',))))
    def test_bad_witness(self):
        self.assertFalse(check([P('0')],('ex','?x',P('?x')),('ex_i','1',('hyp',))))
    def test_capture(self):
        with self.assertRaises(ValueError): subst(('all','?y',P('?x')),'?x','?y')
    def test_induction(self):
        ctx=[P('0'),('all','?x',('imp',P('?x'),P(('S','?x'))))]
        g=('all','?x',P('?x'))
        p=('induction','?v',('hyp',),('imp_e',P('?v'),('all_e',ctx[1],'?v',('hyp',)),('hyp',)))
        self.assertTrue(check(ctx,g,p,True)); self.assertFalse(check(ctx,g,p,False)); self.assertFalse(check(ctx[:1],g,p,True))
    def test_exists_elim(self):
        a=('ex','?x',P('?x')); g=('ex','?y',P('?y'))
        p=('ex_e',a,'?v',('hyp',),('ex_i','?v',('hyp',)))
        self.assertTrue(check([a],g,p)); self.assertFalse(check([a],P('?v'),('ex_e',a,'?v',('hyp',),('hyp',))))
    def test_unknown(self): self.assertEqual(prove([],P('0'))['status'],'UNKNOWN')
    def test_contradiction(self):
        a=P('0'); neg=('imp',a,('false',)); p=('raa',('imp_e',neg,('hyp',),('hyp',)))
        # direct contradiction elimination instead of relying on arbitrary hypotheses
        self.assertTrue(check([('false',)],a,('false_e',('hyp',))))
        self.assertFalse(check([],a,p))
if __name__=='__main__': unittest.main()
