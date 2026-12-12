"""TEP search of certified zero-free rectangles in the critical strip."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import tep_core
from tep_complex_verify import D,enclose,verify

def certificate(region,n):
    r=enclose(region,n)
    return dict(rule='eta_paired_v1',region=region,pairs=n,eta_box=[[str(Q(x,D)) for x in v] for v in r],zero_free=any(lo>0 or hi<0 for lo,hi in r))

def search(region,maximum=128):
    if not 1<=maximum<=2048: raise ValueError('maximum 1..2048')
    ns=sorted(set([min(2**k,maximum) for k in range(12)] + [maximum])); seen=set(); trace=[]
    indices=[i for _,i in tep_core.candidats(len(ns),limite=min(4,len(ns)))] + list(range(len(ns)))
    for i in indices:
        if i in seen: continue
        seen.add(i); c=certificate(region,ns[i]); trace.append(c)
        if c['zero_free']:
            if not verify(c): raise RuntimeError('invalid certificate')
            return dict(status='ZERO_FREE_RECTANGLE',certificate=c,trace=trace)
    return dict(status='INCONCLUSIVE',certificate=None,trace=trace)

def main():
    p=argparse.ArgumentParser(); p.add_argument('--region',nargs=4); p.add_argument('--maximum',type=int,default=128); p.add_argument('--output',required=True); a=p.parse_args()
    regions=[a.region] if a.region else [['3/4','751/1000','0','1/1000'],['1/4','251/1000','0','1/1000'],['3/5','601/1000','1','1001/1000'],['49/100','51/100','14','15']]
    data=[dict(region=r,**search(r,a.maximum)) for r in regions]
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(data,f,indent=2)
if __name__=='__main__': main()
