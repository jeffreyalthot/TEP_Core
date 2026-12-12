"""Outward-rounded rational interval checker. No floating point in proofs."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial
D=2**64

def box(a,b=None):
    a=Q(a); b=a if b is None else Q(b)
    if a>b: raise ValueError('reversed interval')
    return (a.numerator*D//a.denominator,-((-b.numerator*D)//b.denominator))
def add(a,b): return a[0]+b[0],a[1]+b[1]
def neg(a): return -a[1],-a[0]
def mul(a,b):
    p=[x*y for x in a for y in b]; return min(p)//D,-(-max(p)//D)
def div(a,n):
    if n<=0: raise ValueError('positive divisor required')
    return a[0]//n,-(-a[1]//n)
def cmul(a,b):
    return add(mul(a[0],b[0]),neg(mul(a[1],b[1]))),add(mul(a[0],b[1]),mul(a[1],b[0]))
def cadd(a,b): return add(a[0],b[0]),add(a[1],b[1])
@lru_cache(maxsize=4096)
def log_int(n):
    if type(n) is not int or n<1: raise ValueError('n')
    def log_ratio(m):
        z=(m-1)/(m+1); s=sum((2*z**(2*j+1)/(2*j+1) for j in range(24)),Q(0)); e=2*z**49/(49*(1-z*z)); return box(s,s+e)
    k=n.bit_length()-1; a=log_ratio(Q(n,2**k)); b=log_ratio(Q(2)); return add(a,(k*b[0],k*b[1]))
def cexp(z):
    m=0
    while sum(max(abs(v) for v in a) for a in z)>D//2:
        z=tuple(div(a,2) for a in z); m+=1
        if m>20: raise ValueError('argument too large')
    term=(box(1),box(0)); total=term
    for k in range(1,21):
        term=tuple(div(a,k) for a in cmul(term,z)); total=cadd(total,term)
    e=box(Q(2,2**21*factorial(21)))[1]; total=tuple((a-e,b+e) for a,b in total)
    for _ in range(m): total=cmul(total,total)
    return total

def enclose(region,n):
    if type(n) is not int or not 1<=n<=2048: raise ValueError('pairs 1..2048')
    if len(region)!=4 or any(type(x) is not str for x in region): raise ValueError('rational strings required')
    a,b,c,d=map(Q,region)
    if not 0<a<=b<1 or not -50<=c<=d<=50 or a<Q(1,1000): raise ValueError('outside supported strip')
    re,im=box(a,b),box(c,d)
    def power(k):
        l=log_int(k); return cexp((neg(mul(re,l)),neg(mul(im,l))))
    total=(box(0),box(0))
    for k in range(1,2*n+1):
        v=power(k); total=cadd(total,v if k%2 else tuple(neg(x) for x in v))
    # Integral tail <= (b+max(|c|,|d|))/a * (2n)^(-a).
    p=cexp((neg(mul(box(a),log_int(2*n))),box(0)))[0][1]
    e=mul(box((b+max(abs(c),abs(d)))/a),(0,max(0,p)))[1]
    return tuple((lo-e,hi+e) for lo,hi in total)

def verify(cert):
    try:
        if cert['rule']!='eta_paired_v1': return False
        r=enclose(cert['region'],cert['pairs']); encoded=[[str(Q(x,D)) for x in v] for v in r]
        return cert['eta_box']==encoded and cert['zero_free']==any(lo>0 or hi<0 for lo,hi in r)
    except (KeyError,ValueError,TypeError,OverflowError,ZeroDivisionError): return False
