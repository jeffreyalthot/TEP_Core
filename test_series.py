import unittest
from fractions import Fraction as Q
from tep_series import certificate,search
from tep_series_verify import verify
class TestSeries(unittest.TestCase):
    def test_p(self): self.assertTrue(verify(certificate('p_series',10,'2')))
    def test_geometric(self): self.assertTrue(verify(certificate('geometric',10,'1/2')))
    def test_negative_ratio(self): self.assertTrue(verify(certificate('geometric',10,'-1/2')))
    def test_alternating(self): self.assertTrue(verify(certificate('alternating_harmonic',10,'0')))
    def test_tampered(self):
        c=certificate('p_series',10,'2'); c['upper']='0'; self.assertFalse(verify(c))
    def test_divergent(self):
        with self.assertRaises(ValueError): certificate('p_series',10,'1')
        with self.assertRaises(ValueError): certificate('geometric',10,'1')
    def test_search(self):
        r=search('p_series','2','1/100',20); self.assertEqual(r['status'],'CERTIFIED'); self.assertTrue(verify(r['certificate']))
    def test_exhaustion(self):
        r=search('p_series','2','1/100000',5); self.assertEqual(r['status'],'BOUND_NOT_FOUND'); self.assertEqual(len(r['trace']),5)
    def test_tighter(self):
        a=certificate('p_series',10,'2'); b=certificate('p_series',20,'2'); self.assertLess(Q(b['upper'])-Q(b['lower']),Q(a['upper'])-Q(a['lower']))
