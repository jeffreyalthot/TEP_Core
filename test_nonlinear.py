import unittest,copy
import sympy as s
from tep_nonlinear import compute,examples
from tep_nonlinear_verify import verify
from tep_gauge import demo,curvature,bianchi
class Nonlinear(unittest.TestCase):
    def setUp(self):self.data=examples()
    def test_shear(self):
        c=compute(self.data['shear']);self.assertTrue(verify(c));self.assertEqual(c['convection'],[]);self.assertEqual(c['energy_derivative'],'-1')
    def test_interactions(self):
        c=compute(self.data['interaction']);self.assertTrue(verify(c));self.assertTrue(c['projected']);self.assertEqual(c['transfer'],'0')
    def test_tamper(self):
        c=compute(self.data['interaction']);c['energy']='0';self.assertFalse(verify(c))
    def test_missing_pair(self):
        c=compute(self.data['interaction']);c['pair_order'].pop();self.assertFalse(verify(c))
    def test_fake_global(self):
        c=compute(self.data['shear']);c['global_status']='PROVED';self.assertFalse(verify(c))
    def test_divergence(self):
        with self.assertRaises(ValueError):compute([[(1,0,0),[1,0,0],[0,0,0]],[(-1,0,0),[1,0,0],[0,0,0]]])
    def test_nonreal(self):
        with self.assertRaises(ValueError):compute(self.data['shear'][:1])
    def test_viscosity(self):
        c=compute(self.data['shear'],'9/5');self.assertTrue(verify(c));self.assertEqual(c['energy_derivative'],'-9/5')
    def test_gauge(self):self.assertTrue(demo()['identity_verified'])
    def test_curvature(self):
        x,y=s.symbols('x y');A=[s.zeros(2),s.diag(x,-x)];self.assertEqual(curvature(A,(x,y))[0,1],s.diag(1,-1))
    def test_antisymmetry(self):
        x,y=s.symbols('x y');A=[s.Matrix([[0,x],[0,0]]),s.Matrix([[0,0],[y,0]])];F=curvature(A,(x,y));self.assertEqual(F[0,1],-F[1,0])
if __name__=='__main__':unittest.main()
