"""Independent arithmetic/combinatorial checks; analytic/imported theorems not formalized."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd,isqrt

def verify(r):
    try:
        if r['integral_proofs']!=0 or r['objective']!='7/7': return False
        t=r['results']; a=t['Riemann']; d=a['d']; h=a['h']
        if not (1<=d<=100000 and h==isqrt((37*d*d-1)//288) and a['candidates']==d+1):return False
        a=t['P_NP']; expected=[list(b) for b in product((0,1),repeat=3) if all(any(b[abs(l)-1]==(l>0) for l in c) for c in a['clauses'])]
        if a['clauses']!=[[1,2],[-1,3],[-2,-3]] or a['models']!=expected or a['candidates']!=8:return False
        a=t['Navier_Stokes']; nu=Q(a['nu'])
        if nu<=0 or [x['N'] for x in a['rows']]!=[1,2,4,8,16]:return False
        for x in a['rows']:
            n=x['N']
            if (Q(x['energy']),Q(x['H2']),Q(x['integrated_gradient']))!=(Q(1,2),Q((1+n*n)**2,2),Q(1,4)/nu):return False
        if [x['m'] for x in t['Yang_Mills']['rows']]!=[2,4,8,16]:return False
        for x in t['Yang_Mills']['rows']:
            m=x['m']
            if Q(x['rayleigh'])!=Q(6,2*m*m+1):return False
        a=t['BSD']; primes=[7,11,13]; counts=[1+sum((y*y-x**3+25*x)%p==0 for x in range(p) for y in range(p)) for p in primes]
        if a['primes']!=primes or a['counts']!=counts or a['gcd']!=gcd(*counts) or a['P']!=[-4,6]:return False
        def add(P,R):
            if P is None:return R
            if R is None:return P
            x,y=P;u,v=R
            if x==u and y==-v:return None
            m=(3*x*x-25)/(2*y) if P==R else (v-y)/(u-x)
            X=m*m-x-u;return X,m*(x-X)-y
        P=(Q(-4),Q(6)); R=None
        for _ in range(a['gcd']):R=add(R,P)
        if R is None or a['multiple']!=list(map(str,R)):return False
        if t['Hodge']['rows']!=[{'n':n,'degrees':list(range(0,2*n+1,2)),'cycle_codimensions':list(range(n+1))} for n in range(1,6)]:return False
        a=t['Poincare']; f=tuple(a['subdivided']); base=set(combinations(range(5),4))
        if f not in base:return False
        base.remove(f);base.update(tuple(sorted(c+(5,))) for c in combinations(f,3))
        return sorted(map(list,base))==a['facets']
    except (KeyError,TypeError,ValueError,ZeroDivisionError,IndexError):return False
