"""Independent arithmetic certificate checker; no SymPy."""
from fractions import Fraction
import json, sys

def verify(c):
    try:
        n=len(c['variables'])
        if n<1 or len(set(c['variables']))!=n: return False
        def poly(items):
            out={}
            for m,v in items:
                if len(m)!=n or any(type(k)!=int or k<0 for k in m): raise ValueError()
                m=tuple(m); out[m]=out.get(m,Fraction(0))+Fraction(v)
            return {m:v for m,v in out.items() if v}
        fs=c['premises']; ms=c['multipliers']; out={}
        if len(fs)!=len(ms): return False
        for f,m in zip(fs,ms):
            for a,u in poly(f).items():
                for b,v in poly(m).items():
                    k=tuple(x+y for x,y in zip(a,b)); out[k]=out.get(k,Fraction(0))+u*v
        return {k:v for k,v in out.items() if v}==poly(c['target'])
    except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError): return False
if __name__=='__main__':
    data=json.load(open(sys.argv[1],encoding='utf8')); certs=[r['certificate'] for r in data if r['certificate'] is not None]; print(f'{sum(map(verify,certs))}/{len(certs)} certificates valid'); sys.exit(0 if certs and all(map(verify,certs)) else 1)
