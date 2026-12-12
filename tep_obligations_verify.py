"""Recalcul distinct des témoins. Théorèmes analytiques documentés, non formalisés."""
from fractions import Fraction as Q
from math import gcd
import sympy as s


def verify(report):
    r=report['results']; out={}
    def w(key):return r[key]['witness']
    z=w('Riemann'); a=Q(z['a']); t=Q(z['t']); X=s.Symbol('X'); A=s.Rational(a.numerator,a.denominator); T=s.Rational(t.numerator,t.denominator)
    f=((X-A)**2+T*T)*((X-1+A)**2+T*T)
    out['Riemann']=bool(0<a<1 and a!=Q(1,2) and t>0 and s.expand(f-f.subs(X,1-X))==0 and s.simplify(f.subs(X,A+s.I*T))==0)
    z=w('P_NP'); M,k,n,c=(z[i] for i in ('M','k','n','cost')); out['P_NP']=M>=1 and k>=1 and n==M+1 and c==2**n and z['extension']=='2^n for n>M'
    z=w('Navier_Stokes'); N=z['N']; out['Navier_Stokes']=type(N)is int and N>0 and Q(z['L2_squared'])==Q(1,2) and Q(z['H2_squared'])==Q((1+N*N)**2,2)>z['threshold']
    z=w('Yang_Mills'); out['Yang_Mills']=z['N']>0 and Q(z['gap'])==Q(1,z['N'])
    z=w('BSD'); a,b=z['a'],z['b']; P=tuple(map(Q,z['P'])); good=[]; valid=(a,b)==(-2,0) and P[1]**2==P[0]**3+a*P[0]+b
    for c in z['counts']:
        p=c['p']; valid &= p in (5,7) and (4*a**3+27*b*b)%p!=0
        if not valid:break
        count=1+sum((y*y-x**3-a*x-b)%p==0 for x in range(p) for y in range(p)); valid &= count==c['N']; good.append(count)
    valid &= sorted(c['p'] for c in z['counts'])==[5,7]
    def add(P,R):
        if P is None:return R
        if R is None:return P
        x,y=P; u,v=R
        if x==u and y==-v:return None
        m=(3*x*x+a)/(2*y) if P==R else (v-y)/(u-x)
        X=m*m-x-u;return X,m*(x-X)-y
    if valid:
        d=gcd(*good); R=None
        for _ in range(d):R=add(R,P)
        valid &= d==z['gcd'] and R is not None and R==tuple(map(Q,z['multiple']))
    out['BSD']=bool(valid)
    z=w('Hodge'); out['Hodge']=z=={'dimension_complex':2,'type':[2,0],'target_type':[1,1],'coefficients':{'dx1_dx2':'1','dx1_dy2':'I','dy1_dx2':'I','dy1_dy2':'-1'}}
    z=w('Poincare'); x,y=tuple(z['x']),tuple(z['y']); I=tuple(range(5))
    def comp(a,b):return tuple(a[b[i]] for i in range(5))
    def powp(a,n):
        r=I
        for _ in range(n):r=comp(r,a)
        return r
    # gcd of 2x2 minors of abelianized relation matrix [[2,0],[0,3],[5,5]] = 1.
    out['Poincare']=sorted(x)==list(I) and sorted(y)==list(I) and x!=I and powp(x,2)==I and powp(y,3)==I and powp(comp(x,y),5)==I and z['relators']==[2,3,5] and gcd(6,10,15)==1
    out['scope']=report['integral_proofs']==0 and all(v['integral_proof'] is False for v in r.values())
    return out
