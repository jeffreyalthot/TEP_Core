"""Independent rational recomputation of finite Fourier identities."""
from fractions import Fraction as F

def verify(c):
    try:
        m={}; s=c['order']; R=c['cutoff']; nu=F(c['viscosity'])
        if type(s)!=int or not 0<=s<=8 or type(R)!=int or R<0 or nu<=0:return False
        for k,a,b in c['modes']:
            k=tuple(k)
            if len(k)!=3 or any(type(x)!=int for x in k) or k in m or len(a)!=3 or len(b)!=3:return False
            m[k]=(tuple(map(F,a)),tuple(map(F,b)))
        for k,(a,b) in m.items():
            if m.get(tuple(-x for x in k))!=(a,tuple(-x for x in b)):return False
        energy=grad=norm=tail=F(0); free=True
        for k,(a,b) in m.items():
            q=sum(x*x for x in k)
            for vec in (a,b):
                if sum(k[i]*vec[i] for i in range(3)):free=False
                for x in vec:
                    energy+=x*x;grad+=q*x*x;norm+=(1+q)**s*x*x
                    if q>R:tail+=x*x
        bound=norm/F((R+2)**s)
        return all(F(c[key])==value for key,value in [('energy',energy),('gradient',grad),('sobolev',norm),('tail',tail),('tail_bound',bound),('energy_derivative',-2*nu*grad)]) and tail<=bound and c['divergence_free'] is free
    except (KeyError,ValueError,TypeError,ZeroDivisionError,OverflowError):return False
