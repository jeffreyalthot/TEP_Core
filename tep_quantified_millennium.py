"""Seven abstract obligation bridges, not formalizations of the full conjectures."""
import argparse,json
from pathlib import Path
from tep_quantified import prove
from tep_quantified_verify import verify
SPECS={
'Riemann':('critical_zero','off_line_excluded','on_line'),
'P_vs_NP':('NP_complete_SAT','polynomial_SAT','P_equals_NP'),
'Navier_Stokes':('admissible_data','global_smooth_solution','existence_regular'),
'Yang_Mills':('axiomatic_theory','positive_gap','existence_and_gap'),
'BSD':('elliptic_curve_Q','rank_identity','BSD_rank'),
'Hodge':('rational_Hodge_class','algebraic_cycle_representation','Hodge_conclusion'),
'Poincare':('closed_simply_connected_3_manifold','homeomorphism_S3','Poincare_conclusion')}
def run():
    out={}
    for name,(a,b,c) in SPECS.items():
        rules=[([[a,'?x'],[b,'?x']],[c,'?x'])]
        facts=[[a,'object']]; goal=[c,'object']
        open_run=prove(facts,rules,goal)
        conditional=prove(facts+[[b,'object']],rules,goal)
        assert open_run['status']=='NOT_ENTAILED_IN_HORN_MODEL'
        assert verify(facts+[[b,'object']],rules,goal,conditional['proof'])
        out[name]=dict(facts=facts,rules=rules,goal=goal,missing_obligation=b,open_run=open_run,conditional=conditional,global_status='NOT_PROVED_BY_TEP')
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True); a=p.parse_args()
    with Path(a.output).open('x',encoding='utf8') as f: json.dump(run(),f,indent=2)
