"""TEP 3.2: persistent, fair, multi-strategy search over explicit models.
A local certificate or abstract countermodel NEVER proves a Millennium statement.
"""
import argparse, json, itertools, time, os, sys
from pathlib import Path
from fractions import Fraction
import sympy as s
from tep_autonomous import models, order, digest, atomic, bound_certificate
from tep_unbounded import sparse_search
from tep_deduction_verify import check, valid, free, subst


def freeze(x):
    return tuple(map(freeze,x)) if isinstance(x,(list,tuple)) else x


def atom(name,*args): return ('p',name,*args)
def imp(a,b): return ('imp',a,b)
def all_(x,a): return ('all',x,a)
def neg(a): return imp(a,('false',))
def conj(a,b): return ('and',a,b)


def objectives():
    """Opaque-predicate abstractions: no unproved mathematical bridge as axiom."""
    x='?x'
    def universal(a,b): return all_(x,imp(atom(a,x),atom(b,x)))
    p=atom('P_equals_NP')
    return {
        'Riemann': universal('nontrivial_zeta_zero','real_part_one_half'),
        'P_NP': p, # search p and its negation separately; excluded middle is not a solution
        'Navier_Stokes': universal('admissible_initial_data','global_smooth_solution'),
        'Yang_Mills': all_(x,imp(atom('compact_simple_gauge_group',x),('ex','?q',conj(atom('quantum_YM_theory',x,'?q'),atom('positive_mass_gap','?q'))))),
        'BSD': universal('elliptic_curve_over_Q','rank_equals_order'),
        'Hodge': all_(x,imp(atom('rational_Hodge_class',x),('ex','?c',atom('algebraic_cycle_represents','?c',x)))),
        'Poincare': universal('closed_simply_connected_3_manifold','homeomorphic_S3'),
    }


def logic_search(context, goal, depth, budget, learned=()):
    """Backward proof search, actual failed subgoals recorded. No assumption injection.
    Learned formulas must already have proofs from the empty context.
    """
    context=freeze(context); goal=freeze(goal)
    if not valid(goal) or not all(valid(a) for a in context): raise ValueError('invalid formula')
    for a,p in learned:
        if not check((),a,p): raise ValueError('invalid learned lemma')
    count=0; residual={}; memo={}
    def search(c,g,d,trail):
        nonlocal count
        key=(c,g,d)
        if key in memo: return memo[key]
        if count>=budget or d<0 or (c,g) in trail: return None
        count+=1
        if g in c: return ('hyp',)
        for a,p in learned:
            # Closed proofs can be reused under hypotheses via weakening,
            # but check again to catch eigenvariable collisions.
            if a==g and check(c,g,p): return p
        if not d:
            residual[digest([c,g])]={'context':c,'goal':g,'reason':'DEPTH'}; return None
        def variable_names(t):
            if isinstance(t,tuple): return set().union(*(variable_names(z) for z in t))
            return {t} if isinstance(t,str) and t.startswith('?') else set()
        used=variable_names(g)|variable_names(c); i=0
        while '?v'+str(i) in used: i+=1
        v='?v'+str(i); rules=[]
        def add(k,sub,args=()): rules.append((k,sub,args))
        if g[0]=='imp': add('imp_i',[(c+(g[1],),g[2])])
        if g[0]=='and': add('and_i',[(c,g[1]),(c,g[2])])
        if g[0]=='all': add('all_i',[(c,subst(g[2],g[1],v))],(v,))
        terms=tuple(dict.fromkeys(('0',*sorted(used),v,*[('S',t) for t in sorted(used)])))
        if g[0]=='ex':
            for t in terms:
                try: add('ex_i',[(c,subst(g[2],g[1],t))],(t,))
                except ValueError: pass
        for a in c:
            if a[0]=='imp' and a[2]==g: add('imp_e',[(c,a),(c,a[1])],(a[1],))
            if a[0]=='and':
                for j in (1,2):
                    if a[j]==g: add('and_e',[(c,a)],(a,j))
            if a[0]=='all':
                for t in terms:
                    try:
                        if subst(a[2],a[1],t)==g: add('all_e',[(c,a)],(a,t))
                    except ValueError: pass
            if a[0]=='ex': add('ex_e',[(c,a),(c+(subst(a[2],a[1],v),),g)],(a,v))
        if ('false',) in c: add('false_e',[(c,('false',))])
        # Classical contradiction, but only as a search branch; checker verifies it.
        if g!=('false',) and neg(g) not in c: add('raa',[(c+(neg(g),),('false',))])
        for j in order(len(rules)):
            k,subs,args=rules[j]; ps=[]
            for cc,gg in subs:
                p=search(cc,gg,d-1,trail|{(c,g)})
                if p is None: break
                ps.append(p)
            else:
                p=(k,*args,*ps)
                if check(c,g,p): memo[key]=p; return p
        residual[digest([c,g])]={'context':c,'goal':g,'reason':'NO_VERIFIED_RULE_CHAIN'}
        # Failures depend on the active path; do not cache them as permanent.
        return None
    proof=search(context,goal,depth,set())
    if proof is not None and not check(context,goal,proof): raise RuntimeError('rejected proof')
    return {'proof':proof,'attempts':count,'residuals':list(residual.values()),'status':'VERIFIED_CONDITIONAL' if proof is not None else 'UNKNOWN'}


