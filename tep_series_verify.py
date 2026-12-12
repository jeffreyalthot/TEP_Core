"""Exact checker for three explicitly documented analytic bound rules."""
from fractions import Fraction as Q

def verify(c):
    try:
        n=c['n']; rule=c['rule']; p=c['parameter']
        if type(n) is not int or not 1<=n<=10000 or type(p) is not str: return False
        r=Q(p)
        if rule=='p_series' and r.denominator==1 and 2<=r<=10:
            k=int(r); s=sum((Q(1,i**k) for i in range(1,n+1)),Q(0))
            lo=s+Q(1,(k-1)*(n+1)**(k-1)); hi=s+Q(1,(k-1)*n**(k-1))
        elif rule=='geometric' and abs(r)<1:
            s=(1-r**n)/(1-r); e=abs(r)**n/(1-abs(r)); lo=s-e; hi=s+e
        elif rule=='alternating_harmonic' and r==0:
            s=sum((Q((-1)**(i-1),i) for i in range(1,n+1)),Q(0)); t=s+Q((-1)**n,n+1); lo=min(s,t); hi=max(s,t)
        else: return False
        return Q(c['partial'])==s and Q(c['lower'])==lo and Q(c['upper'])==hi and lo<=hi
    except (KeyError,ValueError,TypeError,ZeroDivisionError,OverflowError): return False
