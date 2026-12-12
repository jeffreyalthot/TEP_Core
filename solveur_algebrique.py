"""Extension algébrique TEP Core 1.0.0 — Jeffrey Althot.
Entrées textuelles limitées à une grammaire arithmétique, sans eval.
"""
import argparse
import ast
import json
import operator
import time
import sympy as s
import tep_core as tep

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Pow: operator.pow}
FUNCS = {'sqrt': s.sqrt, 'abs': s.Abs, 'sin': s.sin, 'cos': s.cos,
         'exp': s.exp, 'log': s.log}


def lire(texte, symboles):
    """Retourne l’expression et les restrictions explicites de dénominateurs."""
    if len(texte) > 4096:
        raise ValueError('Expression trop longue')
    restrictions = []
    def visit(n):
        if isinstance(n, ast.Constant) and type(n.value) in (int, float):
            return s.Rational(str(n.value))
        if isinstance(n, ast.Name):
            if n.id in ('pi', 'E', 'I'):
                return {'pi': s.pi, 'E': s.E, 'I': s.I}[n.id]
            return symboles.setdefault(n.id, s.Symbol(n.id))
        if isinstance(n, ast.UnaryOp) and type(n.op) in (ast.UAdd, ast.USub):
            v = visit(n.operand)
            return v if isinstance(n.op, ast.UAdd) else -v
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            a, b = visit(n.left), visit(n.right)
            if isinstance(n.op, ast.Div):
                restrictions.append(s.Ne(b, 0))
            if isinstance(n.op, ast.Pow):
                if b.is_number and abs(b) > 1000:
                    raise ValueError('Exposant trop grand')
                if b.is_negative:
                    restrictions.append(s.Ne(a, 0))
            return OPS[type(n.op)](a, b)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUNCS and len(n.args) == 1 and not n.keywords:
            return FUNCS[n.func.id](visit(n.args[0]))
        raise ValueError('Syntaxe non autorisée')
    return visit(ast.parse(texte.strip().replace('^', '**'), mode='eval').body), restrictions


def relations(textes, symboles):
    eqs, conditions = [], []
    for texte in textes:
        morceaux = texte.split('=')
        if len(morceaux) > 2:
            raise ValueError('Une égalité par expression')
        a, r = lire(morceaux[0], symboles)
        b, q = lire(morceaux[1], symboles) if len(morceaux) == 2 else (s.S.Zero, [])
        eqs.append(a-b)
        conditions.extend(r+q)
    return eqs, conditions


def calculer(textes, variables=('x',), mode='solve', domaine='real', borne=20, limite=100000, journal=None):
    debut = time.perf_counter()
    syms = {v: s.Symbol(v, real=True) if domaine == 'real' else s.Symbol(v) for v in variables}
    xs = [syms[v] for v in variables]
    def log(**data):
        if journal:
            with open(journal, 'a', encoding='utf-8') as f:
                f.write(json.dumps(data, ensure_ascii=False, default=str)+'\n')
    log(event='debut', mode=mode, expressions=textes, variables=variables, domaine=domaine)
    if mode in ('simplify','expand','factor','cancel','differentiate','integrate'):
        if len(textes) != 1:
            raise ValueError('Une expression requise')
        e, restrictions = lire(textes[0], syms)
        fn = {'simplify': s.simplify, 'expand': s.expand, 'factor': s.factor,
              'cancel': s.cancel, 'differentiate': lambda a:s.diff(a,xs[0]),
              'integrate': lambda a:s.integrate(a,xs[0])}[mode]
        resultat = fn(e)
        statut = 'RESULTAT_SYMBOLIQUE'
        evaluations = 0
    else:
        eqs, restrictions = relations(textes, syms)
        evaluations = 0
        def valide(vals):
            sub = dict(zip(xs, vals))
            return all(s.simplify(e.subs(sub)) == 0 for e in eqs) and all(s.simplify(r.subs(sub)) == s.true for r in restrictions)
        if mode in ('tep','exhaustive'):
            if borne < 0 or limite < 1:
                raise ValueError('Borne ou limite invalide')
            base = 2*borne+1
            total = base**len(xs)
            def decode(i):
                vals = []
                for _ in xs:
                    i, digit = divmod(i, base)
                    vals.append(s.Integer(digit-borne))
                return tuple(vals)
            def pred(i):
                nonlocal evaluations
                evaluations += 1
                vals = decode(i)
                ok = valide(vals)
                log(event='candidat', index=i, valeurs=vals, valide=ok)
                return ok
            if mode == 'tep':
                i = tep.resoudre(pred, total, limite)
                resultat = [] if i is None else [decode(i)]
                statut = 'INDETERMINE' if i is None else 'SOLUTION_VERIFIEE'
            else:
                resultat = [decode(i) for i in range(min(total, limite)) if pred(i)]
                statut = 'EXHAUSTIF_SUR_BORNE' if total <= limite else 'RECHERCHE_PARTIELLE'
        elif mode == 'solve':
            D = s.S.Reals if domaine == 'real' else s.S.Complexes
            if len(xs)==1 and len(eqs)==1:
                resultat = s.solveset(eqs[0], xs[0], domain=D)
                for r in restrictions:
                    if r == s.false:
                        resultat = s.S.EmptySet
                    elif r != s.true:
                        resultat = s.Intersection(resultat, s.ConditionSet(xs[0], r, D))
                statut = 'ENSEMBLE_SYMBOLIQUE' if not resultat.has(s.ConditionSet) else 'INDETERMINE_OU_CONDITIONNEL'
            else:
                brut = s.nonlinsolve(eqs, xs)
                if isinstance(brut, s.FiniteSet):
                    resultat = brut
                    if all(all(not v.free_symbols and not isinstance(v,s.Set) for v in t) for t in brut):
                        resultat = s.FiniteSet(*(t for t in brut if valide(t) and (domaine!='real' or all(v.is_real is True for v in t))))
                    statut = 'SYSTEME_SYMBOLIQUE_CONDITIONS_A_VERIFIER'
                else:
                    resultat, statut = brut, 'INDETERMINE_OU_CONDITIONNEL'
        else:
            raise ValueError('Mode inconnu')
    rapport = dict(statut=statut, resultat=str(resultat), restrictions=list(map(str,restrictions)), evaluations=evaluations, secondes=time.perf_counter()-debut)
    log(event='fin', **rapport)
    return rapport


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('expressions', nargs='+')
    p.add_argument('--variables', nargs='+', default=['x'])
    p.add_argument('--mode', choices=['solve','tep','exhaustive','simplify','expand','factor','cancel','differentiate','integrate'], default='solve')
    p.add_argument('--domaine', choices=['real','complex'], default='real')
    p.add_argument('--borne', type=int, default=20)
    p.add_argument('--limite', type=int, default=100000)
    p.add_argument('--journal')
    a=p.parse_args()
    print(json.dumps(calculer(a.expressions,a.variables,a.mode,a.domaine,a.borne,a.limite,a.journal),ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
