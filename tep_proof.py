"""TEP 2.0: bounded polynomial consequence search over Q."""
import itertools, json, argparse
from pathlib import Path
import sympy as s
import tep_core
from tep_verifier import verify

def encode(p, xs):
    return [[list(m),str(c)] for m,c in s.Poly(p,*xs,domain=s.QQ).terms() if c]

def search(xs, premises, target, degree=2):
    if not 0 <= degree <= 5: raise ValueError('degree 0..5')
    mon=[m for m in itertools.product(range(degree+1),repeat=len(xs)) if sum(m)<=degree]
    pairs=list(itertools.product(range(len(premises)),mon))
    if not pairs: return None
    seen=set(); order=[]
    for _,i in tep_core.candidats(len(pairs),limite=len(pairs)):
        if i not in seen: seen.add(i); order.append(i)
    order.extend(i for i in range(len(pairs)) if i not in seen)
    terms=[pairs[i] for i in order]
    cols=[s.Poly(premises[i]*s.prod(x**k for x,k in zip(xs,m)),*xs,domain=s.QQ).as_dict() for i,m in terms]
    goal=s.Poly(target,*xs,domain=s.QQ).as_dict()
    rows=sorted(set(goal).union(*(set(c) for c in cols)))
    if not rows: return None
    A=s.Matrix([[c.get(r,0) for c in cols] for r in rows]); b=s.Matrix([goal.get(r,0) for r in rows])
    try: sol,params=A.gauss_jordan_solve(b)
    except ValueError: return None
    sol=sol.subs({p:0 for p in params})
    mult=[0]*len(premises)
    for (i,m),c in zip(terms,sol): mult[i]+=c*s.prod(x**k for x,k in zip(xs,m))
    cert={'variables':[str(x) for x in xs],'premises':[encode(p,xs) for p in premises],'target':encode(target,xs),'multipliers':[encode(p,xs) for p in mult],'candidate_order':order,'degree':degree}
    if not verify(cert): raise RuntimeError('certificate rejected')
    return cert

def main():
    from tep_millennium import cases
    p=argparse.ArgumentParser(); p.add_argument('--degree',type=int,default=2); p.add_argument('--output',default='proof_run.json'); a=p.parse_args()
    results=[]
    for name,xs,fs,g,obligation in cases():
        cert=search(xs,fs,g,a.degree)
        results.append({'problem':name,'local_status':'CERTIFIED' if cert else 'UNKNOWN','global_status':'NOT_PROVED_BY_TEP','obligation':obligation,'certificate':cert})
    with open(a.output,'x',encoding='utf8') as f: json.dump(results,f,indent=2,ensure_ascii=False)
    for r in results: print(r['problem'],r['local_status'],r['global_status'])
if __name__=='__main__': main()
