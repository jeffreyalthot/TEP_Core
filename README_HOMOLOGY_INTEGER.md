# TEP Universal Mathematical Prover 2.11.0
Auteur du projet : Jeffrey Althot. Date : 2026-12-06.

## Homologie entière et groupe fondamental
Pour un complexe simplicial fini, les matrices de bord sont entières. Le certificat fournit U, V unimodulaires et D diagonale de Smith, tels que U A V = D. Les rangs déterminent les parties libres de H_k; les facteurs invariants non unitaires de la matrice de bord suivante donnent la torsion de H_k, car ker(d_k) est un sous-module saturé de C_k. Le vérificateur reconstruit les matrices, vérifie d²=0, les déterminants, la divisibilité et les identités matricielles. Il utilise SymPy mais ne lance pas la décomposition de Smith.

Une forêt maximale du 1-squelette fournit une présentation du groupe fondamental par les arêtes hors forêt et les relations triangulaires. Pour un complexe connexe, chaque relation réduite de longueur un autorise la suppression de son générateur. TEP Core choisit l'ordre des suppressions; le vérificateur rejoue les opérations. Si tous les générateurs disparaissent, la trivialité est certifiée. Sinon UNKNOWN ne signifie pas non-trivialité. Pour les complexes non connexes, aucun certificat global de simple connexité n'est émis.

## Reproduction
Depuis TEP_Core, Python 3.11+ avec SymPy 1.14.0 :
```
python -m pip install -r requirements-algebre.txt
python tep_homology_integer.py --output nouvelle_session.json
python -m unittest test_homology_integer -v
```
Option --facets fichier.json : liste de facettes (listes de sommets entiers distincts). Le calcul est fini, sans garantie de reconnaissance générale. Le vérificateur ne prouve pas qu'un complexe arbitraire est une variété fermée. Les certificats ne constituent pas une preuve de Poincaré ou de Hodge. Les tests ont été exécutés sous Linux, pas sous Windows.

## Objectif final inchangé : 7/7
Riemann, P contre NP, Navier–Stokes, Yang–Mills, Birch et Swinnerton-Dyer, Hodge, Poincaré : aucun énoncé intégral n'a été démontré par TEP à ce stade. Poincaré est déjà résolu dans la littérature, mais sa preuve intégrale n'est pas reconstruite par TEP. Les validations numériques et locales sont conservées séparément. Une démonstration intégrale requiert une chaîne vérifiable reliant les hypothèses officielles à la conclusion, sans admettre le résultat recherché.
