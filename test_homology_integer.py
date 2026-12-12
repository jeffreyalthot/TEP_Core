import unittest,copy
from tep_homology_integer import certificate,cases
from tep_homology_integer_verify import verify
class IntegerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.c={k:certificate(v) for k,v in cases().items()}
    def test_all(self):self.assertTrue(all(verify(x) for x in self.c.values()))
    def test_rp2(self):self.assertEqual(self.c['projective_plane']['homology'][1],{'free':0,'torsion':[2]})
    def test_s3(self):self.assertEqual(self.c['sphere_S3']['group']['status'],'TRIVIAL_CERTIFIED')
    def test_s2(self):self.assertEqual(self.c['sphere_S2']['group']['status'],'TRIVIAL_CERTIFIED')
    def test_disk(self):self.assertEqual(self.c['disk']['group']['status'],'TRIVIAL_CERTIFIED')
    def test_circle(self):self.assertEqual(self.c['circle']['group']['status'],'UNKNOWN')
    def test_torus(self):self.assertEqual(self.c['torus_7_vertices']['homology'][1]['free'],2)
    def test_disconnected(self):self.assertEqual(self.c['two_components']['group']['status'],'UNKNOWN')
    def test_fake_torsion(self):
        c=copy.deepcopy(self.c['projective_plane']);c['homology'][1]['torsion']=[];self.assertFalse(verify(c))
    def test_fake_matrix(self):
        c=copy.deepcopy(self.c['disk']);c['smith'][0]['left'][0][0]+=1;self.assertFalse(verify(c))
    def test_fake_group(self):
        c=copy.deepcopy(self.c['circle']);c['group']['eliminated']=[1];c['group']['remaining']=[];c['group']['status']='TRIVIAL_CERTIFIED';self.assertFalse(verify(c))
    def test_vertex(self):self.assertTrue(verify(certificate([[0]])))
if __name__=='__main__':unittest.main()
