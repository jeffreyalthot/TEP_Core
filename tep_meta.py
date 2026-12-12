"""TEP 4.0.0: CPU scheduler, checked strategy synthesis and persistent residuals.
Scope: local polynomial models and abstract logic, NOT full Millennium proofs.
"""
import argparse, hashlib, json, sqlite3, subprocess, sys, time, shutil
from pathlib import Path
import sympy as s
from tep_autonomous import models,order,digest,atomic
from tep_adaptive import objectives,logic_search,closed_candidate,freeze,witness_search
from tep_unbounded import sparse_search
from tep_representation import discover,equations
import tep_meta_verify as V
ROOT=Path(__file__).resolve().parent

def synthesize(residual,degree):
    # Synthesis over a fixed grammar. A nonzero ideal residual triggers a
    # different representation, not an unjustified new premise.
    if residual!='0': return {'method':'radical','degree':degree}
    return {'method':'ideal','degree':degree}

def execute_plan(xs,fs,g,plan):
    method=plan['method']; degree=plan['degree']
    if method not in ('ideal','radical') or type(degree) is not int or degree<0: raise ValueError('invalid plan')
    data=(xs,fs,g) if method=='ideal' else V.lift(xs,fs,g)
    rem=s.groebner(data[1],*data[0],domain=s.QQ).reduce(data[2])[1]
    if rem!=0: return {'method':method,'status':'OUTSIDE_IDEAL','residual':str(rem)}
    cert,columns=sparse_search(*data,degree)
    out={'method':method,'status':'UNKNOWN','columns':columns,'certificate':cert}
    if cert:
        if not V.polynomial(out,xs,fs,g): raise ValueError('rejected certificate')
        out['status']='LOCAL_CERTIFIED'
    return out

def worker(job):
    name=job['problem']; kind=job['kind']; level=job['level']
    if kind=='polynomial':
        xs,fs,g=models()[name]; residual=str(s.groebner(fs,*xs,domain=s.QQ).reduce(g)[1]); plan=synthesize(residual,level)
        result=execute_plan(xs,fs,g,plan)
        result.update(plan=plan,original_residual=residual)
        if result['status']=='OUTSIDE_IDEAL': result['witness']=witness_search(xs,fs,g,level+1,1000)
        return result
    goal=freeze(job.get('formula',objectives()[name])); depth=min(level+2,128); budget=job['budget']
    if kind=='representation':
        try: rep=discover(goal)
        except ValueError as e: return {'status':'UNSUPPORTED','residual':str(e)}
        xs,fs,g=equations(rep['representation']); r=str(s.groebner(fs,*xs,domain=s.QQ).reduce(g)[1]); plan=synthesize(r,level)
        out=execute_plan(xs,fs,g,plan); out.update(representation=rep['representation'],plan=plan,original_residual=r)
        if out.get('certificate') and not V.representation(out,goal): raise ValueError('invalid representation proof')
        return out
    if kind=='logic':
        out=logic_search((),goal,depth,budget,[(freeze(x['formula']),freeze(x['proof'])) for x in job.get('learned',[])])
        if out['proof'] and not V.logic(out,goal): raise ValueError('invalid logical proof')
        return out
    raise ValueError('unknown job')

def dbopen(path):
    db=sqlite3.connect(path); db.execute('PRAGMA journal_mode=WAL'); db.execute('PRAGMA synchronous=FULL')
    db.executescript('''CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY, level INTEGER NOT NULL, body TEXT NOT NULL, result TEXT); CREATE TABLE IF NOT EXISTS lemmas(id TEXT PRIMARY KEY, body TEXT NOT NULL); CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT NOT NULL);''')
    stamp=digest([objectives(),{k:list(map(str,v)) for k,v in models().items()}])
    db.execute('INSERT OR IGNORE INTO meta VALUES(?,?)',('model',stamp)); db.commit()
    if db.execute('SELECT value FROM meta WHERE key="model"').fetchone()[0]!=stamp: raise ValueError('model changed')
    return db

def enqueue(db,job):
    ident=digest(job); db.execute('INSERT OR IGNORE INTO jobs VALUES(?,?,?,NULL)',(ident,job['level'],json.dumps(job)))

def seed(db,level,budget):
    names=list(objectives());
    for i in order(len(names)):
        name=names[i]
        for kind in ('polynomial','logic'):
            enqueue(db,dict(problem=name,kind=kind,level=level,budget=budget))
        if name=='P_NP': enqueue(db,dict(problem=name,kind='logic',level=level,budget=budget,formula=('imp',objectives()[name],('false',))))

def checked_lemmas(db):
    out=[]
    for key,body in db.execute('SELECT id,body FROM lemmas'):
        r=json.loads(body); f=freeze(r['formula'])
        if digest(f)!=key or not V.logic(r,f): raise ValueError('corrupted lemma')
        out.append(r)
    return out

