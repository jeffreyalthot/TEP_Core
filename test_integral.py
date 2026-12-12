import unittest, json, copy
from pathlib import Path
from tep_integral import obligations
from tep_proof import encode
from tep_integral_verify import verify_bound

class IntegralTests(unittest.TestCase):
    def test_certificates(self):
        for name,goal,missing,xs,fs,g,scope in obligations():
            with self.subTest(problem=name):
                state=json.loads((Path(__file__).parent/'integral_run'/ (name+'.json')).read_text())
                binding={'variables':list(map(str,xs)),'premises':[encode(f,xs) for f in fs],'target':encode(g,xs)}
                self.assertEqual(state['global_status'],'NOT_PROVED_BY_TEP')
                cert=state['attempts'][-1]['certificate']; self.assertTrue(verify_bound(cert,binding))
                bad=copy.deepcopy(cert); bad['target']=[[[0]*len(xs),'1']]; self.assertFalse(verify_bound(bad,binding))
                bad=copy.deepcopy(cert); bad['premises'].append(bad['target']); bad['multipliers'].append([[[0]*len(xs),'1']]); self.assertFalse(verify_bound(bad,binding))
    def test_jacobi(self):
        from tep_jacobi import jacobi
        result=jacobi(); self.assertEqual(sum(map(len,result['expansions'])),12); self.assertEqual(result['remainder'],{})
if __name__=='__main__': unittest.main()
