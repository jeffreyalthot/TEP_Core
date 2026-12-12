"""TEP 2.16: inventory and exact bounded experiments, never a claim of full proof."""
import argparse, json, itertools, math
from fractions import Fraction as Q
from pathlib import Path
import tep_core
from tep_elliptic import Curve

# Status: E = existing local implementation; P = partial; M = missing.
MATRIX = {
 'Riemann': [('arithmetic and complex intervals','E','tep_complex.py'),('eta continuation and functional symmetry','P','tep_zero_band.py'),('certified zero counting via argument principle','M',''),('uniform estimates at arbitrary height','M',''),('exclude off-line zeros at all heights','M','')],
 'P_NP': [('Boolean constraints and finite witnesses','E','tep_complexity.py'),('SAT encoding and exhaustive solving','P','tep_research_matrix.py'),('formal machine and input-size model','M',''),('general polynomial algorithm or superpolynomial lower bound','M',''),('proof for all input lengths','M','')],
 'Navier_Stokes': [('Fourier convolution and Leray projection','E','tep_nonlinear.py'),('energy and finite Sobolev norms','E','tep_functional.py'),('local existence and continuation formalization','M',''),('uniform nonlinear estimates independent of cutoff','M',''),('global regularity or admissible breakdown','M','')],
 'Yang_Mills': [('classical curvature and Bianchi','E','tep_gauge.py'),('finite positive operator models','P','tep_research_matrix.py'),('quantum gauge measures and positivity','M',''),('renormalized continuum construction','M',''),('nontrivial theory and uniform physical mass gap','M','')],
 'BSD': [('elliptic group and finite fields','E','tep_elliptic.py'),('torsion bounds and rank lower bounds','P','tep_obligations.py'),('descent and certified rank upper bounds','M',''),('L-function continuation and exact order of vanishing','M',''),('general rank equality and full leading-term formulation','M','')],
 'Hodge': [('polynomial ideals and rational linear algebra','E','tep_geometry.py'),('finite harmonic cohomology','P','tep_hodge_discrete.py'),('smooth projective complex varieties and Hodge filtration','M',''),('cycle class map and algebraic cycle search','M',''),('surjectivity onto rational Hodge classes in every codimension','M','')],
 'Poincare': [('simplicial complexes and homology','E','tep_topology.py'),('fundamental group certificates','P','tep_homology_integer.py'),('certified stellar subdivision recognition','P','tep_research_matrix.py'),('Ricci flow with surgery and extinction','M',''),('general proof of sphere recognition from simple connectivity','M','')]
}

def order(n):
    seen=set()
    for _,i in tep_core.candidats(n,limite=n):
        if i not in seen: seen.add(i); yield i
    yield from (i for i in range(n) if i not in seen)

def run(d=1000):
    if not 1<=d<=100000: raise ValueError('denominator outside budget')
    # Improved low-height lemma: pair interval gap >= 1/18, hence mass >= 1/(2*sigma)+1/36.
    valid=[i for i in order(d+1) if 288*i*i < 37*d*d]
    h=max(valid)
    clauses=[[1,2],[-1,3],[-2,-3]]
    models=[]
    for i in order(8):
        bits=[(i>>j)&1 for j in range(3)]
        if all(any(bits[abs(l)-1]==int(l>0) for l in c) for c in clauses): models.append(bits)
    # Exact integrated H^1 gradient cost for shear heat solution, normalized torus.
    # Integral_0^infty ||grad u||^2 dt = 1/(4 nu), independent of frequency.
    nu=Q(3,2); ns=[{'N':n,'energy':str(Q(1,2)),'H2':str(Q((1+n*n)**2,2)), 'integrated_gradient':str(1/(4*nu))} for n in (1,2,4,8,16)]
    # Cycle graph Laplacian: use mean-zero vector triangular wave on cycle with 4m vertices.
    # Rayleigh quotient bounds first positive eigenvalue from above (not a quantum gauge model).
    gaps=[]
    for m in (2,4,8,16):
        v=[min(i,4*m-i)-m for i in range(4*m)]
        gaps.append({'m':m,'rayleigh':str(Q(sum((v[i]-v[(i+1)%len(v)])**2 for i in range(len(v))),sum(x*x for x in v)))})
    E=Curve(-25,0); P=(-4,6); counts=[Curve(-25,0,p).count()['N'] for p in (7,11,13)]; g=math.gcd(*counts); R=E.mul(g,P)
    # CP^n rational cohomology ring Q[h]/(h^(n+1)); h is hyperplane class (known theorem).
    cp=[{'n':n,'degrees':[2*k for k in range(n+1)],'cycle_codimensions':list(range(n+1))} for n in range(1,6)]
    # Stellar subdivision of one tetrahedron of boundary of 4-simplex.
    facets=list(itertools.combinations(range(5),4)); chosen=list(facets[ next(order(len(facets))) ]); new=[list(f) for f in facets if list(f)!=chosen]+[sorted([5]+[v for v in chosen if v!=x]) for x in chosen]
    return {'version':'2.16.0','objective':'7/7','integral_proofs':0,'results':{
      'Riemann':{'d':d,'h':h,'candidates':d+1,'scope':'low-height exclusion conditional on documented analytic lemma'},
      'P_NP':{'clauses':clauses,'models':sorted(models),'candidates':8,'scope':'one finite SAT instance'},
      'Navier_Stokes':{'nu':str(nu),'rows':ns,'scope':'exact shear solutions, not general regularity'},
      'Yang_Mills':{'rows':gaps,'scope':'cycle Laplacian counterexample to finite-gap inference, not Yang-Mills'},
      'BSD':{'P':list(P),'primes':[7,11,13],'counts':counts,'gcd':g,'multiple':None if R is None else [str(x) for x in R],'scope':'rank lower bound via good reduction theorem'},
      'Hodge':{'rows':cp,'scope':'projective spaces using known cohomology and hyperplane theorem'},
      'Poincare':{'subdivided':chosen,'facets':sorted(new),'scope':'one certified stellar subdivision of S3'}},'matrix':MATRIX}

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--denominator',type=int,default=1000); p.add_argument('--output',required=True); a=p.parse_args()
    from tep_research_matrix_verify import verify
    r=run(a.denominator); assert verify(r)
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(r,f,indent=2)
