import unittest
from tep_semantic import search
from tep_semantic_verify import countermodel
from tep_adaptive import objectives
class SemanticTests(unittest.TestCase):
    def test_seven(self):
        for f in objectives().values():
            r=search(f,1,100); self.assertEqual(r['status'],'ABSTRACT_COUNTERMODEL'); self.assertTrue(countermodel(f,r['model']))
    def test_identity(self):
        a=('p','A'); self.assertEqual(search(('imp',a,a),1,100)['status'],'ABSTRACT_EXHAUSTED')
    def test_resume(self):
        f=objectives()['Riemann']; r=search(f,1,1); self.assertEqual(r['status'],'UNKNOWN'); self.assertEqual(search(f,1,100,r['next_offset'])['status'],'ABSTRACT_COUNTERMODEL')
    def test_malformed(self):
        self.assertFalse(countermodel(objectives()['Riemann'],{'size':1}))
if __name__=='__main__': unittest.main()
