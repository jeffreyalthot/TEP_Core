"""Independent finite-model evaluator. Abstract predicates are NOT mathematical definitions."""
from itertools import product
from tep_deduction_verify import valid, free


def evaluate(formula, model):
    n=model['size']; relations=model['relations']; constants=model['constants']; successor=model['successor']
    if type(n) is not int or n<1 or len(successor)!=n or any(type(x) is not int or not 0<=x<n for x in successor): raise ValueError('domain')
    if any(type(x) is not int or not 0<=x<n for x in constants.values()): raise ValueError('constant')
    def term(t,e):
        if isinstance(t,str): return e[t] if t.startswith('?') else constants[t]
        return successor[term(t[1],e)]
    def ev(f,e):
        k=f[0]
        if k=='false': return False
        if k=='p':
            args=[term(t,e) for t in f[2:]]; key=f'{f[1]}/{len(args)}'; bits=relations[key]
            if len(bits)!=n**len(args) or any(type(b) is not int or b not in (0,1) for b in bits): raise ValueError('relation')
            idx=0
            for a in args: idx=idx*n+a
            return bool(bits[idx])
        if k=='and': return ev(f[1],e) and ev(f[2],e)
        if k=='imp': return not ev(f[1],e) or ev(f[2],e)
        if k in ('all','ex'):
            vals=(ev(f[2],dict(e,**{f[1]:i})) for i in range(n))
            return all(vals) if k=='all' else any(vals)
        raise ValueError('formula')
    if not valid(formula) or free(formula): raise ValueError('closed formula required')
    return ev(formula,{})


def countermodel(formula, model):
    try: return evaluate(formula,model) is False
    except (ValueError,KeyError,TypeError,IndexError,RecursionError): return False
