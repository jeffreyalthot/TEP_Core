"""Original TEP scheduler, no Lean. No abstract result can certify a Clay problem."""
import argparse,json,sqlite3,subprocess,sys,time,os
from tep_live_trace import install
EVENT=lambda *args, **kwargs: None
from pathlib import Path
from tep_autonomous import order,atomic,digest
from tep_adaptive import objectives,freeze,logic_search,closed_candidate
from tep_meta_verify import logic
from tep_semantic import search
from tep_semantic_verify import countermodel
from tep_meta import worker as historical_worker
ROOT=Path(__file__).resolve().parent
STRATEGIES=('semantic','logic','polynomial','representation')


def worker(j):
    f=freeze(j['formula']); level=j['level']; kind=j['kind']
    if kind=='semantic': return search(f,j.get('size',level+1),j['budget'],j.get('offset',0))
    if kind=='logic': return logic_search((),f,level+3,j['budget'],[(freeze(x['formula']),freeze(x['proof'])) for x in j.get('learned',[])])
    return historical_worker(j)


def run(output,steps=28,budget=100,timeout=3,continuous=False):
    out=Path(output); out.mkdir(parents=True,exist_ok=True); db=sqlite3.connect(out/'research_v41.sqlite3')
    db.execute('PRAGMA journal_mode=WAL'); db.execute('PRAGMA synchronous=FULL')
    db.executescript('CREATE TABLE IF NOT EXISTS jobs(id TEXT PRIMARY KEY,level INTEGER,body TEXT,result TEXT); CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY,value TEXT); CREATE TABLE IF NOT EXISTS lemmas(id TEXT PRIMARY KEY,body TEXT);')
    goals=objectives(); stamp=digest([goals,STRATEGIES,budget,timeout]); db.execute('INSERT OR IGNORE INTO settings VALUES(?,?)',('stamp',stamp)); db.commit()
    def enqueue(j):
        cur=db.execute('INSERT OR IGNORE INTO jobs VALUES(?,?,?,NULL)',(digest(j),j['level'],json.dumps(j)))
        if cur.rowcount: EVENT('ENQUEUE',job=j)
    def report():
        counts={}; per={p:{'integral':'NOT_PROVED','attempts':0} for p in goals}
        for body,result in db.execute('SELECT body,result FROM jobs WHERE result IS NOT NULL'):
            j,r=json.loads(body),json.loads(result); counts[r['status']]=counts.get(r['status'],0)+1; per[j['problem']]['attempts']+=1
        return {'integral_proofs':0,'objective':7,'scope':'ABSTRACT_AND_LOCAL_ONLY','statuses':counts,'verified_lemmas':db.execute('SELECT count(*) FROM lemmas').fetchone()[0],'completed':sum(counts.values()),'pending':db.execute('SELECT count(*) FROM jobs WHERE result IS NULL').fetchone()[0],'problems':per}
    try:
        if db.execute('SELECT value FROM settings WHERE key="stamp"').fetchone()[0]!=stamp: raise ValueError('configuration changed; use another directory')
        done=0
        while continuous or done<steps:
            row=db.execute('SELECT id,body FROM jobs WHERE result IS NULL ORDER BY level,rowid LIMIT 1').fetchone()
            level=json.loads(row[1])['level'] if row else db.execute('SELECT coalesce(max(level),-1)+1 FROM jobs').fetchone()[0]
            marker='seed:'+str(level)
            if not db.execute('SELECT 1 FROM settings WHERE key=?',(marker,)).fetchone():
                names=list(goals)
                for k in order(len(names)):
                    p=names[k]
                    for kind in STRATEGIES:
                        enqueue(dict(problem=p,formula=goals[p],kind=kind,level=level,budget=budget*(level+1)))
                    if p=='P_NP':
                        for kind in ('semantic','logic'): enqueue(dict(problem=p,formula=('imp',goals[p],('false',)),kind=kind,level=level,budget=budget*(level+1)))
                db.execute('INSERT INTO settings VALUES(?,?)',(marker,'1')); db.commit(); continue
            if row is None: raise RuntimeError('unexpected empty queue')
            ident,body=row; j=json.loads(body); f=freeze(j['formula']); start=time.monotonic()
            EVENT('TASK_START',id=ident,job=j)
            request=dict(j)
            if j['kind']=='logic':
                request['learned']=[x for (b,) in db.execute('SELECT body FROM lemmas ORDER BY rowid DESC LIMIT 32') if logic((x:=json.loads(b)),freeze(x['formula']))]
            try:
                cp=subprocess.run([sys.executable,str(ROOT/'tep_research_v42.py'),'--worker'],input=json.dumps(request),text=True,stdout=subprocess.PIPE,stderr=None,timeout=timeout*(level+1),cwd=ROOT)
                r=json.loads(cp.stdout) if cp.returncode==0 else {'status':'WORKER_ERROR','detail':'See worker journal'}
            except subprocess.TimeoutExpired: r={'status':'TIMEOUT'}
            except (ValueError,OSError) as e: r={'status':'WORKER_ERROR','detail':str(e)}
            if r.get('model') and not countermodel(f,r['model']): r={'status':'REJECTED_MODEL'}
            if r.get('proof'):
                if not logic(r,f): r={'status':'REJECTED_PROOF'}
                else: db.execute('INSERT OR IGNORE INTO lemmas VALUES(?,?)',(digest(f),json.dumps({'formula':f,'proof':r['proof']})))
            if r.get('certificate'):
                from tep_meta_verify import polynomial,representation
                from tep_autonomous import models
                ok=polynomial(r,*models()[j['problem']]) if j['kind']=='polynomial' else representation(r,f)
                if not ok: r={'status':'REJECTED_CERTIFICATE'}
            if r.get('status')=='UNKNOWN' and j['kind']=='semantic' and 'next_offset' in r:
                enqueue(dict(j,level=level+1,size=r['size'],offset=r['next_offset']))
            for residual in r.get('residuals',[])[:2]:
                try: candidate=closed_candidate(residual)
                except (ValueError,TypeError): continue
                for kind in ('semantic','logic','representation'): enqueue(dict(problem=j['problem'],formula=candidate,kind=kind,level=level+1,budget=budget*(level+2)))
            r['seconds']=time.monotonic()-start; db.execute('UPDATE jobs SET result=? WHERE id=?',(json.dumps(r),ident)); db.commit(); done+=1; atomic(out/'report.json',report()); EVENT('TASK_RESULT',id=ident,job=j,result=r); EVENT('PROGRESS',report=report())
        return report()
    finally: db.close()

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--worker',action='store_true'); p.add_argument('--output'); p.add_argument('--steps',type=int,default=30); p.add_argument('--budget',type=int,default=100); p.add_argument('--timeout',type=float,default=3); p.add_argument('--continuous',action='store_true'); p.add_argument('--trace-scope',choices=('project','python'),default='project'); p.add_argument('--display',choices=('all','summary','none'),default='all'); a=p.parse_args()
    if a.worker:
        EVENT=install(os.environ['TEP_TRACE_DIR'],os.environ['TEP_TRACE_SCOPE'],os.environ['TEP_TRACE_DISPLAY'])
        job=json.load(sys.stdin); EVENT('WORKER_START',job=job); result=worker(job); EVENT('WORKER_RESULT',result=result); print(json.dumps(result)); sys.exit(0)
    if not a.output or min(a.steps,a.budget,a.timeout)<=0: p.error('positive limits and output required')
    os.environ.update(TEP_TRACE_DIR=str(Path(a.output).resolve()/'live_traces'),TEP_TRACE_SCOPE=a.trace_scope,TEP_TRACE_DISPLAY=a.display)
    EVENT=install(os.environ['TEP_TRACE_DIR'],a.trace_scope,a.display)
    try: print(json.dumps(run(a.output,a.steps,a.budget,a.timeout,a.continuous),indent=2)); EVENT('STOP',reason='step budget')
    except KeyboardInterrupt: EVENT('STOP',reason='keyboard interrupt'); print('Interruption: transactions terminées conservées.')
