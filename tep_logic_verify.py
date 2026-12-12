"""Independent resolution certificate checker. Literals are nonzero integers."""
def clause(raw):
    if not isinstance(raw,list) or any(type(x) is not int or x==0 for x in raw):
        raise ValueError('invalid clause')
    return frozenset(raw)

def verify(premises, goal, proof):
    """Check entailment of a single literal by refuting its negation."""
    try:
        if type(goal) is not int or not goal: return False
        rows=[clause(c) for c in premises]+[frozenset([-goal])]
        for step in proof:
            a,b,p=step['parents'][0],step['parents'][1],step['pivot']
            if any(type(i) is not int or not 0<=i<len(rows) for i in (a,b)): return False
            if type(p) is not int or p not in rows[a] or -p not in rows[b]: return False
            result=(rows[a]-{p}) | (rows[b]-{-p})
            if result!=clause(step['clause']): return False
            rows.append(result)
        return frozenset() in rows
    except (ValueError,TypeError,KeyError,IndexError): return False
