import unittest
from fractions import Fraction as Q
from tep_zero_band import search
from tep_zero_band_verify import verify
class ZeroBandTests(unittest.TestCase):
    def test_maximum(self):
        r=search(1000); self.assertEqual(r['certificate']['height'],'353/1000'); self.assertEqual(len(r['trace']),1001); self.assertTrue(verify(r['certificate']))
    def test_bad_margin(self):
        c=search(10)['certificate']; c['margin']='1'; self.assertFalse(verify(c))
    def test_bad_height(self):
        c=search(10)['certificate']; c.update(height='1/2',margin='-1/8'); self.assertFalse(verify(c))
    def test_scope(self):
        c=search(10)['certificate']; c['scope']='all complex numbers'; self.assertFalse(verify(c))
    def test_negative(self):
        c=search(10)['certificate']; c['height']='-3/10'; self.assertFalse(verify(c))
    def test_no_claim(self): self.assertFalse(search(10)['integral_proof'])
