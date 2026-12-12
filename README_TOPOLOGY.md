# TEP Universal Mathematical Prover 2.10.0
Auteur du projet : Jeffrey Althot — 6 décembre 2026.

Module additionnel sans modification des fichiers de V2.9.0. Les complexes abstraits finis sont construits par fermeture des facettes sous les faces non vides. Les sommets sont des entiers distincts dans chaque facette; l'orientation suit leur ordre croissant. Les matrices de bord utilisent les signes alternés. Le rang sur Q est calculé par élimination rationnelle, avec choix de pivot par TEP Core et balayage déterministe de secours. Les traces de pivots sont conservées. Le vérificateur reconstruit les matrices, contrôle d²=0, recalcule les rangs via SymPy, rejoue les traces et contrôle Euler-Poincaré. Les dimensions de cohomologie sur Q sont égales aux nombres de Betti par dualité des complexes vectoriels finis.

Exécution depuis TEP_Core :
```
python -m pip install -r requirements-algebre.txt
python tep_topology.py --output nouvelle_session.json
python tep_topology.py --facets mes_facettes.json --output personnalise.json
python -m unittest discover -s tests -v
python -m unittest test_prover test_integral test_logic test_quantified test_deduction test_series test_complex test_functional test_nonlinear test_geometry test_topology -v
```
Le fichier personnalisé contient une liste JSON de listes d'entiers, par exemple [[0,1],[1,2],[0,2]]. Les sorties existantes ne sont pas écrasées. Les matrices sont denses et la fermeture des facettes est exponentielle dans leur taille. Aucun calcul de torsion entière, de groupe fondamental, de produit cup, de décomposition de Hodge, de reconnaissance des 3-variétés ou de flot de Ricci n'est fourni. Les nombres de Betti ne caractérisent pas les sphères. Les sept énoncés intégraux restent non démontrés par TEP. Les tests Linux ne constituent pas une validation Windows. Le vérificateur est distinct du générateur, mais dépend de SymPy et de Python.
