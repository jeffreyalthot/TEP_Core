"""Exact finite Fourier convolution, Leray projection and TEP candidate ordering."""
from fractions import Fraction as Q
import argparse, json
from pathlib import Path
import tep_core

Z=(Q(0),Q(0))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,s): return (a[0]*s,a[1]*s)
def dot(k,v): return (sum(k[j]*v[j][0] for j in range(3)),sum(k[j]*v[j][1] for j in range(3)))
def read(rows):
    d={}
    for k,a,b in rows:
        k=tuple(k)
        if len(k)!=3 or any(type(i)!=int for i in k) or k in d or len(a)!=3 or len(b)!=3: raise ValueError('mode invalide')
        d[k]=tuple((Q(x),Q(y)) for x,y in zip(a,b))
    for k,v in d.items():
        if d.get(tuple(-x for x in k),(Z,)*3)!=tuple((x,-y) for x,y in v): raise ValueError('champ non reel')
        if dot(k,v)!=Z: raise ValueError('divergence non nulle')
    return {k:v for k,v in d.items() if any(x!=Z for x in v)}
def encode(d):
    return [[list(k),[str(x[0]) for x in v],[str(x[1]) for x in v]] for k,v in sorted(d.items()) if any(x!=Z for x in v)]
def compute(rows,nu='1',order=1):
    nu=Q(nu)
    if nu<=0 or type(order)!=int or not 0<=order<=8: raise ValueError('parametres')
    u=read(rows); keys=sorted(u); pairs=[(p,q) for p in keys for q in keys]; seen=set(); trace=[]; c={}
    def visit(i):
        if i in seen:return
        seen.add(i); trace.append(i); p,q=pairs[i]; k=tuple(a+b for a,b in zip(p,q)); z=mul((Q(0),Q(1)),dot(q,u[p])); old=c.get(k,(Z,)*3)
        c[k]=tuple(add(old[j],mul(z,u[q][j])) for j in range(3))
    if pairs:
        for _,i in tep_core.candidats(len(pairs),limite=min(32,len(pairs))):visit(i)
    for i in range(len(pairs)):visit(i)
    projected={}; rhs={}
    for k in set(c)|set(u):
        v=c.get(k,(Z,)*3); r=sum(x*x for x in k); a=dot(k,v)
        projected[k]=tuple(add(v[j],scale(a,-Q(k[j],r))) if r else v[j] for j in range(3))
        rhs[k]=tuple(add(scale(projected[k][j],-1),scale(u.get(k,(Z,)*3)[j],-nu*r)) for j in range(3))
    energy=gradient=transfer=weighted_transfer=Q(0)
    for k,v in u.items():
        r=sum(x*x for x in k); e=sum(x*x+y*y for x,y in v); energy+=e;gradient+=r*e
        t=sum(x*a+y*b for (x,y),(a,b) in zip(v,c.get(k,(Z,)*3)))
        transfer+=t;weighted_transfer+=(1+r)**order*t
    return dict(modes=encode(u),viscosity=str(nu),order=order,convection=encode(c),projected=encode(projected),rhs=encode(rhs),energy=str(energy),gradient=str(gradient),transfer=str(transfer),weighted_transfer=str(weighted_transfer),energy_derivative=str(-2*nu*gradient-2*transfer),pair_order=trace,global_status='NOT_PROVED_BY_TEP')

def examples():
    return {'shear': [[(1,0,0),[0,'1/2',0],[0,0,0]],[(-1,0,0),[0,'1/2',0],[0,0,0]]], 'interaction': [[(1,0,0),[0,'1/2',0],[0,0,0]],[(-1,0,0),[0,'1/2',0],[0,0,0]],[(0,2,0),['1/2',0,0],[0,0,0]],[(0,-2,0),['1/2',0,0],[0,0,0]],[(1,2,0),[0,0,0],['1/2','-1/4',0]],[(-1,-2,0),[0,0,0],['-1/2','1/4',0]]]}
def main():
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);p.add_argument('--input');p.add_argument('--viscosity',default='1');p.add_argument('--order',type=int,default=1);a=p.parse_args()
    data={'custom':json.loads(Path(a.input).read_text())} if a.input else examples()
    from tep_nonlinear_verify import verify
    out={k:compute(v,a.viscosity,a.order) for k,v in data.items()}
    if not all(verify(c) for c in out.values()):raise RuntimeError('certificat invalide')
    from tep_gauge import demo
    with Path(a.output).open('x',encoding='utf8') as f:json.dump({'navier_stokes':out,'yang_mills':demo()},f,indent=2)
if __name__=='__main__':main()