def report(db):
    counts={}; problems={k:{'integral':'NOT_PROVED','jobs':0} for k in objectives()}; plans={}
    for body,result in db.execute('SELECT body,result FROM jobs WHERE result IS NOT NULL'):
        j,r=json.loads(body),json.loads(result); k=r['status']; counts[k]=counts.get(k,0)+1; problems[j['problem']]['jobs']+=1
        if 'plan' in r: m=r['plan']['method']; plans[m]=plans.get(m,0)+1
    return {'scope':'LOCAL_MODELS_AND_ABSTRACT_LOGIC_ONLY','integral_proofs':0,'objective':7,'completed':sum(counts.values()),'pending':db.execute('SELECT count(*) FROM jobs WHERE result IS NULL').fetchone()[0],'verified_lemmas':len(checked_lemmas(db)),'statuses':counts,'synthesized_plans':plans,'problems':problems,'optional_tools':{x:bool(shutil.which(x)) for x in ('lean','lake','z3')}}

def run(output,steps=28,budget=200,timeout=10,continuous=False):
    out=Path(output); out.mkdir(parents=True,exist_ok=True); db=dbopen(out/'research.sqlite3')
    try:
        checked_lemmas(db); done=0
        while continuous or done<steps:
            row=db.execute('SELECT id,body,level FROM jobs WHERE result IS NULL ORDER BY level,rowid LIMIT 1').fetchone()
            level=row[2] if row else db.execute('SELECT coalesce(max(level),-1)+1 FROM jobs').fetchone()[0]
            seeded=db.execute('SELECT value FROM meta WHERE key=?',('seeded:'+str(level),)).fetchone()
            if not seeded:
                seed(db,level,budget); db.execute('INSERT INTO meta VALUES(?,?)',('seeded:'+str(level),'1')); db.commit(); continue
            if row is None: raise RuntimeError('empty seeded level')
            key,body,_=row; j=json.loads(body); req=dict(j)
            if j['kind']=='logic': req['learned']=checked_lemmas(db)
            start=time.monotonic()
            try:
                cp=subprocess.run([sys.executable,str(ROOT/'tep_meta.py'),'--worker'],input=json.dumps(req),capture_output=True,text=True,timeout=timeout,cwd=ROOT)
                r=json.loads(cp.stdout) if cp.returncode==0 else {'status':'WORKER_ERROR','diagnostic':cp.stderr[-2000:]}
            except subprocess.TimeoutExpired: r={'status':'TIMEOUT'}
            except (ValueError,OSError) as e: r={'status':'WORKER_ERROR','diagnostic':str(e)}
            # Recheck proofs in parent before accepting. Generated plans are data only.
            f=freeze(j.get('formula',objectives()[j['problem']]))
            if r.get('certificate'):
                ok=V.polynomial(r,*models()[j['problem']]) if j['kind']=='polynomial' else V.representation(r,f)
                if not ok: raise ValueError('worker certificate rejected')
            if r.get('proof'):
                if not V.logic(r,f): raise ValueError('worker proof rejected')
                db.execute('INSERT OR IGNORE INTO lemmas VALUES(?,?)',(digest(f),json.dumps({'formula':f,'proof':r['proof']})))
            # Transform failed subgoals into new, closed obligations; never assume them.
            # Bounded fanout per job; later levels revisit the original goals.
            for residual in r.get('residuals',[])[:2]:
                candidate=closed_candidate(residual)
                if db.execute('SELECT 1 FROM lemmas WHERE id=?',(digest(candidate),)).fetchone(): continue
                for kind in ('logic','representation'):
                    enqueue(db,dict(problem=j['problem'],kind=kind,formula=candidate,level=j['level']+1,budget=budget))
            r['seconds']=time.monotonic()-start
            db.execute('UPDATE jobs SET result=? WHERE id=?',(json.dumps(r),key)); db.commit(); done+=1
            atomic(out/'report.json',report(db))
        return report(db)
    finally: db.close()

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--worker',action='store_true'); p.add_argument('--output'); p.add_argument('--steps',type=int,default=28); p.add_argument('--budget',type=int,default=200); p.add_argument('--timeout',type=float,default=10); p.add_argument('--continuous',action='store_true'); a=p.parse_args()
    if a.worker: print(json.dumps(worker(json.load(sys.stdin)))); sys.exit(0)
    if not a.output or min(a.steps,a.budget,a.timeout)<=0: p.error('output and positive limits required')
    try: print(json.dumps(run(a.output,a.steps,a.budget,a.timeout,a.continuous),indent=2))
    except KeyboardInterrupt: print('Interrupted; completed jobs committed; rerun to resume.')
