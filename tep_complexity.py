"""TEP search for indistinguishable inputs in the deterministic query model."""
import argparse,json
from pathlib import Path
import tep_core
from tep_complexity_verify import verify

def witness(n,queries):
    if type(n) is not int or not 1<=n<=100000: raise ValueError('n outside budget')
    queries=list(queries)
    if any(type(i) is not int or not 0<=i<n for i in queries): raise ValueError('invalid query')
    seen=set(queries)
    if len(seen)==n: return None
    # Repeated queries carry no new information; retain unique indices.
    a=tep_core.resoudre(lambda i:i not in seen,n,limite=min(n,64))
    if a is None: a=next(i for i in range(n) if i not in seen)
    c={'n':n,'queries':sorted(seen),'alternative':a,'scope':'deterministic_bit_query_OR'}
    if not verify(c): raise RuntimeError('invalid witness')
    return c

def run(maximum):
    if not 1<=maximum<=100000: raise ValueError('maximum outside budget')
    results=[]
    for n in range(1,maximum+1):
        c=witness(n,range(n-1))
        results.append({'n':n,'certificate':c,'verified':verify(c)})
    return {'results':results,'integral_proof':False,'scope':'deterministic_bit_query_OR'}

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--maximum',type=int,default=128); p.add_argument('--output',required=True); a=p.parse_args()
    if a.maximum>2000: p.error('batch maximum 2000 (quadratic output)')
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(run(a.maximum),f)
