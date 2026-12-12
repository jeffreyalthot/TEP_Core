"""Finite abstract simplicial complexes, exact rational homology and cohomology."""
import argparse, json
from itertools import combinations
from fractions import Fraction as Q
from pathlib import Path
import tep_core


def complex_from_facets(facets):
    faces=set()
    for f in facets:
        if not f or any(type(v) is not int for v in f) or len(set(f))!=len(f):
            raise ValueError('nonempty simplex with distinct integer vertices required')
        f=sorted(f)
        for k in range(1,len(f)+1): faces.update(combinations(f,k))
    if not faces: raise ValueError('empty complex')
    return [sorted(f for f in faces if len(f)==k+1) for k in range(max(map(len,faces)))]


def boundary(levels,k):
    if k==0: return []
    low={f:i for i,f in enumerate(levels[k-1])}
    high=levels[k] if k<len(levels) else []
    a=[[0]*len(high) for _ in low]
    for j,f in enumerate(high):
        for i in range(len(f)): a[low[f[:i]+f[i+1:]]][j]=(-1)**i
    return a


def rank(a,ncols):
    a=[list(map(Q,row)) for row in a]; r=0; trace=[]
    for j in range(ncols):
        if r==len(a): break
        # TEP selects a valid pivot; deterministic scan guarantees coverage.
        p=tep_core.resoudre(lambda i:a[r+i][j]!=0,len(a)-r,limite=min(16,len(a)-r))
        if p is None: p=next((i-r for i in range(r,len(a)) if a[i][j]),None)
        if p is None: continue
        p+=r; a[r],a[p]=a[p],a[r]; pivot=a[r][j]
        trace.append([r,p,j,str(pivot)])
        a[r]=[x/pivot for x in a[r]]
        for i in range(r+1,len(a)):
            c=a[i][j]
            if c: a[i]=[x-c*y for x,y in zip(a[i],a[r])]
        r+=1
    return r,trace


def certificate(facets):
    facets=[list(f) for f in facets]; levels=complex_from_facets(facets)
    counts=list(map(len,levels)); ranks=[0]; traces=[]
    for k in range(1,len(levels)):
        r,t=rank(boundary(levels,k),counts[k]); ranks.append(r); traces.append(t)
    ranks.append(0)
    b=[n-ranks[k]-ranks[k+1] for k,n in enumerate(counts)]
    return dict(facets=facets,counts=counts,ranks=ranks,betti=b,cohomology_dimensions=b,euler=sum((-1)**k*n for k,n in enumerate(counts)),pivot_traces=traces,scope='finite simplicial complex over Q; not a Millennium proof')


def examples():
    return {'circle':[[0,1],[1,2],[0,2]],'disk':[[0,1,2]],'sphere_S2':[list(f) for f in combinations(range(4),3)],'sphere_S3':[list(f) for f in combinations(range(5),4)],'two_components':[[0,1],[2,3]],'torus_7_vertices':[[i,(i+1)%7,(i+3)%7] for i in range(7)]+[[i,(i+2)%7,(i+3)%7] for i in range(7)]}


def main():
    from tep_topology_verify import verify
    p=argparse.ArgumentParser(); p.add_argument('--output',required=True); p.add_argument('--facets',help='JSON file containing facets'); a=p.parse_args()
    cases={'custom':json.loads(Path(a.facets).read_text())} if a.facets else examples()
    results={name:certificate(f) for name,f in cases.items()}
    for c in results.values():
        if not verify(c): raise RuntimeError('certificate rejected')
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(results,f,indent=2)
if __name__=='__main__': main()
