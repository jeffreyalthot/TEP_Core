import unittest,copy
from fractions import Fraction as Q
from tep_complex import certificate,search
from tep_complex_verify import box,log_int,cexp,D,verify
class ComplexTests(unittest.TestCase):
    def test_rounding(self): self.assertTrue(box(Q(1,3))[0]*3<=D<=box(Q(1,3))[1]*3)
    def test_log_one(self): self.assertEqual(log_int(1),(0,0))
    def test_exp_zero(self): self.assertTrue(cexp((box(0),box(0)))[0][0]<=D<=cexp((box(0),box(0)))[0][1])
    def test_region(self):
        c=certificate(['3/4','751/1000','0','1/1000'],64); self.assertTrue(verify(c)); self.assertTrue(c['zero_free'])
    def test_tamper(self):
        c=certificate(['3/4','3/4','0','0'],16); c['eta_box'][0][0]='999'; self.assertFalse(verify(c))
    def test_flag(self):
        c=certificate(['3/4','3/4','0','0'],16); c['zero_free']=not c['zero_free']; self.assertFalse(verify(c))
    def test_domain(self):
        with self.assertRaises(ValueError): certificate(['0','1/2','0','0'],2)
    def test_inconclusive(self): self.assertEqual(search(['49/100','51/100','14','15'],2)['status'],'INCONCLUSIVE')
    def test_search(self): self.assertEqual(search(['3/4','751/1000','0','1/1000'],64)['status'],'ZERO_FREE_RECTANGLE')
if __name__=='__main__': unittest.main()
