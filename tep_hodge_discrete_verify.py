"""Reconstruct incidence matrices separately; verify harmonic bases exactly."""
from itertools import combinations
from sympy import Matrix,zeros,Rational

def verify(c):
    try:
        faces=set()
        for f in c['facets']:
            if not f or len(set(f))!=len(f) or any(type(v) is not int for v in f): return False
            for n in range(1,len(f)+1): faces.update(combinations(sorted(f),n))
        levels=[sorted(s for s in faces if len(s)==n) for n in range(1,max(map(len,faces))+1)]
        if len(c['degrees'])!=len(levels): return False
        def incidence(low,high):
            m=zeros(len(low),len(high)); idx={s:i for i,s in enumerate(low)}
            for j,s in enumerate(high):
                for i in range(len(s)): m[idx[s[:i]+s[i+1:]],j]=(-1)**i
            return m
        for k,(faces_k,rec) in enumerate(zip(levels,c['degrees'])):
            n=len(faces_k); d=incidence(levels[k-1] if k else [],faces_k) if k else zeros(0,n)
            e=incidence(faces_k,levels[k+1] if k+1<len(levels) else [])
            if d*e!=zeros(d.rows,e.cols): return False
            b=n-d.rank()-e.rank()
            if rec['degree']!=k or rec['betti']!=b or rec['rank']!=n-b: return False
            rows=rec['basis']
            if len(rows)!=n or any(len(row)!=b for row in rows): return False
            H=Matrix([[Rational(x) for x in row] for row in rows]) if b else zeros(n,0)
            if H.rank()!=b or d*H!=zeros(d.rows,b) or e.T*H!=zeros(e.cols,b): return False
        return True
    except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError): return False
