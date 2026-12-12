import unittest, itertools, copy
from tep_representation import compile_formula, equations, discover
from tep_representation_verify import verify
class RepresentationTests(unittest.TestCase):
    def test_compile(self):
        p=('p','A'); q=('p','B'); f=('imp',('and',p,q),p)
        r=compile_formula(f); self.assertTrue(verify(f,r))
        xs,fs,g=equations(r)
        for a,b in itertools.product(range(2),repeat=2):
            vals=[]
            for gate in r['gates']:
                op=gate['op']; ix=gate['inputs']
                if op=='p': v={'A':a,'B':b}[gate['atom'][0]]
                elif op=='and': v=vals[ix[0]]*vals[ix[1]]
                else: v=1-vals[ix[0]]+vals[ix[0]]*vals[ix[1]]
                vals.append(v)
            sub=dict(zip(xs,vals)); self.assertTrue(all(z.subs(sub)==0 for z in fs)); self.assertEqual(g.subs(sub),0)
    def test_algebraic_certificate(self):
        from tep_unbounded import sparse_search
        from tep_autonomous import bound_certificate
        p=('p','A'); f=('imp',p,p); args=equations(compile_formula(f))
        cert,_=sparse_search(*args,1); self.assertTrue(bound_certificate(cert,*args))
    def test_tampering(self):
        f=('imp',('p','A'),('p','B')); r=compile_formula(f); r['gates'][r['root']]['op']='and'; self.assertFalse(verify(f,r))
    def test_quantifier(self):
        with self.assertRaises(ValueError): discover(('all','?x',('p','P','?x')))
    def test_no_alias(self):
        f=('imp',('p','A'),('p','A')); r=compile_formula(f); self.assertEqual(len(r['gates']),2)
if __name__=='__main__': unittest.main()
