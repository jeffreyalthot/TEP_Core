"""Exact short Weierstrass arithmetic over Q and prime fields (p > 3)."""
from fractions import Fraction as Q
from math import isqrt
import tep_core

class Curve:
    def __init__(self,a,b,p=None):
        if p is not None and (type(p) is not int or p<5 or any(p%d==0 for d in range(2,isqrt(p)+1))):
            raise ValueError('prime p > 3 required')
        self.p=p; self.a=self.f(a); self.b=self.f(b)
        if self.f(4*self.a**3+27*self.b**2)==0: raise ValueError('singular curve')
    def f(self,x):
        x=Q(x)
        return x if self.p is None else x.numerator*pow(x.denominator,-1,self.p)%self.p
    def div(self,x,y):
        return self.f(Q(x,y)) if self.p is None else self.f(x*pow(int(y),-1,self.p))
    def point(self,P):
        if P is None:return None
        x,y=map(self.f,P)
        if self.f(y*y-x**3-self.a*x-self.b)!=0:raise ValueError('point off curve')
        return x,y
    def add(self,P,R):
        P,R=self.point(P),self.point(R)
        if P is None:return R
        if R is None:return P
        x,y=P; u,v=R
        if x==u and self.f(y+v)==0:return None
        m=self.div(self.f(3*x*x+self.a),self.f(2*y)) if P==R else self.div(self.f(v-y),self.f(u-x))
        X=self.f(m*m-x-u); Y=self.f(m*(x-X)-y)
        return self.point((X,Y))
    def mul(self,n,P):
        if type(n) is not int:raise ValueError('integer scalar required')
        P=self.point(P)
        if n<0:return self.mul(-n,None if P is None else (P[0],self.f(-P[1])))
        R=None
        while n:
            if n&1:R=self.add(R,P)
            P=self.add(P,P); n//=2
        return R
    def count(self):
        if self.p is None:raise ValueError('finite field required')
        p=self.p; seen=set(); order=[]
        for _,i in tep_core.candidats(p,limite=p):
            if i not in seen:seen.add(i);order.append(i)
        order.extend(i for i in range(p) if i not in seen)
        counts=[]
        for x in order:
            r=(x**3+self.a*x+self.b)%p
            counts.append([x,1 if r==0 else 2 if pow(r,(p-1)//2,p)==1 else 0])
        N=1+sum(c for _,c in counts)
        return {'a':self.a,'b':self.b,'p':p,'counts':counts,'N':N,'trace':p+1-N}
