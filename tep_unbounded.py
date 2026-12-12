"""Unbounded-by-degree polynomial certificate search. Not a general theorem prover."""
import argparse, itertools, json, math, time
from pathlib import Path
from fractions import Fraction as Q
import sympy as s
from tep_autonomous import models, digest, order, atomic, bound_certificate
from tep_proof import encode


def monomials(n,d):
    if n==1:
        yield (d,); return
    for i in range(d+1):
        for tail in monomials(n-1,d-i): yield (i,)+tail


def add(a,b,c):
    for k,v in b.items():
        a[k]=a.get(k,Q(0))+c*v
        if not a[k]: del a[k]


def sparse_search(xs,fs,g,d):
    """Incremental sparse elimination, tracking polynomial multipliers."""
    basis={}; cols=0
    for degree in range(d+1):
        for m in monomials(len(xs),degree):
            for i in order(len(fs)):
                v={tuple(a+b for a,b in zip(k,m)):Q(str(c)) for k,c in s.Poly(fs[i],*xs,domain=s.QQ).terms() if c}
                witness={(i,m):Q(1)}; cols+=1
                while v:
                    k=max(v)
                    if k not in basis:
                        c=v[k]; basis[k]=({j:x/c for j,x in v.items()},{j:x/c for j,x in witness.items()}); break
                    row,w=basis[k]; c=-v[k]; add(v,row,c); add(witness,w,c)
        # Try target after every degree; no dense matrix or fixed degree cap.
        v={k:Q(str(c)) for k,c in s.Poly(g,*xs,domain=s.QQ).terms() if c}; witness={}
        while v:
            k=max(v)
            if k not in basis: break
            row,w=basis[k]; c=v[k]; add(v,row,-c); add(witness,w,c)
        if not v:
            mult=[s.S(0)]*len(fs)
            for (i,m),c in witness.items(): mult[i]+=s.Rational(c.numerator,c.denominator)*s.prod(x**e for x,e in zip(xs,m))
            cert={'variables':list(map(str,xs)),'premises':[encode(f,xs) for f in fs],'target':encode(g,xs),'multipliers':[encode(p,xs) for p in mult],'degree':degree}
            if not bound_certificate(cert,xs,fs,g): raise RuntimeError('invalid certificate')
            return cert,cols
    return None,cols


def run(output, rounds=None):
    out=Path(output); out.mkdir(parents=True,exist_ok=True); path=out/'progress.json'
    defs=models(); fingerprint=digest({k:[list(map(str,x)),[encode(f,x) for f in fs],encode(g,x)] for k,(x,fs,g) in defs.items()})
    state=json.loads(path.read_text()) if path.exists() else {'fingerprint':fingerprint,'degree':0,'cursor':0,'certificates':{},'events':[],'strategies':{}}
    if state['fingerprint']!=fingerprint: raise ValueError('model changed')
    for name,c in state['certificates'].items():
        if not bound_certificate(c,*defs[name]): raise ValueError('invalid saved certificate')
    done=0
    while rounds is None or done<rounds:
        names=list(defs)
        if state['cursor']==len(names): state['cursor']=0; state['degree']+=1
        name=names[state['cursor']]; xs,fs,g=defs[name]; d=state['degree']; start=time.monotonic()
        if name in state['certificates']:
            status='LOCAL_CERTIFIED'; cols=0; residual='0'
        else:
            residual=str(s.groebner(fs,*xs,domain=s.QQ).reduce(s.expand(g))[1])
            if residual!='0':
                status='OUTSIDE_IDEAL'; cols=0
                state['strategies'][name]={'action':'REQUIRE_NEW_JUSTIFIED_PREMISES','residual':residual}
            else:
                cert,cols=sparse_search(xs,fs,g,d)
                status='LOCAL_CERTIFIED' if cert else 'RETRY_HIGHER_DEGREE'
                if cert: state['certificates'][name]=cert
                else: state['strategies'][name]={'action':'INCREASE_DEGREE','next_degree':d+1}
        state['events'].append({'problem':name,'degree':d,'status':status,'residual':residual,'columns':cols,'seconds':time.monotonic()-start})
        state['cursor']+=1; atomic(path,state); done+=1
        # No useful work remains within these fixed ideals. Do not spin forever.
        if all(k in state['certificates'] or state['strategies'].get(k,{}).get('action')=='REQUIRE_NEW_JUSTIFIED_PREMISES' for k in defs): break
    report={'local_certificates':len(state['certificates']),'integral_proofs':0,'events':len(state['events']),'degree':state['degree'],'strategies':state['strategies'],'scope':'fixed polynomial models only'}
    atomic(out/'report.json',report); return report

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output',required=True); p.add_argument('--rounds',type=int); a=p.parse_args(); print(json.dumps(run(a.output,a.rounds),indent=2))
