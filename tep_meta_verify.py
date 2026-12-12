"""Fixed verifier: consequences over Q (or any characteristic-zero field).
A certificate of 1 in <premises, 1-t*goal> proves goal=0 by contradiction.
No generated Python is executed by this checker.
"""
import sympy as s
from tep_autonomous import bound_certificate
from tep_deduction_verify import check,free
from tep_adaptive import freeze
from tep_representation_verify import verify as verify_rep
from tep_representation import equations

def lift(xs,fs,g):
    name='tep_witness'; names={str(x) for x in xs}
    while name in names: name+='_'
    t=s.Symbol(name)
    return tuple(xs)+(t,),list(fs)+[1-t*g],s.S(1)

def polynomial(result,xs,fs,g):
    try:
        method=result['method']; cert=result['certificate']
        if method=='ideal': return bound_certificate(cert,xs,fs,g)
        if method=='radical': return bound_certificate(cert,*lift(xs,fs,g))
        return False
    except (ValueError,TypeError,KeyError): return False

def logic(result,formula):
    try:
        return not free(formula) and check((),formula,freeze(result['proof']))
    except (TypeError,ValueError,KeyError): return False

def representation(result,formula):
    try:
        rep=result['representation']
        return verify_rep(formula,rep) and polynomial(result,*equations(rep))
    except (TypeError,ValueError,KeyError): return False
