"""Conditional logical abstractions; never proofs of the actual conjectures."""
import json
from pathlib import Path
from tep_logic import prove
from tep_logic_verify import verify
# A and B are required obligations, C is a sufficient conclusion in the abstraction.
SPECS={
 'Riemann':('zero in critical strip','exclusion of off-line zeros','zero on critical line'),
 'P_vs_NP':('SAT NP-complete','uniform polynomial-time SAT algorithm','P=NP'),
 'Navier_Stokes':('admissible initial data','global smooth solution under required conditions','existence for these data'),
 'Yang_Mills':('theory satisfying required axioms exists','strictly positive spectral gap established','existence and gap'),
 'BSD':('elliptic curve over Q','rank equality established','BSD rank assertion for this curve'),
 'Hodge':('rational Hodge class','rational algebraic cycle representation established','class is algebraic over Q'),
 'Poincare':('closed simply connected 3-manifold','homeomorphism to S3 constructed','Poincare assertion for this manifold')}

def run():
    report={}
    for name,labels in SPECS.items():
        # Only a conditional bridge is assumed. The hard obligation B is never asserted in the open run.
        premises=[[1],[-1,-2,3]]
        open_run=prove(premises,3)
        conditional=prove(premises+[[2]],3)
        assert verify(premises+[[2]],3,conditional['proof'])
        assert open_run['status']=='NOT_ENTAILED_IN_MODEL'
        report[name]={'atoms':dict(zip(['1','2','3'],labels)), 'premises':premises,'goal':3,'open_run':open_run,'conditional_run':conditional,'countermodel':{'1':True,'2':False,'3':False},'global_status':'NOT_PROVED_BY_TEP'}
    return report
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--output',default='logic_run.json');a=p.parse_args()
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(run(),f,indent=2)
