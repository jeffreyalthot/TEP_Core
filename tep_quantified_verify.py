"""Independent checker for function-free universally quantified Horn rules.
Atoms are lists [predicate, constant or ?variable, ...]. Rules are [body, head].
No equality, negation or implicit axioms. All premises are supplied by caller.
"""
def atom(a, ground=False):
    if not isinstance(a,(tuple,list)) or not a or any(not isinstance(x,str) or not x or x=='?' for x in a) or a[0].startswith('?'):
        raise ValueError('invalid atom')
    if ground and any(x.startswith('?') for x in a[1:]): raise ValueError('not ground')
    return tuple(a)

def variables(a):
    return {x for x in a[1:] if x.startswith('?')}

def verify(facts,rules,goal,certificate):
    try:
        rows=[atom(a,True) for a in facts]; goal=atom(goal,True)
        checked=[]
        for body,head in rules:
            body=[atom(a) for a in body]; head=atom(head)
            vs=set().union(*(variables(a) for a in body))
            if not variables(head)<=vs: return False
            checked.append((body,head,vs))
        for step in certificate:
            i=step['rule']; parents=step['parents']; sub=step['substitution']
            if type(i) is not int or not 0<=i<len(checked): return False
            body,head,vs=checked[i]
            if set(sub)!=vs or any(not isinstance(v,str) or not v or v.startswith('?') for v in sub.values()): return False
            def inst(a): return tuple([a[0]]+[sub.get(v,v) for v in a[1:]])
            if len(parents)!=len(body): return False
            if any(type(j) is not int or not 0<=j<len(rows) for j in parents): return False
            if any(rows[j]!=inst(a) for a,j in zip(body,parents)): return False
            derived=inst(head)
            if atom(step['atom'],True)!=derived: return False
            rows.append(derived)
        return goal in rows
    except (ValueError,TypeError,KeyError,IndexError,AttributeError): return False
