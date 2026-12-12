# TEP Universal Mathematical Prover 2.3.0 — Jeffrey Althot
Extension additive de 2.2.0. Logique du premier ordre : fragment Horn sans fonctions, avec variables universellement quantifiées dans les règles, instanciation et chaînage avant. Un témoin concret peut établir une existence dans le modèle, mais aucun quantificateur existentiel général n'est implémenté. Pas de négation, égalité logique, induction générale ni quantification imbriquée. Les résultats ne constituent pas des preuves des énoncés du millénaire.

TEP Core sélectionne le premier candidat, puis les autres sont examinés sans répétition dans chaque parcours. La recherche est bornée par le nombre de tentatives de correspondance. Un échec par budget signifie UNKNOWN_BUDGET. Un point fixe signifie NOT_ENTAILED_IN_HORN_MODEL, uniquement relativement au modèle fourni. Le vérificateur indépendant contrôle les substitutions et les références des prémisses, sans appeler le générateur. Il vérifie la conséquence logique, pas la vérité des prémisses.

```cmd
python -m pip install -r requirements-algebre.txt
python tep_quantified_millennium.py --output nouvelle_session.json
python -m unittest discover -s tests -v
python -m unittest test_prover test_integral test_logic test_quantified -v
```

Les sept modèles contiennent une implication conditionnelle abstraite et une obligation difficile non fournie. Les tests conditionnels ajoutent explicitement cette obligation comme hypothèse : ils ne la démontrent pas. Tous les statuts globaux restent NOT_PROVED_BY_TEP. Pas de reprise de recherche logique dans cette version. Les modules et résultats historiques sont conservés sans changement.
