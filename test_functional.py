import unittest
from fractions import Fraction as Q
from tep_functional import certificate,search
from tep_functional_verify import verify
M=[[(1,0,0),[0,'1/2',0],[0,0,0]],[(-1,0,0),[0,'1/2',0],[0,0,0]]]
class Functional(unittest.TestCase):
    def test_energy(self):self.assertEqual(certificate(M)['energy'],'1/2')
    def test_gradient(self):self.assertEqual(certificate(M)['gradient'],'1/2')
    def test_sobolev(self):self.assertEqual(certificate(M,order=2)['sobolev'],'2')
    def test_decay(self):self.assertEqual(certificate(M,viscosity='2')['energy_derivative'],'-2')
    def test_divergence(self):self.assertTrue(certificate(M)['divergence_free'])
    def test_forgery(self):
        c=certificate(M);c['energy']='0';self.assertFalse(verify(c))
    def test_reality(self):
        with self.assertRaises(ValueError):certificate(M[:1])
    def test_search(self):self.assertEqual(search(M,'1/10',32)['status'],'CERTIFIED')
    def test_limit(self):self.assertEqual(search(M,'1/1000',1)['status'],'INCONCLUSIVE')
    def test_tail(self):self.assertEqual(certificate(M,cutoff=1)['tail'],'0')
    def test_non_solenoidal(self):
        m=[[(1,0,0),[1,0,0],[0,0,0]],[(-1,0,0),[1,0,0],[0,0,0]]];self.assertFalse(certificate(m)['divergence_free'])
