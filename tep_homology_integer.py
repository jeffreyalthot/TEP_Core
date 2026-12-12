"""TEP 2.11: integer homology and elementary fundamental group certificates."""
import argparse, json
from pathlib import Path
from sympy import Matrix, ZZ, eye, zeros
from sympy.matrices.normalforms import smith_normal_decomp
from tep_topology import complex_from_facets, boundary, examples
import tep_core


def reduce_word(word):
    result=[]
    for x in word:
        if result and result[-1]==-x: result.pop()
        else: result.append(x)
    return result


def presentation(levels):
    vertices=[v[0] for v in levels[0]]
    edges=levels[1] if len(levels)>1 else []
    parent={v:v for v in vertices}
    def root(v):
        while parent[v]!=v: v=parent[v]
        return v
    tree=[]; other=[]
    for a,b in edges:
        if root(a)!=root(b): parent[root(a)]=root(b); tree.append([a,b])
        else: other.append([a,b])
    ids={tuple(e):i+1 for i,e in enumerate(other)}
    rels=[]
    for a,b,c in levels[2] if len(levels)>2 else []:
        rels.append(reduce_word([v for v in (ids.get((a,b),0),ids.get((b,c),0),-ids.get((a,c),0)) if v]))
    return dict(tree=tree,generators=other,relators=rels,connected=len(tree)==len(vertices)-1)


def simplify(p):
    remaining=set(range(1,len(p['generators'])+1)); words=p['relators'][:]; trace=[]
    while remaining:
        candidates=sorted({abs(w[0]) for w in words if len(w)==1})
        if not candidates: break
        i=tep_core.resoudre(lambda i:True,len(candidates),limite=16)
        g=candidates[i]; trace.append(g); remaining.remove(g)
        words=[reduce_word([x for x in w if abs(x)!=g]) for w in words]
    return dict(eliminated=trace,remaining=sorted(remaining),status='TRIVIAL_CERTIFIED' if p['connected'] and not remaining else 'UNKNOWN')


def certificate(facets):
    facets=[list(f) for f in facets]; levels=complex_from_facets(facets)
    counts=list(map(len,levels)); smith=[]; ranks=[0]
    for k in range(1,len(levels)):
        m=Matrix(boundary(levels,k)); d,u,v=smith_normal_decomp(m,domain=ZZ)
        # Normalize signs while preserving decomposition.
        for i in range(min(d.shape)):
            if d[i,i]<0: d.row_op(i,lambda x,j:-x); u.row_op(i,lambda x,j:-x)
        diag=[int(d[i,i]) for i in range(min(d.shape))]; ranks.append(sum(x!=0 for x in diag))
        smith.append(dict(diagonal=diag,left=[[int(x) for x in row] for row in u.tolist()],right=[[int(x) for x in row] for row in v.tolist()]))
    ranks.append(0)
    homology=[dict(free=n-ranks[k]-ranks[k+1],torsion=[x for x in smith[k]['diagonal'] if x>1] if k<len(smith) else []) for k,n in enumerate(counts)]
    p=presentation(levels)
    return dict(facets=facets,smith=smith,homology=homology,presentation=p,group=simplify(p))


def cases():
    return dict(examples(),projective_plane=[[0,1,2],[0,1,3],[0,2,4],[0,3,5],[0,4,5],[1,2,5],[1,3,4],[1,4,5],[2,3,4],[2,3,5]])


def main():
    from tep_homology_integer_verify import verify
    p=argparse.ArgumentParser(); p.add_argument('--output',required=True); p.add_argument('--facets'); a=p.parse_args()
    data={'custom':json.loads(Path(a.facets).read_text())} if a.facets else cases()
    results={k:certificate(v) for k,v in data.items()}
    if not all(verify(c) for c in results.values()): raise RuntimeError('invalid certificate')
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(results,f,indent=2)
if __name__=='__main__': main()
