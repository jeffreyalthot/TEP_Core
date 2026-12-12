import unittest
from tep_complexity import witness
from tep_complexity_verify import verify
class ComplexityTests(unittest.TestCase):
    def test_all_small(self):
        for n in range(1,9):
            for mask in range((1<<n)-1):
                q=[i for i in range(n) if mask>>i&1]
                self.assertTrue(verify(witness(n,q)))
    def test_full(self): self.assertIsNone(witness(4,range(4)))
    def test_repeat(self): self.assertTrue(verify(witness(3,[1,1,1])))
    def test_forgery(self):
        c=witness(3,[1]); c['alternative']=1; self.assertFalse(verify(c))
    def test_scope(self):
        c=witness(3,[1]); c['scope']='P!=NP'; self.assertFalse(verify(c))
    def test_invalid(self):
        with self.assertRaises(ValueError): witness(3,[3])
