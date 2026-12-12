"""TEP 2.1 — exact local obligations, not a proof of the millennium targets."""
import argparse, hashlib, json, time
from pathlib import Path
import sympy as s
from tep_proof import search, encode
from tep_integral_verify import verify_bound

# Each tuple: official problem, full objective, unresolved dependencies,
# variables, premises, local target, mathematical scope.
def obligations():
    x,y,z,w,a,b,c,d,m,X,Y=s.symbols('x y z w a b c d m X Y')
    A=s.Matrix([[a,b],[c,-a]]); B=s.Matrix([[x,y],[z,-x]]); C=s.Matrix([[d,w],[m,-d]])
    comm=lambda U,V: U*V-V*U
    jac=comm(A,comm(B,C))+comm(B,comm(C,A))+comm(C,comm(A,B))
    return [
      ('Riemann','Every nontrivial zero of the analytically continued zeta function has real part 1/2.', ['analytic continuation and zero domain','exclude off-line zeros, not just symmetry'],(x,y),[x+y-1],(x-y)**2-(2*x-1)**2,'Reflection symmetry identity; does not exclude off-line zeros.'),
      ('P_vs_NP','Establish P=NP by a uniform polynomial-time algorithm for an NP-complete language, or P!=NP by a rigorous separation.', ['uniform complexity model','general algorithm or lower bound'],(x,y,z),[x*x-x,y*y-y,z-x-y+2*x*y],z*z-z,'XOR output is Boolean for all Boolean inputs.'),
      ('Navier_Stokes','Establish one of the admissible Clay alternatives A–D for 3D incompressible Navier–Stokes, including initial data, forcing and domain conditions.', ['PDE function spaces and initial data','global estimates or admissible breakdown'],(a,b,c,d),[a+d],a*a+b*c+c*b+d*d-2*(a*a+b*c),'Trace identity for a traceless two-dimensional velocity-gradient model.'),
      ('Yang_Mills','For every compact simple gauge group construct a nontrivial quantum Yang–Mills theory on R^4 satisfying the required axioms, with a strictly positive mass gap.', ['continuum quantum field construction','axioms and spectral gap'],(a,b,c,d,x,y,z,w,m),[],s.expand(jac[0,1]),'Jacobi identity, off-diagonal coefficient for three traceless 2x2 matrices; no mass-gap implication.'),
      ('BSD','For every elliptic curve E over Q, rank E(Q) equals the order of vanishing of L(E,s) at s=1.', ['rational Mordell–Weil rank','analytic L-function order','general equality'],(x,y,m,X,Y,a,b),[y*y-x**3-a*x-b,2*y*m-3*x*x-a,X-m*m+2*x,Y-m*(x-X)+y],Y*Y-X**3-a*X-b,'Conditional doubling formula preserves the Weierstrass curve; nonzero y required to interpret slope.'),
      ('Hodge','For every smooth complex projective variety and codimension p, every rational Hodge class of type (p,p) is a rational linear combination of algebraic cycle classes.', ['cohomology and Hodge decomposition','cycle class map and surjectivity'],(a,b,c,d),[a-c,b-d],a*d-b*c,'Formal linear dependence identity, not cycle-class surjectivity.'),
      ('Poincare','Every closed simply connected topological 3-manifold is homeomorphic to S^3.', ['manifold topology','Ricci flow with surgery or alternative proof','global homeomorphism'],(x,y,z,w),[x*x+y*y+z*z+w*w-1],(x*x+y*y+z*z+w*w)**2-1,'Identity on the unit 3-sphere, not a classification of manifolds.')]

def run(folder, max_degree):
    folder=Path(folder); folder.mkdir(parents=True,exist_ok=True)
    for name,goal,missing,xs,fs,g,scope in obligations():
        binding={'variables':list(map(str,xs)),'premises':[encode(f,xs) for f in fs],'target':encode(g,xs)}
        spec={'problem':name,'objective':goal,'unresolved':missing,'scope':scope,'binding':binding}
        fingerprint=hashlib.sha256(json.dumps(spec,sort_keys=True).encode()).hexdigest()
        path=folder/(name+'.json')
        state=json.loads(path.read_text(encoding='utf8')) if path.exists() else {'spec':spec,'fingerprint':fingerprint,'attempts':[],'global_status':'NOT_PROVED_BY_TEP'}
        if state['fingerprint']!=fingerprint or state['spec']!=spec: raise ValueError('incompatible checkpoint')
        for item in state['attempts']:
            if item['certificate'] is not None and not verify_bound(item['certificate'],binding): raise ValueError('invalid checkpoint certificate')
        for degree in range(len(state['attempts']),max_degree+1):
            if any(item['status']=='LOCAL_PROVED' for item in state['attempts']): break
            t=time.perf_counter()
            if not fs and not binding['target']:
                cert={**binding,'multipliers':[]}
            else: cert=search(xs,fs,g,degree)
            if cert is not None and not verify_bound(cert,binding): raise RuntimeError('invalid certificate')
            state['attempts'].append({'degree':degree,'status':'LOCAL_PROVED' if cert else 'UNKNOWN','certificate':cert,'seconds':time.perf_counter()-t})
            tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(state,indent=2),encoding='utf8');tmp.replace(path)
        print(name, state['attempts'][-1]['status'] if state['attempts'] else 'UNKNOWN', 'NOT_PROVED_BY_TEP',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default='integral_run');p.add_argument('--degree',type=int,default=2);a=p.parse_args()
    if not 0<=a.degree<=2: p.error('degree 0..2 (resource limit)')
    run(a.output,a.degree)
