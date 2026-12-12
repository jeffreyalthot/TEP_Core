"""Regression probes for seven abstract obligations, never full formal statements."""
import argparse,json
from pathlib import Path
from tep_quantified_millennium import SPECS
from tep_deduction import prove
from tep_deduction_verify import check

def run():
    out={}
    for name,(a,b,c) in SPECS.items():
        A=('p',a,'?x'); B=('p',b,'?x'); C=('p',c,'?x')
        # An abstract bridge is not a theorem about the original problem.
        goal=('all','?x',('imp',A,C))
        bridge=('all','?x',('imp',A,('imp',B,C)))
        result=prove([bridge],goal,depth=5,budget=1000)
        # Prove only the tautological conditional, independently of the bridge.
        conditional=('all','?x',('imp',('and',A,B),('and',A,B)))
        local=prove([],conditional)
        if result['proof'] is not None or not check([],conditional,local['proof']):
            raise RuntimeError('unexpected regression result')
        out[name]={'abstract_goal':goal,'unproved_bridge':bridge,'search':result,'local_goal':conditional,'local':local,'global_status':'NOT_PROVED_BY_TEP','scope':'Abstract logical regression only; no formalization of official theorem.'}
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--output',required=True); a=p.parse_args()
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(run(),f,indent=2)
