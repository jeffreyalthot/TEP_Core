"""Exact associative-word expansion, independent of SymPy and matrix dimension."""
from collections import Counter

def add(*args):
    result=Counter()
    for a in args: result.update(a)
    return {k:v for k,v in result.items() if v}

def mul(a,b):
    out=Counter()
    for u,x in a.items():
        for v,y in b.items(): out[u+v]+=x*y
    return {k:v for k,v in out.items() if v}

def comm(a,b):
    return add(mul(a,b),{k:-v for k,v in mul(b,a).items()})

def jacobi():
    a,b,c=({(i,):1} for i in 'ABC')
    terms=[comm(a,comm(b,c)),comm(b,comm(c,a)),comm(c,comm(a,b))]
    return {'expansions':[{''.join(k):v for k,v in term.items()} for term in terms], 'remainder':{''.join(k):v for k,v in add(*terms).items()}}

if __name__=='__main__':
    import json
    result=jacobi(); print(json.dumps(result,indent=2)); assert not result['remainder']
