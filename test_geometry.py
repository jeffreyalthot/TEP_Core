import unittest,copy
from fractions import Fraction as Q
import sympy as s
from tep_elliptic import Curve
from tep_elliptic_verify import verify
from tep_geometry import membership

class GeometryTests(unittest.TestCase):
    def test_singular(self):
        with self.assertRaises(ValueError):Curve(0,0)
    def test_composite(self):
        with self.assertRaises(ValueError):Curve(-1,0,9)
    def test_off_curve(self):
        with self.assertRaises(ValueError):Curve(-1,0).point((2,2))
    def test_torsion(self):self.assertIsNone(Curve(-1,0).mul(2,(0,0)))
    def test_double(self):self.assertEqual(Curve(-2,1).mul(2,(1,0)),None)
    def test_rational(self):self.assertEqual(Curve(-2,0).mul(2,(2,2)),(Q(9,4),Q(-21,8)))
    def test_negative(self):self.assertEqual(Curve(-2,0).mul(-1,(2,2)),(Q(2),Q(-2)))
    def test_counts(self):
        for p in (5,7,11,13,17,19,23,29,31):self.assertTrue(verify(Curve(-1,0,p).count()))
    def test_tamper(self):
        c=Curve(-1,0,5).count();c['N']+=1;self.assertFalse(verify(c))
    def test_duplicate(self):
        c=Curve(-1,0,5).count();c['counts'][0]=c['counts'][1];self.assertFalse(verify(c))
    def test_member(self):
        x,y=s.symbols('x y');self.assertEqual(membership((x,y),[x-y,y*y-1],x*x-1)['status'],'CERTIFIED')
    def test_nonmember(self):
        x,y=s.symbols('x y');self.assertEqual(membership((x,y),[x-y],x+1)['status'],'NON_MEMBER_SYMBOLIC')
