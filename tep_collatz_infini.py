"""Extension Collatz de TEP 4.2.0 : recherche de cycles, pas preuve universelle."""
import argparse
import json
from pathlib import Path
import sympy as s
from tep_autonomous import atomic
from tep_meta import execute_plan, synthesize
from tep_meta_verify import polynomial


def coefficients(k, mask):
    A, B = 1, 0
    for j in range(k):
        p = (mask >> j) & 1
        A, B = (1 + 2*p)*A, (1 + 2*p)*B + p*(1 << j)
    return A, B


def verifier_cycle(n, k, mask):
    x = n
    for j in range(k):
        if x <= 1 or x % 2 != ((mask >> j) & 1):
            return False
        x = (3*x+1)//2 if x % 2 else x//2
    return x == n


def certificat(k, A, B, p):
    n, x, y = s.symbols('n x y')
    c = 1+2*p
    fs = [(1 << k)*x-A*n-B, 2*y-c*x-p]
    g = (1 << (k+1))*y-c*A*n-c*B-p*(1 << k)
    xs = (n, x, y)
    result = execute_plan(xs, fs, g, synthesize('0', 0))
    if not result.get('certificate') or not polynomial(result, xs, fs, g):
        raise RuntimeError('Certificat TEP non valide')
    return result


def run(args):
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    path = out/'progress.json'
    state = json.loads(path.read_text()) if path.exists() else {
        'k': 1, 'mask': 0, 'tested': 0, 'number': None,
        'status': 'UNKNOWN', 'certificate': None}
    if state['number'] is not None:
        if not verifier_cycle(state['number'], state['k'], state['mask']):
            raise ValueError('Cycle sauvegarde invalide')
        return state
    done = 0
    with (out/'events.jsonl').open('a', encoding='utf-8', buffering=1) as log:
        while args.steps is None or done < args.steps:
            k, mask = state['k'], state['mask']
            A, B = coefficients(k, mask)
            # TEP certifie la derniere composition affine exacte.
            a, b = coefficients(k-1, mask)
            cert = certificat(k-1, a, b, (mask >> (k-1)) & 1)
            D = (1 << k)-A
            n = B//D if D > 0 and B % D == 0 else None
            found = n is not None and n > 1 and verifier_cycle(n,k,mask)
            event = dict(k=k, mask=mask, A=A, B=B, D=D,
                         candidate=n, counterexample=found, certificate=cert)
            log.write(json.dumps(event)+'\n')
            if not args.quiet:
                print(json.dumps(event), flush=True)
            state['tested'] += 1
            done += 1
            if found:
                state.update(number=n, status='REFUTED', certificate=cert)
                atomic(path,state)
                return state
            state['mask'] += 1
            if state['mask'] == 1 << k:
                state.update(k=k+1, mask=0)
            atomic(path,state)
    return state


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', default='collatz_recherche')
    parser.add_argument('--steps', type=int, default=None)
    parser.add_argument('--quiet', action='store_true')
    args = parser.parse_args()
    if args.steps is not None and args.steps < 1:
        parser.error('--steps doit etre positif')
    try:
        print(json.dumps(run(args), indent=2), flush=True)
    except KeyboardInterrupt:
        print('Interruption : reprendre avec le meme --output.')
