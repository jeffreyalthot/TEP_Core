"""TEP search for exact Fourier energy and Sobolev certificates on a 2π torus."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import tep_core
from tep_functional_verify import verify

def certificate(modes, viscosity='1', order=1, cutoff=0):
    nu=Q(viscosity)
    if nu<=0 or type(order)!=int or not 0<=order<=8 or type(cutoff)!=int or cutoff<0: raise ValueError('parameters')
    rows=[]; e=d=h=tail=Q(0); divfree=True
    for k,a,b in modes:
        if len(k)!=3 or len(a)!=3 or len(b)!=3 or any(type(x)!=int for x in k): raise ValueError('mode')
        a=list(map(Q,a)); b=list(map(Q,b)); r=sum(x*x for x in k); w=sum(x*x for x in a+b)
        divfree &= sum(x*y for x,y in zip(k,a))==0 and sum(x*y for x,y in zip(k,b))==0
        e+=w; d+=r*w; h+=(1+r)**order*w
        if r>cutoff: tail+=w
        rows.append([list(k),list(map(str,a)),list(map(str,b))])
    c=dict(modes=rows,viscosity=str(nu),order=order,cutoff=cutoff,energy=str(e),gradient=str(d),sobolev=str(h),tail=str(tail),tail_bound=str(h/Q((cutoff+2)**order)),energy_derivative=str(-2*nu*d),divergence_free=bool(divfree))
    if not verify(c): raise ValueError('invalid or non-real Fourier data')
    return c

def search(modes,tolerance,maximum=32,order=1):
    tol=Q(tolerance)
    if tol<=0 or not 1<=maximum<=10000: raise ValueError('search range')
    seen=set(); trace=[]
    def attempt(k):
        if k in seen:return None
        seen.add(k); c=certificate(modes,order=order,cutoff=k); trace.append({'cutoff':k,'bound':c['tail_bound']})
        return c if Q(c['tail_bound'])<=tol else None
    for _,i in tep_core.candidats(maximum+1,limite=min(16,maximum+1)):
        c=attempt(i)
        if c:return {'status':'CERTIFIED','certificate':c,'trace':trace}
    for i in range(maximum+1):
        c=attempt(i)
        if c:return {'status':'CERTIFIED','certificate':c,'trace':trace}
    return {'status':'INCONCLUSIVE','certificate':None,'trace':trace}

def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);p.add_argument('--maximum',type=int,default=64);p.add_argument('--tolerance',default='1/10');a=p.parse_args()
    modes=[[(1,0,0),[0,'1/2',0],[0,0,0]],[(-1,0,0),[0,'1/2',0],[0,0,0]]]
    c=certificate(modes); out={'scope':'periodic finite Fourier shear field, not global regularity or quantum Yang-Mills','global_status':'NOT_PROVED_BY_TEP','energy_certificate':c,'tail_search':search(modes,a.tolerance,a.maximum)}
    with Path(a.output).open('x',encoding='utf8') as f:json.dump(out,f,indent=2)
if __name__=='__main__':main()
