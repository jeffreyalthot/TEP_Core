"""TEP-guided finite propositional resolution, with exhaustive fallback."""
from tep_core import candidats
from tep_logic_verify import verify,clause

def prove(premises,goal,budget=10000):
    if type(goal) is not int or not goal or budget<0: raise ValueError('invalid goal/budget')
    rows=[clause(c) for c in premises]+[frozenset([-goal])]
    seen=set(rows); proof=[]; attempts=0
    if frozenset() in seen: return {'status':'PROVED_LOCAL','proof':proof,'attempts':0}
    i=0
    while i<len(rows):
        # TEP chooses a first partner; exhaustive ordering covers remaining partners.
        order=list(range(i)); first=next(candidats(i,1))[1] if i else None
        if first is not None: order.remove(first); order.insert(0,first)
        for j in order:
            for p in sorted(rows[i]):
                if -p not in rows[j]: continue
                if attempts>=budget: return {'status':'UNKNOWN_BUDGET','proof':proof,'attempts':attempts}
                attempts+=1; r=(rows[i]-{p}) | (rows[j]-{-p})
                if r in seen or any(-v in r for v in r): continue
                proof.append({'parents':[i,j],'pivot':p,'clause':sorted(r)})
                rows.append(r); seen.add(r)
                if not r:
                    if not verify(premises,goal,proof): raise RuntimeError('certificate rejected')
                    return {'status':'PROVED_LOCAL','proof':proof,'attempts':attempts}
        i+=1
    return {'status':'NOT_ENTAILED_IN_MODEL','proof':proof,'attempts':attempts}