def closed_candidate(residual):
    """Discharge hypotheses and universally close free variables; not an axiom."""
    g=freeze(residual['goal']); c=freeze(residual['context'])
    for a in reversed(c): g=imp(a,g)
    for v in sorted(free(g),reverse=True): g=all_(v,g)
    return g


def witness_search(xs,fs,g,radius,limit=2000):
    """Exact rational witness to failure of a LOCAL implication only."""
    vals=[s.S(0)]
    for n in range(1,radius+1): vals.extend([s.Integer(n),-s.Integer(n),s.Rational(1,n),-s.Rational(1,n)])
    vals=list(dict.fromkeys(vals)); count=0
    # stream instead of constructing an exponentially large Cartesian product
    for tup in itertools.islice(itertools.product(vals,repeat=len(xs)),limit):
        count+=1; sub=dict(zip(xs,tup))
        if all(f.subs(sub)==0 for f in fs) and g.subs(sub)!=0:
            return {'status':'LOCAL_COUNTERMODEL','attempts':count,'witness':list(map(str,tup)),'target_value':str(g.subs(sub))}
    return {'status':'UNKNOWN','attempts':count}


def generate_extension(out,formula,proof):
    if free(formula) or not check((),formula,proof): raise ValueError('unverified lemma')
    key=digest(formula); path=out/('lemma_'+key+'.py')
    source=f'from tep_deduction_verify import check\nFORMULA = {formula!r}\nPROOF = {proof!r}\ndef verified():\n    if not check((), FORMULA, PROOF):\n        raise ValueError("invalid proof")\n    return FORMULA\n'
    compile(source,str(path),'exec'); path.write_text(source,encoding='utf8')
    return key


