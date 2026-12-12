"""Independent structural checker for the Boolean circuit compiler."""
from tep_deduction_verify import valid

def verify(formula,rep):
    if not valid(formula): return False
    try:
        nodes=rep['gates']; root=rep['root']; expressions=[]; atoms=set()
        if type(root) is not int or not 0<=root<len(nodes): return False
        for i,g in enumerate(nodes):
            if set(g)!= {'op','inputs','atom'}: return False
            op,a,data=g['op'],g['inputs'],g['atom']
            if not isinstance(a,list) or any(type(j) is not int or not 0<=j<i for j in a): return False
            if op=='p' and not a:
                def freeze(x): return tuple(map(freeze,x)) if isinstance(x,(list,tuple)) else x
                f=('p',*map(freeze,data))
                if not valid(f) or f in atoms: return False
                atoms.add(f)
            elif op=='false' and not a and not data: f=('false',)
            elif op in ('and','imp') and len(a)==2 and not data: f=(op,expressions[a[0]],expressions[a[1]])
            else: return False
            expressions.append(f)
        return expressions[root]==formula
    except (KeyError,TypeError,ValueError,IndexError): return False
