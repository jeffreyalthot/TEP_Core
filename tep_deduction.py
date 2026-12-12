"""Bounded backward search, TEP orders candidates; checker validates output."""
from tep_deduction_verify import check,free,subst,valid
from tep_quantified import ordered

def prove(context,goal,depth=8,budget=10000,natural=False,witnesses=('0',)):
    context=tuple(context)
    if not valid(goal) or not all(valid(a) for a in context): raise ValueError('formula')
    attempts=0
    def search(c,g,d,trail):
        nonlocal attempts
        if attempts>=budget or d<0 or (c,g) in trail: return None
        attempts+=1
        if g in c: return ('hyp',)
        if not d: return None
        trail=trail|{(c,g)}
        used=free(g)|set().union(*(free(a) for a in c)); i=0
        while '?e'+str(i) in used: i+=1
        v='?e'+str(i)
        def sub(c1,g1): return search(c1,g1,d-1,trail)
        candidates=[]
        if g[0]=='imp': candidates.append(('imp_i',[(c+(g[1],),g[2])],()))
        if g[0]=='and': candidates.append(('and_i',[(c,g[1]),(c,g[2])],()))
        if g[0]=='all':
            candidates.append(('all_i',[(c,subst(g[2],g[1],v))],(v,)))
            if natural: candidates.append(('induction',[(c,subst(g[2],g[1],'0')),(c+(subst(g[2],g[1],v),),subst(g[2],g[1],('S',v)))],(v,)))
        if g[0]=='ex':
            for t in dict.fromkeys((*witnesses,*sorted(used))):
                try: candidates.append(('ex_i',[(c,subst(g[2],g[1],t))],(t,)))
                except ValueError: pass
        for a in c:
            if a[0]=='imp' and a[2]==g: candidates.append(('imp_e',[(c,a),(c,a[1])],(a[1],)))
            if a[0]=='and':
                for i in (1,2):
                    if a[i]==g: candidates.append(('and_e',[(c,a)],(a,i)))
            if a[0]=='all':
                for t in dict.fromkeys((*witnesses,*sorted(used),v,('S',v))):
                    try:
                        if subst(a[2],a[1],t)==g: candidates.append(('all_e',[(c,a)],(a,t)))
                    except ValueError: pass
            if a[0]=='ex':
                candidates.append(('ex_e',[(c,a),(c+(subst(a[2],a[1],v),),g)],(a,v)))
        if ('false',) in c: candidates.append(('false_e',[(c,('false',))],()))
        for j in ordered(len(candidates)):
            k,goals,args=candidates[j]; ps=[]
            for cc,gg in goals:
                p=sub(cc,gg)
                if p is None: break
                ps.append(p)
            else: return (k,*args,*ps)
        return None
    try: p=search(context,goal,depth,set())
    except ValueError: p=None
    if p is not None and not check(context,goal,p,natural): raise RuntimeError('invalid proof')
    return dict(status='PROVED_CONDITIONAL' if p is not None else 'UNKNOWN',attempts=attempts,proof=p)
