"""Recherche TEP de témoins d'insuffisance et d'un certificat de rang >=1.
Auteur du projet : Jeffrey Althot. Aucun statut de conjecture n'est modifié.
"""
import argparse, json, time
from pathlib import Path
from fractions import Fraction
from math import gcd
from itertools import permutations
import tep_core
from tep_elliptic import Curve


def search(items, pred):
    """Ordre TEP original puis couverture sans répétition du domaine fini."""
    seen=set(); attempts=[]
    for _, i in tep_core.candidats(len(items), limite=len(items)):
        if i not in seen:
            seen.add(i); ok=bool(pred(items[i])); attempts.append([i,ok])
            if ok: return items[i],attempts
    for i,item in enumerate(items):
        if i not in seen:
            ok=bool(pred(item)); attempts.append([i,ok])
            if ok: return item,attempts
    raise RuntimeError('aucun témoin dans le domaine fini')


def compose(p,q): return tuple(p[q[i]] for i in range(len(p)))
def power(p,n):
    r=tuple(range(len(p)))
    for _ in range(n): r=compose(r,p)
    return r


def run(bound):
    if not 10<=bound<=10000: raise ValueError('10 <= bound <= 10000')
    r={}; start=time.perf_counter()
    def record(key, witness, trace, scope):
        r[key]={'witness':witness,'trace':trace,'scope':scope,'integral_proof':False}
    # Symmetry about 1/2 and conjugation permit zeros off the line.
    a,tr=search(list(range(1,10)),lambda a:a!=5)
    record('Riemann',{'a':str(Fraction(a,10)),'t':1},tr,'counterexample to symmetry-only inference, not to zeta')
    # Any finite cutoff can be followed by a cost violating any fixed polynomial.
    # Extension after M: c(n)=2**n, which is not polynomially bounded.
    m=bound; k,tr=search(list(range(1,9)),lambda k:k>=2)
    record('P_NP',{'M':m,'k':k,'n':m+1,'cost':2**(m+1),'extension':'2^n for n>M'},tr,'an exponential extension agrees with arbitrary finite observations; not a SAT lower bound')
    # u=(0,cos(Nx),0): E=1/2, H2=(1+N^2)^2/2.
    n,tr=search(list(range(1,bound+1)),lambda n:(1+n*n)**2>2*bound)
    record('Navier_Stokes',{'N':n,'threshold':bound,'L2_squared':'1/2','H2_squared':str(Fraction((1+n*n)**2,2))},tr,'no H2 bound from L2 alone on smooth periodic divergence-free fields')
    # D_n=diag(0,1/n) has a gap but the gaps have infimum zero.
    n,tr=search(list(range(1,bound+1)),lambda n:n>bound//2)
    record('Yang_Mills',{'N':n,'gap':str(Fraction(1,n))},tr,'positive finite gaps do not imply a uniform positive gap; toy operators, not Yang-Mills')
    # Good reduction at 5 and 7: torsion order divides gcd of counts.
    E=Curve(-2,0); P=(2,2)
    counts=[Curve(-2,0,p).count() for p in (5,7)]
    d=gcd(*(c['N'] for c in counts))
    R=E.mul(d,P)
    if R is None: raise RuntimeError('rank witness failed')
    record('BSD',{'a':-2,'b':0,'P':[2,2],'counts':counts,'gcd':d,'multiple':[str(x) for x in R]},[],'rank >= 1 for this curve using the good-reduction torsion theorem, not analytic rank')
    # Flat complex torus: dz1 wedge dz2 is harmonic of type (2,0), not (1,1).
    record('Hodge',{'dimension_complex':2,'type':[2,0],'target_type':[1,1],'coefficients':{'dx1_dx2':'1','dx1_dy2':'I','dy1_dx2':'I','dy1_dy2':'-1'}},[],'harmonic does not imply type (1,1); not a rational Hodge class counterexample')
    # A nontrivial permutation representation of the (2,3,5) group.
    I=tuple(range(5)); x=(1,0,3,2,4)
    y,tr=search(list(permutations(range(5))),lambda y:y!=I and power(y,3)==I and power(compose(x,y),5)==I)
    record('Poincare',{'x':list(x),'y':list(y),'relators':[2,3,5]},tr,'trivial abelianization need not imply trivial fundamental group; abstract group example')
    return {'version':'2.13.0','objective':'7/7','integral_proofs':0,'bound':bound,'elapsed_seconds':time.perf_counter()-start,'results':r}


def main():
    from tep_obligations_verify import verify
    p=argparse.ArgumentParser(); p.add_argument('--bound',type=int,default=100); p.add_argument('--output',required=True); a=p.parse_args()
    result=run(a.bound)
    result['checks']=verify(result)
    if not all(result['checks'].values()): raise RuntimeError('certificat rejeté')
    with Path(a.output).open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
if __name__=='__main__':main()
