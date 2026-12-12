import unittest,copy
from tep_topology import certificate,examples
from tep_topology_verify import verify

class TopologyTests(unittest.TestCase):
    def case(self,name,expected,euler):
        c=certificate(examples()[name]); self.assertEqual(c['betti'],expected); self.assertEqual(c['euler'],euler); self.assertTrue(verify(c))
    def test_circle(self):self.case('circle',[1,1],0)
    def test_disk(self):self.case('disk',[1,0,0],1)
    def test_s2(self):self.case('sphere_S2',[1,0,1],2)
    def test_s3(self):self.case('sphere_S3',[1,0,0,1],0)
    def test_components(self):self.case('two_components',[2,0],2)
    def test_torus(self):self.case('torus_7_vertices',[1,2,1],0)
    def test_vertex(self):self.assertEqual(certificate([[0]])['betti'],[1])
    def test_bad_facet(self):
        with self.assertRaises(ValueError):certificate([[0,0]])
    def test_empty(self):
        with self.assertRaises(ValueError):certificate([])
    def test_tamper_betti(self):
        c=certificate(examples()['circle']); c['betti'][1]=0; self.assertFalse(verify(c))
    def test_tamper_trace(self):
        c=certificate(examples()['circle']); c['pivot_traces'][0][0][3]='999'; self.assertFalse(verify(c))
    def test_tamper_ranks(self):
        c=certificate(examples()['disk']); c['ranks'][1]=0; self.assertFalse(verify(c))
