"""Jeffrey Althot — tests de relations représentatives, pas preuves des conjectures."""
import csv, json, pathlib, random
from solveur_algebrique import calculer
ROOT=pathlib.Path(__file__).resolve().parent
CASES=[
('Riemann','symetrie du produit des facteurs','expand',['(x-a)*(x-(1-a))'],['x'],'complex','-a**2 + a + x**2 - x',20),
('Riemann','centre de symetrie','solve',['x=1-x'],['x'],'real','{1/2}',20),
('P vs NP','contrainte booleenne','solve',['x*(x-1)=0'],['x'],'real','{0, 1}',20),
('P vs NP','SAT: XOR de deux bits','exhaustive',['x*(x-1)=0','y*(y-1)=0','x+y=1'],['x','y'],'real','[(1, 0), (0, 1)]',1),
('Navier-Stokes','derivee partielle du champ (y,-x,0)','differentiate',['y'],['x'],'real','0',20),
('Navier-Stokes','pression du vortex stationnaire (rho=1)','differentiate',['(x^2+y^2)/2'],['x'],'real','x',20),
('Yang-Mills','coefficient du commutateur de deux matrices traceless','expand',['a*f+b*(-e)-(e*b+f*(-a))'],['x'],'real','2*a*f - 2*b*e',20),
('Yang-Mills','positivite: somme de carres nulle','exhaustive',['x^2+y^2=0'],['x','y'],'real','[(0, 0)]',2),
('BSD','courbe elliptique y²=x³-x, x=0','solve',['y^2=0'],['y'],'real','{0}',20),
('BSD','points entiers courbe elliptique','exhaustive',['y^2=x^3-x'],['x','y'],'real','[(-1, 0), (0, 0), (1, 0)]',3),
('Hodge','forme de type (1,1): facteur conjugué','expand',['(x+I*y)*(x-I*y)'],['x','y'],'real','x**2 + y**2',20),
('Hodge','relation lineaire de classes formelles','solve',['x+y=3','x-y=1'],['x','y'],'real','{(2, 1)}',20),
('Poincare','sphere S³: section y=z=w=0','solve',['x^2=1'],['x'],'real','{-1, 1}',20),
('Poincare','points entiers de S³','exhaustive',['x^2+y^2+z^2+w^2=1'],['x','y','z','w'],'real','[(0, 0, 0, -1), (0, 0, -1, 0), (0, -1, 0, 0), (-1, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]',1),
]
def main():
    random.seed(2026)
    journal=ROOT/'millenaire.jsonl'
    journal.unlink(missing_ok=True)
    rows=[]
    for problem,label,mode,expr,variables,domain,expected,bound in CASES:
        result=calculer(expr,variables,mode,domain,bound,100000,journal)
        rows.append(dict(passed=result['resultat']==expected, probleme=problem,test=label,mode=mode,expression='; '.join(expr),attendu=expected,**result))
        print(problem,label,result['resultat'])
    with (ROOT/'millenaire.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    assert all(r['passed'] for r in rows), 'Echec de validation'
if __name__=='__main__':main()
