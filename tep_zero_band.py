"""Search for rational uniform zero-free heights using original TEP candidates."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import tep_core
from tep_zero_band_verify import verify

def search(denominator):
    if type(denominator) is not int or not 1<=denominator<=100000: raise ValueError('denominator 1..100000')
    size=denominator+1; seen=set(); trace=[]; best=None
    def attempt(i):
        nonlocal best
        if i in seen: return
        seen.add(i); h=Q(i,denominator)
        c=dict(rule='eta_cosine_symmetry_v1',height=str(h),margin=str(Q(1,8)-h*h),scope='0<Re(s)<1')
        ok=verify(c); trace.append([i,ok])
        if ok and (best is None or h>Q(best['height'])): best=c
    for _,i in tep_core.candidats(size,limite=min(size,32)): attempt(i)
    for i in range(size): attempt(i)
    return dict(denominator=denominator,certificate=best,trace=trace,integral_proof=False)

def main():
    p=argparse.ArgumentParser(); p.add_argument('--denominator',type=int,default=1000); p.add_argument('--output',required=True); a=p.parse_args()
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(search(a.denominator),f,indent=2)
if __name__=='__main__': main()
