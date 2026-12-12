"""Exact combinatorial Hodge theory over Q, not the Hodge conjecture."""
import argparse,json
from pathlib import Path
from sympy import Matrix,zeros,eye,Rational
from tep_topology import complex_from_facets,boundary,rank,examples

def operators(levels,k):
    n=len(levels[k]); prev=len(levels[k-1]) if k else 0
    nxt=len(levels[k+1]) if k+1<len(levels) else 0
    d=Matrix(boundary(levels,k)) if prev else zeros(0,n)
    e=Matrix(boundary(levels,k+1)) if nxt else zeros(n,0)
    return d,e

def matrix_data(m): return [[str(x) for x in row] for row in m.tolist()]

def certificate(facets):
    levels=complex_from_facets(facets); records=[]
    for k in range(len(levels)):
        d,e=operators(levels,k); L=d.T*d+e*e.T
        r,trace=rank(L.tolist(),L.cols)
        H=L.nullspace(); B=Matrix.hstack(*H) if H else zeros(L.cols,0)
        records.append(dict(degree=k,rank=r,betti=L.cols-r,basis=matrix_data(B),pivots=trace))
    return dict(facets=facets,degrees=records,scope='finite rational simplicial Hodge decomposition only')

def main():
    from tep_hodge_discrete_verify import verify
    p=argparse.ArgumentParser(); p.add_argument('--output',required=True); p.add_argument('--facets'); a=p.parse_args()
    cases={'custom':json.loads(Path(a.facets).read_text())} if a.facets else examples()
    result={k:certificate(v) for k,v in cases.items()}
    if not all(verify(c) for c in result.values()): raise RuntimeError('invalid certificate')
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(result,f,indent=2)
if __name__=='__main__': main()
