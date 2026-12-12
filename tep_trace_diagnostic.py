"""Trace réelle des calculs V2.16 et diagnostic des obligations résiduelles."""
import argparse, json, sys, linecache, hashlib
from pathlib import Path
from tep_research_matrix import run, MATRIX
from tep_research_matrix_verify import verify

ROOT = Path(__file__).resolve().parent
MODULES = {'tep_research_matrix.py','tep_elliptic.py','tep_research_matrix_verify.py','tep_core/__init__.py'}

# Ponts mathématiques explicitement spécifiés, non déduits par un noyau de preuve.
BRIDGES = {
 'Riemann': ('h', 'Étendre une exclusion à hauteur bornée à toutes les hauteurs hors de la droite critique.'),
 'P_NP': ('models', 'Passer de cette instance SAT finie à une borne uniforme sur tous les algorithmes ou à un algorithme polynomial général.'),
 'Navier_Stokes': ('rows', 'Contrôler les normes supérieures des solutions générales, uniformément en temps et en troncature.'),
 'Yang_Mills': ('rows', 'Construire la théorie quantique continue et démontrer une borne spectrale physique uniforme strictement positive.'),
 'BSD': ('multiple', 'Certifier le rang exact et l’ordre d’annulation analytique, puis prouver leur égalité générale.'),
 'Hodge': ('rows', 'Construire les cycles algébriques pour les classes rationnelles de type (p,p) sur toute variété projective complexe lisse.'),
 'Poincare': ('facets', 'Passer des subdivisions particulières à une démonstration de reconnaissance de toute 3-variété fermée simplement connexe.')}

def execute(output, denominator=1000):
    output=Path(output)
    output.mkdir(parents=True, exist_ok=False)
    counts={}; seq=0
    with (output/'trace.jsonl').open('x',encoding='utf8') as log:
        def tracer(frame,event,arg):
            nonlocal seq
            try: name=Path(frame.f_code.co_filename).resolve().relative_to(ROOT).as_posix()
            except (ValueError,OSError): return None
            if name not in MODULES: return None
            if event in ('line','return','exception'):
                seq+=1; counts[name]=counts.get(name,0)+1
                vals={}
                for k,v in frame.f_locals.items():
                    if k.startswith('__') or callable(v): continue
                    if isinstance(v,(int,str,bool,list,tuple,dict,set,type(None))):
                        s=repr(v); vals[k]=s if len(s)<=300 else s[:300]+' [tronqué]'
                record={'seq':seq,'module':name,'function':frame.f_code.co_name,'line':frame.f_lineno,'event':event,'source':linecache.getline(frame.f_code.co_filename,frame.f_lineno).strip(),'locals':vals}
                if event=='return': record['return']=repr(arg)[:300]
                if event=='exception': record['exception']=repr(arg)[:300]
                log.write(json.dumps(record,ensure_ascii=False)+'\n')
            return tracer
        previous=sys.gettrace(); sys.settrace(tracer)
        try:
            result=run(denominator); valid=verify(result)
        finally: sys.settrace(previous)
    report={'objective':'7/7','integral_proofs':0,'local_checks_passed':valid,'trace_events':seq,'events_by_module':counts,'trace_sha256':hashlib.sha256((output/'trace.jsonl').read_bytes()).hexdigest(),'diagnostics':{}}
    for problem,(key,bridge) in BRIDGES.items():
        report['diagnostics'][problem]={'observed_result':result['results'][problem][key], 'scope':result['results'][problem]['scope'],'unproved_bridge':bridge,'missing_or_partial_operations':[{'operation':op,'status':status} for op,status,_ in MATRIX[problem] if status!='E'],'status':'NON_CONCLUANT_INTEGRAL','diagnosis_method':'résultat exécuté + obligations mathématiques définies manuellement'}
    for name,obj in [('results.json',result),('diagnostic.json',report)]:
        (output/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf8')
    return report

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',required=True);p.add_argument('--denominator',type=int,default=1000);a=p.parse_args()
    r=execute(a.output,a.denominator); print(json.dumps({k:v for k,v in r.items() if k!='diagnostics'},ensure_ascii=False,indent=2));sys.exit(0 if r['local_checks_passed'] else 1)
