"""Independent finite field point-count verification by enumerating y squares."""
from math import isqrt

def verify(c):
    try:
        a,b,p,N,t=(c[k] for k in ('a','b','p','N','trace'))
        if any(type(x) is not int for x in (a,b,p,N,t)) or p<5 or any(p%d==0 for d in range(2,isqrt(p)+1)):return False
        if (4*a**3+27*b*b)%p==0:return False
        counts=[0]*p
        for y in range(p):counts[y*y%p]+=1
        rows=c['counts']
        if len(rows)!=p or sorted(x for x,_ in rows)!=list(range(p)):return False
        if any(type(x) is not int or type(n) is not int or n!=counts[(x**3+a*x+b)%p] for x,n in rows):return False
        return N==1+sum(n for _,n in rows) and t==p+1-N and t*t<=4*p
    except (KeyError,ValueError,TypeError,IndexError,OverflowError):return False
