import unittest,copy
from tep_hodge_discrete import certificate
from tep_hodge_discrete_verify import verify
from tep_topology import examples
class TestHodge(unittest.TestCase):
    def test_examples(self):
        expected=[[1,1],[1,0,0],[1,0,1],[1,0,0,1],[2,0],[1,2,1]]
        for f,b in zip(examples().values(),expected):
            c=certificate(f); self.assertTrue(verify(c)); self.assertEqual([r['betti'] for r in c['degrees']],b)
    def test_bad_dimension(self):
        c=certificate(examples()['circle']); c['degrees'][0]['betti']=2; self.assertFalse(verify(c))
    def test_bad_vector(self):
        c=certificate(examples()['circle']); c['degrees'][0]['basis'][0][0]='99'; self.assertFalse(verify(c))
    def test_zero_vector(self):
        c=certificate(examples()['circle']); c['degrees'][0]['basis']=[['0']]*3; self.assertFalse(verify(c))
    def test_vertex(self):
        self.assertTrue(verify(certificate([[0]])))
if __name__=='__main__': unittest.main()
