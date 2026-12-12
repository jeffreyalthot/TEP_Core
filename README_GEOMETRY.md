# TEP 2.9.0 — Géométrie algébrique et arithmétique
Auteur du projet : Jeffrey Althot. Date : 2026-12-06.

Les fichiers V2.8.0 sont préservés à l'identique. Python 3.11+, SymPy selon requirements-algebre.txt.

`tep_elliptic.py` implémente la loi de groupe affine des courbes non singulières y²=x³+ax+b sur Q et F_p (p premier >3), le point à l'infini étant None. L'ordre des x pour le comptage est choisi par TEP original puis complété exhaustivement. Le comptage utilise le critère d'Euler. `tep_elliptic_verify.py` vérifie indépendamment par énumération des carrés, y compris la borne de Hasse. La réduction d'une courbe rationnelle exige des dénominateurs inversibles et une bonne réduction.

Exemple : `Curve(-2,0).mul(2,(2,2))` donne (9/4,-21/8). `Curve(-1,0,5).count()` compte 8 points, point à l'infini inclus. Pour bonne réduction, a_p=p+1-N et le facteur eulérien local est (1-a_p*T+p*T²)^(-1). Aucun rang général ni ordre d'annulation analytique n'est démontré. La loi de groupe est implémentée, pas formalisée dans un noyau logique complet.

`tep_geometry.py` calcule une base de Gröbner sur Q et recherche un certificat polynomial avec TEP existant pour les appartenances. Le vérificateur historique contrôle l'identité exacte; le certificat doit être associé aux prémisses et à la cible attendues. Les non-appartenances reposent sur SymPy, sans certificat indépendant. Les opérations ne calculent pas de classes de Hodge générales. Un certificat d'idéal n'est pas une preuve de Hodge.

`geometry_run.json` contient les neuf comptages validés et un certificat d'idéal. Les 105 tests cumulés (dont 12 nouveaux) sont consignés dans tests_cumulative_v29.log. Pas de validation directe Windows. Les sept énoncés intégraux restent non démontrés par TEP.

Tests :
```
python -m unittest discover -s tests -v
python -m unittest test_prover test_integral test_logic test_quantified test_deduction test_series test_complex test_functional test_nonlinear test_geometry -v
```
