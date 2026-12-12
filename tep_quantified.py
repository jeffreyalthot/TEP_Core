"""TEP-guided forward chaining for finite function-free Horn logic."""
from tep_core import candidats
from tep_quantified_verify import atom,variables,verify

def ordered(n):
    if n:
        first=next(candidats(n,1))[1]
        yield first
        yield from (i for i in range(n) if i!=first)

def unify(pattern,value,sub):
    if len(pattern)!=len(value) or pattern[0]!=value[0]: return None
    out=dict(sub)
    for p,v in zip(pattern[1:],value[1:]):
        if p.startswith('?'):
            if p in out and out[p]!=v: return None
            out[p]=v
        elif p!=v: return None
    return out

def prove(facts,rules,goal,budget=100000):
    if type(budget) is not int or budget<0: raise ValueError('budget')
    facts=[atom(a,True) for a in facts]; goal=atom(goal,True)
    rules=[([atom(a) for a in b],atom(h)) for b,h in rules]
    for b,h in rules:
        if not variables(h)<=set().union(*(variables(a) for a in b)): raise ValueError('unbound head variable')
    rows=list(facts); seen=set(rows); proof=[]; attempts=0
    class Exhausted(Exception): pass
    def matches(body,snapshot,k=0,sub=None,parents=()):
        nonlocal attempts
        sub={} if sub is None else sub
        if k==len(body): yield sub,parents; return
        for j in ordered(len(snapshot)):
            if attempts>=budget: raise Exhausted
            attempts+=1
            s=unify(body[k],snapshot[j],sub)
            if s is not None: yield from matches(body,snapshot,k+1,s,parents+(j,))
    def result(status):
        if status=='PROVED_LOCAL' and not verify(facts,rules,goal,proof): raise RuntimeError('invalid certificate')
        return dict(status=status,attempts=attempts,proof=proof)
    if goal in seen: return result('PROVED_LOCAL')
    try:
        while True:
            snapshot=list(rows)
            for i in ordered(len(rules)):
                body,head=rules[i]
                for sub,parents in matches(body,snapshot):
                    a=(head[0],)+tuple(sub.get(v,v) for v in head[1:])
                    if a in seen: continue
                    seen.add(a); rows.append(a)
                    proof.append(dict(rule=i,parents=list(parents),substitution=sub,atom=list(a)))
                    if a==goal: return result('PROVED_LOCAL')
            if len(rows)==len(snapshot): return result('NOT_ENTAILED_IN_HORN_MODEL')
    except Exhausted: return result('UNKNOWN_BUDGET')
