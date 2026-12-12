"""TEP 3.0: bounded, resumable discovery of polynomial consequences over Q.
Never interprets a local certificate as a Millennium proof.
"""
import argparse, hashlib, json, os, time
from pathlib import Path
import sympy as s
import tep_core
from tep_proof import encode, search
from tep_verifier import verify


def models():
    x,y,z,w,a,b,m,X,Y=s.symbols('x y z w a b m X Y')
    return {
        'Riemann': ((x,y), [x+y-1], 2*x-1),
        'P_NP': ((x,y), [x*x-x,y*y-y,x+y-1], x*y),
        'Navier_Stokes': ((x,y,a,b), [a-y,b+x], a*a+b*b-x*x-y*y),
        'Yang_Mills': ((a,b,x,y), [a-x,b-y], a*b-x*y),
        'BSD': ((x,y,a,b,m,X,Y), [y*y-x**3-a*x-b,2*y*m-3*x*x-a,X-m*m+2*x,Y-m*(x-X)+y], Y*Y-X**3-a*X-b),
        'Hodge': ((x,y), [x-y,y*y-1], x*x-1),
        'Poincare': ((x,y,z,w), [x*x+y*y+z*z+w*w-1], x*x+y*y+z*z+w*w-1),
    }


def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def order(n):
    seen=set()
    if n:
        for _,i in tep_core.candidats(n,limite=n):
            if i not in seen:
                seen.add(i); yield i
        yield from (i for i in range(n) if i not in seen)


def candidates(xs, fs, goal):
    """Generate elimination candidates and target residual, not arbitrary assumptions."""
    basis=s.groebner(fs,*xs,domain=s.QQ)
    residual=basis.reduce(s.expand(goal))[1]
    options=[('target',goal)]
    options.extend(('elimination',p.as_expr()) for p in basis.polys)
    options.extend(('difference',s.expand(f-g)) for i,f in enumerate(fs) for g in fs[i+1:])
    unique={}
    for kind,g in options:
        if g==0: continue
        p=s.Poly(g,*xs,domain=s.QQ).monic().as_expr()
        key=digest(encode(p,xs))
        if key not in unique: unique[key]=(kind,p)
    return residual,unique


def bound_certificate(c,xs,fs,g):
    return bool(c and c.get('variables')==list(map(str,xs)) and c.get('premises')==[encode(f,xs) for f in fs] and c.get('target')==encode(g,xs) and verify(c))


def atomic(path, obj):
    """Write a durable temporary JSON file, then replace the checkpoint.

    Retry Windows sharing/access errors without touching the old checkpoint.
    One writer per output directory is required.
    """
    import tempfile
    import sys

    path = Path(path)
    data = json.dumps(obj, ensure_ascii=False, indent=2)
    fd, name = tempfile.mkstemp(prefix=path.name + '.', suffix='.tmp',
                                dir=str(path.parent))
    tmp = Path(name)
    try:
        with os.fdopen(fd, 'w', encoding='utf8') as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
    except BaseException:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise

    delay = 0.05
    attempt = 0
    # On a permanent lock, keep waiting rather than lose progress.
    # Ctrl+C remains available; the complete temporary file is retained.
    while True:
        try:
            os.replace(tmp, path)
            return
        except OSError as exc:
            if not (isinstance(exc, PermissionError) or
                    getattr(exc, 'winerror', None) in (5, 32, 33)):
                print(f'[TEP] Sauvegarde non publiee : {tmp}',
                      file=sys.stderr, flush=True)
                raise
            attempt += 1
            if attempt == 1 or attempt % 10 == 0:
                print(f'[TEP] Sauvegarde verrouillee : {path}; '
                      f'tentative {attempt}; copie : {tmp}',
                      file=sys.stderr, flush=True)
            time.sleep(delay)
            delay = min(delay * 2, 2.0)



def run(output, maximum=1, budget=100):
    if not 0<=maximum<=3 or budget<1: raise ValueError('degree 0..3; budget >=1')
    out=Path(output); out.mkdir(parents=True,exist_ok=True); path=out/'state.json'
    definitions=models()
    fingerprint=digest({k:[list(map(str,xs)),[encode(f,xs) for f in fs],encode(g,xs)] for k,(xs,fs,g) in definitions.items()})
    state=json.loads(path.read_text(encoding='utf8')) if path.exists() else {'model_hash':fingerprint,'attempts':{},'knowledge':{},'events':[]}
    if state['model_hash']!=fingerprint: raise ValueError('models changed')
    # Revalidate all saved certificates against the original model and generated target.
    plans={k:candidates(*v) for k,v in definitions.items()}
    for key,entry in state['knowledge'].items():
        name,cid=key.split(':',1); xs,fs,_=definitions[name]; _,g=plans[name][1][cid]
        if not bound_certificate(entry,xs,fs,g): raise ValueError('invalid saved certificate')
    jobs=[]; report={}
    for name,(xs,fs,goal) in definitions.items():
        residual,opts=plans[name]
        report[name]={'scope':'local polynomial model only','target':str(goal),'normal_form':str(residual),'missing':[],'full_statement':'NOT_PROVED'}
        for cid,(kind,g) in opts.items():
            key=name+':'+cid
            if key in state['knowledge']: continue
            for d in range(maximum+1):
                if key+':'+str(d) not in state['attempts']: jobs.append((name,cid,kind,g,d))
    # Fairness: each degree is processed across all problems before the next degree.
    count=0
    for d in range(maximum+1):
        group=[j for j in jobs if j[-1]==d]
        for i in order(len(group)):
            if count>=budget: break
            name,cid,kind,g,d=group[i]; key=name+':'+cid; attempt=key+':'+str(d)
            if key in state['knowledge']: continue
            xs,fs,_=definitions[name]; start=time.perf_counter()
            # Guard against very large dense linear systems.
            import math
            if len(fs)*math.comb(len(xs)+d,d)>250:
                status='RESOURCE_LIMIT'; cert=None
            else:
                cert=search(xs,fs,g,d); status='CERTIFIED' if bound_certificate(cert,xs,fs,g) else 'RESIDUAL'
            event={'problem':name,'candidate':str(g),'kind':kind,'degree':d,'status':status,'seconds':time.perf_counter()-start}
            state['attempts'][attempt]=status; state['events'].append(event)
            if status=='CERTIFIED': state['knowledge'][key]=cert
            atomic(path,state); count+=1
    for name,(xs,fs,goal) in definitions.items():
        r=report[name]; residual,opts=plans[name]
        target_id=digest(encode(s.Poly(goal,*xs,domain=s.QQ).monic().as_expr(),xs))
        r['local_target_verified']=name+':'+target_id in state['knowledge']
        if residual!=0: r['missing'].append({'kind':'NONZERO_NORMAL_FORM','expression':str(residual),'meaning':'target not in ideal of supplied premises; no new premise may be assumed'})
        elif not r['local_target_verified']: r['missing'].append({'kind':'CERTIFICATE_SEARCH_PENDING','meaning':'increase search budget or use sparse certificate algorithm'})
        r['missing'].append({'kind':'FULL_STATEMENT_NOT_FORMALIZED','meaning':'local polynomial model is not the official quantified theorem'})
    result={'objective':'7/7','integral_proofs':0,'new_attempts':count,'total_attempts':len(state['attempts']),'certificates':len(state['knowledge']),'problems':report}
    atomic(out/'report.json',result); return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);p.add_argument('--degree',type=int,default=1);p.add_argument('--budget',type=int,default=100);a=p.parse_args();print(json.dumps(run(a.output,a.degree,a.budget),ensure_ascii=False,indent=2))
