"""Synthesize finite relational representations from closed first-order syntax."""
from itertools import product, islice
from tep_autonomous import order
from tep_semantic_verify import evaluate,countermodel
from tep_deduction_verify import valid,free


def signature(f):
    rel=set(); const=set()
    def term(t):
        if isinstance(t,str):
            if not t.startswith('?'): const.add(t)
        else: term(t[1])
    def walk(g):
        if g[0]=='p':
            rel.add((g[1],len(g)-2))
            for t in g[2:]: term(t)
        elif g[0] in ('and','imp'): walk(g[1]); walk(g[2])
        elif g[0] in ('all','ex'): walk(g[2])
    if not valid(f) or free(f): raise ValueError('closed formula required')
    walk(f); return sorted(rel),sorted(const)


def search(f,size,budget,offset=0):
    if min(size,budget)<1 or offset<0: raise ValueError('limits')
    rel,const=signature(f); widths=[size**a for _,a in rel]; width=sum(widths)
    # Keep a per-attempt resource guard; higher levels continue independently.
    if width>100000 or size>1000: return {'status':'RESOURCE_GUARD','size':size,'offset':offset}
    total=(1<<width)*size**(len(const)+size)
    tested=0
    for index in range(offset,min(offset+budget,total)):
        q,bits=divmod(index,1<<width); rr={}; pos=0
        for (name,a),w in zip(rel,widths):
            rr[f'{name}/{a}']=[(bits>>(pos+j))&1 for j in range(w)]; pos+=w
        cc={}; ss=[]
        for name in const: q,v=divmod(q,size); cc[name]=v
        for _ in range(size): q,v=divmod(q,size); ss.append(v)
        m={'size':size,'relations':rr,'constants':cc,'successor':ss}; tested+=1
        if not evaluate(f,m):
            if not countermodel(f,m): raise ValueError('countermodel rejected')
            return {'status':'ABSTRACT_COUNTERMODEL','model':m,'tested':tested,'next_offset':index+1,'size':size}
    return {'status':'ABSTRACT_EXHAUSTED' if offset+tested>=total else 'UNKNOWN','tested':tested,'next_offset':offset+tested,'size':size}
