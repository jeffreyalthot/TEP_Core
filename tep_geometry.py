"""Ideal membership: exact Groebner decisions and bounded TEP certificates."""
import sympy as s
from tep_proof import search
from tep_verifier import verify

def membership(xs,fs,g,degree=2):
    basis=s.groebner(fs,*xs,domain=s.QQ)
    _,r=basis.reduce(g)
    cert=search(xs,fs,g,degree) if r==0 else None
    return {'remainder':str(r),'status':'CERTIFIED' if cert and verify(cert) else 'SYMBOLIC_MEMBER' if r==0 else 'NON_MEMBER_SYMBOLIC','certificate':cert}
