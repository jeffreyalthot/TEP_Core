"""Progressive exact polynomial exploration. Jeffrey Althot — TEP 2.0.0."""
import argparse, hashlib, json, itertools, time
from pathlib import Path
import sympy as s
import tep_core
from tep_proof import search, encode
from tep_verifier import verify


def problems():
    x,y,z,w,a,b=s.symbols('x y z w a b')
    return [
      ('Riemann',(x,y),[x+y-1],[(x-y)**2-(2*x-1)**2,2*x-1], 'Symmetry model only; prove exclusion of off-line zeta zeros.'),
      ('P vs NP',(x,y),[x*x-x,y*y-y,x+y-1],[x*y,x**3-x], 'Prove equality or separation of P and NP.'),
      ('Navier-Stokes',(x,y,a,b),[a-y,b+x],[a*a+b*b-x*x-y*y,x*a+y*b], 'Global regularity/existence or admissible breakdown in 3D.'),
      ('Yang-Mills',(a,b,x,y),[a-x,b-y],[a*b-x*y,a*a-b*b-x*x+y*y], 'Construct 4D quantum Yang-Mills and prove positive mass gap.'),
      ('BSD',(x,y),[y*y-x**3+x],[y**4-(x**3-x)**2,x*y*y-x**4+x*x], 'Prove rank equals order of vanishing of L at 1.'),
      ('Hodge',(a,b,x,y),[a-x,b-y],[a+b-x-y,a*b-x*y], 'Prove every rational Hodge class is an algebraic cycle class.'),
      ('Poincare',(x,y,z,w),[x*x+y*y+z*z+w*w-1],[(x*x+y*y+z*z+w*w)**2-1,x*x+y*y+z*z+w*w-1], 'Formalize known Perelman proof for all closed simply connected 3-manifolds.')]


def discover(xs, fs, degree, limit):
    """Generate consequences without a supplied target by exact elimination."""
    mon=[m for m in itertools.product(range(degree+1),repeat=len(xs)) if sum(m)<=degree]
    pairs=list(itertools.product(range(len(fs)),mon))
    seen=set(); order=[]
    for _,i in tep_core.candidats(len(pairs),limite=len(pairs)):
        if i not in seen: seen.add(i); order.append(i)
    order.extend(i for i in range(len(pairs)) if i not in seen)
    polys=[s.Poly(fs[pairs[i][0]]*s.prod(x**k for x,k in zip(xs,pairs[i][1])),*xs,domain=s.QQ) for i in order]
    mons=sorted(set().union(*(set(p.monoms()) for p in polys)),reverse=True)
    mat=s.Matrix([[p.coeff_monomial(m) for m in mons] for p in polys]); reduced,_=mat.rref()
    out=[]
    for row in reduced.tolist():
        if not any(row): continue
        g=s.expand(sum(c*s.prod(x**k for x,k in zip(xs,m)) for c,m in zip(row,mons)))
        if any(s.expand(g-f)==0 or s.expand(g+f)==0 for f in fs): continue
        cert=search(xs,fs,g,degree)
        if cert and verify(cert): out.append({'expression':str(g),'certificate':cert})
        if len(out)>=limit: break
    return out


def run(folder, max_degree):
    folder=Path(folder); folder.mkdir(parents=True,exist_ok=True)
    for name,xs,fs,targets,obligation in problems():
        fingerprint=hashlib.sha256(repr((name,xs,fs,targets,obligation)).encode()).hexdigest()
        path=folder/(name.replace(' ','_')+'.json')
        state=json.loads(path.read_text()) if path.exists() else {'problem':name,'fingerprint':fingerprint,'global_status':'NOT_PROVED_BY_TEP','official_status':'KNOWN_PROVED' if name=='Poincare' else 'OPEN','obligation':obligation,'stages':[]}
        if state['fingerprint']!=fingerprint: raise ValueError('Checkpoint incompatible')
        for d in range(len(state['stages']),max_degree+1):
            t=time.perf_counter(); results=[]
            for g in targets:
                cert=search(xs,fs,g,d)
                results.append({'target':str(g),'status':'CERTIFIED_CONDITIONAL' if cert else 'UNKNOWN','certificate':cert})
            stage={'degree':d,'targets':results,'discovered':discover(xs,fs,d,3),'seconds':time.perf_counter()-t}
            state['stages'].append(stage)
            tmp=path.with_suffix('.tmp'); tmp.write_text(json.dumps(state,indent=2),encoding='utf8'); tmp.replace(path)
        print(name, 'degree',len(state['stages'])-1,'global',state['global_status'])
    # Exact counterexample to symmetry implication, NOT to Riemann hypothesis.
    (folder/'symmetry_countermodel.json').write_text(json.dumps({'premise':'x+y=1','target':'2*x-1=0','x':'1/4','y':'3/4','scope':'symmetry model only, not zeta zeros'},indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default='exploration');p.add_argument('--degree',type=int,default=2);a=p.parse_args()
    if not 0<=a.degree<=3: p.error('degree 0..3')
    run(a.output,a.degree)
