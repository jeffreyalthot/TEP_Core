from pathlib import Path
import json
import sympy as s
from tep_meta import execute_plan, synthesize
from tep_adaptive import logic_search, atom, all_, imp
from tep_representation import discover
from tep_autonomous import atomic
n,m,p=s.symbols('n m p')
fs=[p*p-p,2*m-(1+2*p)*n-p]
# Exact identity for the accelerated step; no parity assumption is inferred.
g=(1-p)*(2*m-n)+p*(2*m-3*n-1)
results={}
for name, target, premises in [('step_identity',g,fs),('one_step_contraction',m-n,fs),('fixed_point_exclusion',s.S(1),fs+[m-n])]:
    xs=(n,m,p)
    rem=str(s.groebner(premises,*xs,domain=s.QQ).reduce(s.expand(target))[1])
    r=execute_plan(xs,premises,target,synthesize(rem,2))
    results[name]=r
    print(name,r['status'],flush=True)
# Quantified objective is opaque to existing logical kernel.
goal=all_('?n',imp(atom('positive_integer_above_one','?n'),('ex','?k',atom('collatz_descent','?n','?k'))))
r=logic_search((),goal,6,500)
results['logic']=r
print('logic',r.get('status'),flush=True)
try: results['representation']=discover(goal)
except ValueError as e: results['representation']={'status':'UNSUPPORTED','reason':str(e)}
results['number']=None
results['integral_proof']=False
atomic(Path('/mnt/data/collatz_native_result.json'),results)
