# TEP Universal Mathematical Prover 2.1.0
Projet : Jeffrey Althot. Date : 2026-12-06.

Extension additive de 2.0.0. Les sept objectifs globaux sont consignés dans tep_integral.py, avec leurs dépendances non résolues. Les formulations sont des résumés, pas une formalisation logique complète. Référence officielle : https://www.claymath.org/millennium-problems/

## Reproduction
Python 3.11+ ; CPU uniquement. Depuis TEP_Core :

    python -m pip install -r requirements-algebre.txt
    python tep_integral.py --degree 2 --output nouvelle_exploration
    python tep_integral.py --degree 2 --output nouvelle_exploration
    python tep_jacobi.py
    python -m unittest discover -s tests -v
    python -m unittest test_prover test_integral -v

Les résultats fournis sont dans integral_run/ et jacobi_certificate.json. Le vérificateur exact lie le certificat aux variables, prémisses et cible attendues, puis vérifie l'identité via Fraction. Pour Yang-Mills, la cible polynomiale est déjà nulle par développement SymPy ; le module séparé tep_jacobi.py vérifie indépendamment l'identité de Jacobi en développant des mots non commutatifs. Il ne s'agit pas d'une preuve de gap spectral.

Le doublement BSD est une conséquence algébrique des quatre prémisses indiquées, avec y != 0 pour interpréter la pente. Le rang et la fonction L ne sont pas calculés. Les six autres certificats locaux ne sont pas les énoncés intégraux. Aucun objectif global n'est déclaré prouvé. Les tests numériques historiques sont inchangés. Les nouveaux tests ne constituent pas une validation indépendante par une personne extérieure. Le degré est plafonné à 2 pour maîtriser les ressources ; la recherche n'est pas exhaustive sur les preuves possibles. Le moteur logique formel complet n'est pas implémenté. La reprise vérifie l'empreinte de la spécification et les certificats existants ; elle ne constitue pas une protection contre toutes les modifications d'un fichier d'état. Ne pas exécuter deux processus sur le même dossier.
