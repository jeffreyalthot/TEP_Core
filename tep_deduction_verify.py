"""Small natural deduction checker. Terms: strings (?variables or constants), or ('S',term).
Formulas: ('p',name,*terms), ('and',A,B), ('imp',A,B), ('all',var,A),
('ex',var,A), ('false',). Single sort, interpreted as N for induction.
"""
def term(t):
    return isinstance(t,str) and bool(t) or isinstance(t,tuple) and len(t)==2 and t[0]=='S' and term(t[1])
def var(x): return isinstance(x,str) and x.startswith('?') and len(x)>1
def tv(t):
    if isinstance(t,str): return {t} if var(t) else set()
    return tv(t[1])
def valid(f):
    if not isinstance(f,tuple) or not f: return False
    k=f[0]
    if k=='p': return len(f)>=2 and isinstance(f[1],str) and all(term(t) for t in f[2:])
    if k=='false': return len(f)==1
    if k in ('and','imp'): return len(f)==3 and valid(f[1]) and valid(f[2])
    if k in ('all','ex'): return len(f)==3 and var(f[1]) and valid(f[2])
    return False
def free(f):
    k=f[0]
    if k=='p': return set().union(*(tv(t) for t in f[2:]))
    if k=='false': return set()
    if k in ('all','ex'): return free(f[2])-{f[1]}
    return free(f[1])|free(f[2])
def subst(f,x,t):
    def st(u):
        if isinstance(u,str): return t if u==x else u
        return ('S',st(u[1]))
    k=f[0]
    if k=='p': return f[:2]+tuple(st(u) for u in f[2:])
    if k=='false': return f
    if k in ('all','ex'):
        if f[1]==x or x not in free(f[2]): return f
        if f[1] in tv(t): raise ValueError('capture')
        return (k,f[1],subst(f[2],x,t))
    return (k,subst(f[1],x,t),subst(f[2],x,t))
def check(ctx,goal,proof,natural=False):
    """Proof tuples; context is explicitly trusted. No implicit theorem imports."""
    def rec(c,g,p):
        if not valid(g) or not isinstance(p,tuple) or not p: return False
        k=p[0]; cf=set().union(*(free(a) for a in c))
        if k=='hyp' and len(p)==1: return g in c
        if k=='imp_i' and len(p)==2 and g[0]=='imp': return rec(c+(g[1],),g[2],p[1])
        if k=='and_i' and len(p)==3 and g[0]=='and': return rec(c,g[1],p[1]) and rec(c,g[2],p[2])
        if k=='and_e' and len(p)==4:
            a,i,q=p[1:]; return valid(a) and a[0]=='and' and i in (1,2) and a[i]==g and rec(c,a,q)
        if k=='imp_e' and len(p)==4:
            a,q,r=p[1:]; return rec(c,('imp',a,g),q) and rec(c,a,r)
        if k=='all_i' and len(p)==3 and g[0]=='all':
            v,q=p[1:]; return var(v) and v not in cf|free(g) and rec(c,subst(g[2],g[1],v),q)
        if k=='all_e' and len(p)==4:
            a,t,q=p[1:]; return valid(a) and a[0]=='all' and term(t) and subst(a[2],a[1],t)==g and rec(c,a,q)
        if k=='ex_i' and len(p)==3 and g[0]=='ex':
            t,q=p[1:]; return term(t) and rec(c,subst(g[2],g[1],t),q)
        if k=='ex_e' and len(p)==5:
            a,v,q,r=p[1:]; return valid(a) and a[0]=='ex' and var(v) and v not in cf|free(g)|free(a) and rec(c,a,q) and rec(c+(subst(a[2],a[1],v),),g,r)
        if k=='false_e' and len(p)==2: return rec(c,('false',),p[1])
        if k=='raa' and len(p)==2: return rec(c+(('imp',g,('false',)),),('false',),p[1])
        if k=='induction' and len(p)==4 and natural and g[0]=='all':
            v,b,s=p[1:]; x,a=g[1:]; return var(v) and v not in cf|free(g) and rec(c,subst(a,x,'0'),b) and rec(c+(subst(a,x,v),),subst(a,x,('S',v)),s)
        return False
    try: return all(valid(a) for a in ctx) and rec(tuple(ctx),goal,proof)
    except (ValueError,TypeError,IndexError,RecursionError): return False
