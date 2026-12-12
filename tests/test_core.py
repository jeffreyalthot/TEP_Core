import unittest
from unittest.mock import patch
import tep_core as t
class TestCore(unittest.TestCase):
    def test_validation(self):
        h=t.double_sha256(7)
        self.assertEqual(t.secondaire(h,7,10),7)
        for x in (None,-1,10,8): self.assertIsNone(t.secondaire(h,x,10))
    def test_hasard(self):
        with patch('tep_core.secrets.randbelow',side_effect=[2,7,3]):
            self.assertEqual(list(t.mecanisme(t.double_sha256(7),10,3)),[7])
    def test_silence(self):
        self.assertEqual(list(t.mecanisme(t.double_sha256(0),10,3,'silence',0)),[])
    def test_equation(self):
        with patch('tep_core.secrets.randbelow',side_effect=[1,55]):
            self.assertEqual(t.resoudre(lambda x: 2*x+15==125,100,2),55)
    def test_echec(self):
        self.assertIsNone(t.resoudre(lambda x:False,10,2))

class TestFidelite(unittest.TestCase):
    def test_arret_original(self):
        with patch('tep_core.secrets.randbelow',side_effect=[2,7,3]) as r:
            v=t.experience(7,10,3)
            self.assertEqual((v['reponse'],v['tentatives'],r.call_count),(7,2,2))
    def test_silence_original(self):
        with patch('tep_core.secrets.randbelow') as r, patch('tep_core.time.sleep') as s:
            v=t.experience(0,10,3,'silence',.01)
            self.assertFalse(v['exact']); self.assertEqual(s.call_count,3); r.assert_not_called()
    def test_zero(self):
        with patch('tep_core.secrets.randbelow',return_value=0):
            self.assertEqual(t.experience(0,10,1)['reponse'],0)
    def test_autre_preimage(self):
        with patch('tep_core.secrets.randbelow',side_effect=[2,7]), patch('tep_core.double_sha256',return_value=b'x'*32):
            self.assertEqual(t.experience(7,10,2)['autres_preimages'],1)
    def test_parametres(self):
        for args in [(0,0),(10,10)]:
            with self.assertRaises(ValueError): t.experience(*args)

if __name__=="__main__": unittest.main()
