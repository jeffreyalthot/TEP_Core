"""Generate restricted executable extensions from independently validated certificates.
No arbitrary self-modifying code or new axioms are accepted.
"""
import json
from pathlib import Path
from tep_autonomous import models, bound_certificate, digest


def generate(state_path, output):
    state=json.loads(Path(state_path).read_text(encoding='utf8')); out=Path(output); out.mkdir(parents=True,exist_ok=True)
    defs=models(); generated=[]
    for name,cert in state['certificates'].items():
        if name not in defs or not bound_certificate(cert,*defs[name]): raise ValueError('invalid certificate')
        key=digest(cert)
        # Only fixed code template + literal verified data. Never eval input.
        source='from tep_autonomous import models, bound_certificate\n'
        source+=f'PROBLEM = {name!r}\nCERTIFICATE = {cert!r}\n'
        source+='def verified_consequence():\n    if not bound_certificate(CERTIFICATE, *models()[PROBLEM]):\n        raise ValueError("Invalid certificate")\n    return CERTIFICATE["target"]\n'
        compile(source,'<generated>','exec')
        path=out/('lemma_'+key+'.py'); path.write_text(source,encoding='utf8'); generated.append(path.name)
    return generated

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('state');p.add_argument('output');a=p.parse_args(); print(json.dumps(generate(a.state,a.output),indent=2))
