"""Automatic algebraic compilation of quantifier-free propositional formulas.
Atoms remain opaque truth values, never mathematical axioms. Quantifiers are
not replaced by finite samples. Exact gate constraints over Q encode Boolean
semantics bijectively; a separately implemented verifier checks the compilation.
"""
import json
from tep_autonomous import order

def compile_formula(formula):
    gates=[]; memo={}
    def visit(f):
        if f in memo: return memo[f]
        k=f[0]
        if k=='p': inputs=[]; data=list(f[1:])
        elif k=='false': inputs=[]; data=[]
        elif k in ('and','imp'):
            children=[None,None]
            for i in order(2): children[i]=visit(f[i+1])
            inputs=children; data=[]
        else: raise ValueError('UNSUPPORTED_QUANTIFIER_OR_OPERATOR')
        j=len(gates); gates.append({'op':k,'inputs':inputs,'atom':data}); memo[f]=j
        return j
    root=visit(formula)
    return {'gates':gates,'root':root}

def equations(rep):
    import sympy as s
    xs=s.symbols('v0:'+str(len(rep['gates']))); eq=[]
    for x,g in zip(xs,rep['gates']):
        k=g['op']; a=g['inputs']
        if k=='p': eq.append(x*x-x)
        elif k=='false': eq.append(x)
        elif k=='and': eq.append(x-xs[a[0]]*xs[a[1]])
        elif k=='imp': eq.append(x-1+xs[a[0]]-xs[a[0]]*xs[a[1]])
    return xs,eq,xs[rep['root']]-1

def discover(formula):
    from tep_representation_verify import verify
    rep=compile_formula(formula)
    if not verify(formula,rep): raise ValueError('representation rejected')
    xs,fs,g=equations(rep)
    return {'representation':rep,'variables':list(map(str,xs)), 'equations':list(map(str,fs)), 'target':str(g),'scope':'PROPOSITIONAL_ABSTRACTION_ONLY'}
