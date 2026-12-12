"""Independent reconstruction of chain matrices and exact ranks using SymPy."""
import sympy as s
from itertools import combinations
from fractions import Fraction

def verify(c):
    try:
        faces={}
        for simplex in c['facets']:
            if not simplex or any(type(v) is not int for v in simplex) or len(set(simplex))!=len(simplex): return False
            for n in range(1,len(simplex)+1): faces.setdefault(n-1,set()).update(combinations(sorted(simplex),n))
        if not faces:return False
        levels=[sorted(faces[k]) for k in range(max(faces)+1)]
        counts=list(map(len,levels)); mats=[]; ranks=[0]
        for k in range(1,len(levels)):
            m=s.zeros(counts[k-1],counts[k]); idx={f:i for i,f in enumerate(levels[k-1])}
            for j,f in enumerate(levels[k]):
                for i in range(len(f)):m[idx[f[:i]+f[i+1:]],j]=(-1)**i
            if mats and mats[-1]*m!=s.zeros(mats[-1].rows,m.cols):return False
            mats.append(m); ranks.append(m.rank())
        ranks.append(0); b=[n-ranks[k]-ranks[k+1] for k,n in enumerate(counts)]
        e=sum((-1)**k*n for k,n in enumerate(counts))
        if e!=sum((-1)**k*n for k,n in enumerate(b)):return False
        if len(c['pivot_traces'])!=len(mats):return False
        for m,trace,r in zip(mats,c['pivot_traces'],ranks[1:-1]):
            if len(trace)!=r:return False
            a=[[Fraction(int(m[i,j])) for j in range(m.cols)] for i in range(m.rows)]; prev=-1
            for k,(row,p,col,value) in enumerate(trace):
                if row!=k or not k<=p<m.rows or not prev<col<m.cols:return False
                a[k],a[p]=a[p],a[k]; v=Fraction(value)
                if not v or a[k][col]!=v:return False
                a[k]=[x/v for x in a[k]]
                for i in range(k+1,m.rows):
                    t=a[i][col]; a[i]=[x-t*y for x,y in zip(a[i],a[k])]
                prev=col
            if any(any(row) for row in a[r:]):return False
        return c['counts']==counts and c['ranks']==ranks and c['betti']==b and c['cohomology_dimensions']==b and c['euler']==e
    except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError):return False
