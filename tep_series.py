"""TEP candidate search for exact rational enclosures of infinite series."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import tep_core
from tep_series_verify import verify

def certificate(rule,n,parameter):
    r=Q(parameter)
    if type(n) is not int or not 1<=n<=10000: raise ValueError('n: 1..10000')
    if rule=='p_series' and r.denominator==1 and 2<=r<=10:
        p=int(r); s=sum((Q(1,k**p) for k in range(1,n+1)),Q(0)); lo=s+Q(1,(p-1)*(n+1)**(p-1)); hi=s+Q(1,(p-1)*n**(p-1))
    elif rule=='geometric' and abs(r)<1:
        s=sum((r**k for k in range(n)),Q(0)); e=abs(r)**n/(1-abs(r)); lo=s-e; hi=s+e
    elif rule=='alternating_harmonic' and r==0:
        s=sum((Q((-1)**(k-1),k) for k in range(1,n+1)),Q(0)); t=s+Q((-1)**n,n+1); lo=min(s,t); hi=max(s,t)
    else: raise ValueError('unsupported rule or parameter')
    c=dict(rule=rule,n=n,parameter=str(r),partial=str(s),lower=str(lo),upper=str(hi))
    if not verify(c): raise RuntimeError('invalid certificate')
    return c

def search(rule,parameter,tolerance,maximum=100):
    tol=Q(tolerance)
    if tol<=0 or not 1<=maximum<=10000: raise ValueError('invalid search range')
    seen=set(); trace=[]
    def try_n(n):
        if n in seen: return None
        seen.add(n); c=certificate(rule,n,parameter); width=Q(c['upper'])-Q(c['lower']); trace.append({'n':n,'width':str(width)})
        return c if width<=tol else None
    for _,i in tep_core.candidats(maximum,limite=min(maximum,16)):
        c=try_n(i+1)
        if c: return dict(status='CERTIFIED',certificate=c,trace=trace)
    for n in range(1,maximum+1):
        c=try_n(n)
        if c: return dict(status='CERTIFIED',certificate=c,trace=trace)
    return dict(status='BOUND_NOT_FOUND',certificate=None,trace=trace)

def main():
    p=argparse.ArgumentParser(); p.add_argument('--output',required=True); p.add_argument('--maximum',type=int,default=100); p.add_argument('--tolerance',default='1/1000'); a=p.parse_args()
    specs=[('Riemann','p_series','2','zeta(2), not critical-strip zeros'),('P contre NP','geometric','1/2','illustrative convergent series, no complexity bound'),('Navier-Stokes','geometric','1/3','illustrative decay, not a PDE estimate'),('Yang-Mills','geometric','1/4','illustrative decay, not a mass gap'),('BSD','p_series','3','zeta(3), not an elliptic L-function'),('Hodge','alternating_harmonic','0','generic series regression, not Hodge classes'),('Poincare','geometric','-1/2','generic series regression, not topology')]
    out=[dict(problem=name,scope=scope,global_status='NOT_PROVED_BY_TEP',**search(rule,r,a.tolerance,a.maximum)) for name,rule,r,scope in specs]
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(out,f,indent=2,ensure_ascii=False)
if __name__=='__main__': main()
