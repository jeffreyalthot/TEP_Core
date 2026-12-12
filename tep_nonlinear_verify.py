"""Independent SymPy oracle: Laurent polynomial differentiation and coefficient extraction."""
import sympy as s
from fractions import Fraction

def verify(c):
    try:
        z=s.symbols('z0:3',nonzero=True); I=s.I
        def decode(rows):
            d={}
            for k,a,b in rows:
                k=tuple(k)
                if len(k)!=3 or any(type(x)!=int for x in k) or k in d or len(a)!=3 or len(b)!=3:raise ValueError()
                d[k]=s.Matrix([s.Rational(str(Fraction(x)))+I*s.Rational(str(Fraction(y))) for x,y in zip(a,b)])
                if d[k]==s.zeros(3,1):raise ValueError()
            return d
        def mon(k):return s.prod(x**n for x,n in zip(z,k))
        u=decode(c['modes']); zero=s.zeros(3,1); nu=s.Rational(str(Fraction(c['viscosity']))); order=c['order']
        if nu<=0 or type(order)!=int or not 0<=order<=8:return False
        if any(u.get(tuple(-x for x in k),zero)!=v.conjugate() or s.Matrix(k).dot(v)!=0 for k,v in u.items()):return False
        f=sum((v*mon(k) for k,v in u.items()),zero)
        g=sum((f[j]*I*z[j]*f.diff(z[j]) for j in range(3)),zero).applyfunc(s.expand)
        modes={}
        for j,e in enumerate(g):
            for term in s.Add.make_args(e):
                if term==0:continue
                powers=term.as_powers_dict(); k=tuple(int(powers.get(x,0)) for x in z); v=modes.setdefault(k,s.zeros(3,1));v[j]+=s.simplify(term/mon(k))
        modes={k:v for k,v in modes.items() if v!=zero}
        proj={};rhs={}
        for k in set(u)|set(modes):
            K=s.Matrix(k);r=K.dot(K);v=modes.get(k,zero);p=v-K*K.dot(v)/r if r else v
            if p!=zero:proj[k]=p
            w=-p-nu*r*u.get(k,zero)
            if w!=zero:rhs[k]=w
        if modes!=decode(c['convection']) or proj!=decode(c['projected']) or rhs!=decode(c['rhs']):return False
        energy=sum(v.dot(v.conjugate()) for v in u.values());grad=sum(sum(x*x for x in k)*v.dot(v.conjugate()) for k,v in u.items())
        t=lambda k,v:s.re(v.conjugate().dot(modes.get(k,zero)))
        transfer=sum(t(k,v) for k,v in u.items());weighted=sum((1+sum(x*x for x in k))**order*t(k,v) for k,v in u.items())
        vals={'energy':energy,'gradient':grad,'transfer':transfer,'weighted_transfer':weighted,'energy_derivative':-2*nu*grad-2*transfer}
        trace=c['pair_order'];n=len(u)**2
        return transfer==0 and len(trace)==n and all(type(i)==int for i in trace) and set(trace)==set(range(n)) and all(s.Rational(str(Fraction(c[k])))==v for k,v in vals.items()) and c['global_status']=='NOT_PROVED_BY_TEP'
    except (ValueError,TypeError,KeyError,ZeroDivisionError,AttributeError):return False