def run(output,rounds=1,budget=1000,continuous=False):
    out=Path(output); out.mkdir(parents=True,exist_ok=True); ext=out/'extensions'; ext.mkdir(exist_ok=True)
    path=out/'adaptive_state.json'; defs=models(); targets=objectives(); fingerprint=digest([targets,{k:[list(map(str,x)),list(map(str,f)),str(g)] for k,(x,f,g) in defs.items()}])
    state=json.loads(path.read_text(encoding='utf8')) if path.exists() else {'fingerprint':fingerprint,'round':0,'cursor':0,'events':[],'lemmas':{},'local_certificates':{},'countermodels':{},'residuals':{},'attempted':{}}
    if state['fingerprint']!=fingerprint: raise ValueError('changed objectives')
    for k,c in state['local_certificates'].items():
        if not bound_certificate(c,*defs[k]): raise ValueError('invalid polynomial checkpoint')
    for k,l in state['lemmas'].items():
        f,p=freeze(l['formula']),freeze(l['proof'])
        if digest(f)!=k or free(f) or not check((),f,p): raise ValueError('invalid lemma checkpoint')
        generate_extension(ext,f,p)
    from tep_representation import equations
    from tep_representation_verify import verify as verify_rep
    for key,r in state.get('representations',{}).items():
        f=freeze(r['formula']); rep=r['representation']
        if digest(f)!=key or not verify_rep(f,rep): raise ValueError('invalid saved representation')
        if r.get('certificate') and not bound_certificate(r['certificate'],*equations(rep)): raise ValueError('invalid representation certificate')
    completed=0; names=list(targets)
    while continuous or completed<rounds*len(names):
        stage=state['round']; idx=state['cursor']; name=names[idx]; xs,fs,g=defs[name]; goal=targets[name]
        start=time.monotonic(); event={'problem':name,'round':stage,'scope':'LOCAL_MODELS_AND_OPAQUE_LOGIC_ONLY','integral_status':'NOT_PROVED'}
        # Choose the next operation from the preceding residual, not a predefined expression requirement.
        if name not in state['local_certificates'] and name not in state['countermodels']:
            rem=s.groebner(fs,*xs,domain=s.QQ).reduce(s.expand(g))[1]; event['polynomial_residual']=str(rem)
            if rem!=0:
                event['polynomial']=witness_search(xs,fs,g,stage+1,budget)
                if event['polynomial']['status']=='LOCAL_COUNTERMODEL': state['countermodels'][name]=event['polynomial']
            else:
                # Existing sparse prover; cap work per stage to prevent uncontrolled allocation.
                import math
                if len(fs)*math.comb(len(xs)+stage,stage)<=max(250,budget):
                    cert,cols=sparse_search(xs,fs,g,stage); event['polynomial']={'columns':cols,'status':'LOCAL_CERTIFIED' if cert else 'RETRY'}
                    if cert: state['local_certificates'][name]=cert
                else: event['polynomial']={'status':'RESOURCE_LIMIT'}
        learned=[(freeze(l['formula']),freeze(l['proof'])) for l in state['lemmas'].values()]
        depth=stage+2
        # Python stack is finite. Report it rather than pretending infinite capacity.
        depth=min(depth, max(2,(sys.getrecursionlimit()-100)//4))
        result=logic_search((),goal,depth,budget,learned); event['logic']={k:v for k,v in result.items() if k!='residuals'}
        if name=='P_NP': event['alternative']=logic_search((),neg(goal),depth,budget,learned)['status']
        rs=result['residuals']; state['residuals'][name]=rs
        from tep_representation import discover
        reps=state.setdefault('representations',{})
        new_reps=[]
        for r in rs[:16]:
            f=freeze(r['goal'])
            for a in reversed(freeze(r['context'])): f=imp(a,f)
            key=digest(f)
            if key in reps: continue
            try: compiled=discover(f)
            except ValueError: continue
            xs2,fs2,g2=equations(compiled['representation'])
            rem2=s.groebner(fs2,*xs2,domain=s.QQ).reduce(g2)[1]
            compiled['residual']=str(rem2)
            if rem2==0:
                cert2,cols2=sparse_search(xs2,fs2,g2,1)
                compiled['certificate']=cert2; compiled['columns']=cols2
            reps[key]={'formula':f,**compiled}; new_reps.append(key)
        event['new_representations']=new_reps
        # Try a closed lemma derived from actual residual context. Never assume it.
        candidates={digest(f):f for f in map(closed_candidate,rs)}
        # Also derive the logical identity for residual hypotheses as a reusable structural rule.
        for r in rs:
            for a in freeze(r['context']):
                f=closed_candidate({'context':(a,), 'goal':a}); candidates[digest(f)]=f
        added=[]
        for key in sorted(candidates)[:16]:
            if key in state['lemmas'] or state['attempted'].get(key,-1)>=depth: continue
            f=candidates[key]; state['attempted'][key]=depth
            p=logic_search((),f,depth,max(20,budget//16),learned)['proof']
            if p is not None:
                key=generate_extension(ext,f,p); state['lemmas'][key]={'formula':f,'proof':p}; added.append(key); learned.append((f,p))
        event['new_lemmas']=added; event['residual_count']=len(rs); event['seconds']=time.monotonic()-start
        state['events'].append(event); state['cursor']+=1
        if state['cursor']==len(names): state['cursor']=0; state['round']+=1
        atomic(path,state); completed+=1
        report={'integral_proofs':0,'local_certificates':len(state['local_certificates']),'abstract_lemmas':len(state['lemmas']),'representations':len(state.get('representations',{})), 'representation_certificates':sum(bool(r.get('certificate')) for r in state.get('representations',{}).values()),'local_countermodels':len(state['countermodels']),'events':len(state['events']),'round':state['round'],'scope':'No full formalization. Opaque logic targets and local polynomial models.'}
        atomic(out/'adaptive_report.json',report)
    return report


if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output',required=True); p.add_argument('--rounds',type=int,default=1); p.add_argument('--budget',type=int,default=1000); p.add_argument('--continuous',action='store_true'); a=p.parse_args()
    if a.rounds<1 or a.budget<1: p.error('positive rounds and budget required')
    try: print(json.dumps(run(a.output,a.rounds,a.budget,a.continuous),indent=2))
    except KeyboardInterrupt: print('Interrupted; last completed stage saved.')
