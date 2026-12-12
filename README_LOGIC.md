# TEP Universal Mathematical Prover 2.2.0
Projet de Jeffrey Althot. Extension de la version 2.1.0, sans modification des fichiers précédents.

Python 3.11+, CPU. Installer requirements-algebre.txt. Exécuter :

    python tep_logic_millennium.py --output nouvelle_session.json
    python -m unittest discover -s tests -v
    python -m unittest test_prover test_integral test_logic -v

Le moteur TEP original choisit le premier partenaire de résolution; les autres sont parcourus exhaustivement. La résolution propositionnelle ajoute des clauses dérivées, sans doublon, jusqu'à contradiction, saturation ou budget. Le vérificateur indépendant contrôle les indices, le pivot, la clause résultante et la présence de la clause vide. Une preuve est relative aux prémisses. Une saturation concerne uniquement le modèle propositionnel fini. Les sept abstractions sont des illustrations conditionnelles; leurs atomes ne formalisent pas les théories mathématiques sous-jacentes. Les obligations difficiles ne sont jamais présumées vraies dans les recherches ouvertes. Les preuves conditionnelles supposent explicitement ces obligations; elles n'apportent pas de preuve nouvelle des conjectures. Aucun des sept énoncés intégraux n'est démontré par cette extension. Poincaré reste un théorème établi indépendamment de TEP. Les sorties sont des certificats réutilisables, pas des checkpoints de la recherche logique; la reprise historique des recherches polynomiales reste disponible. La logique du premier ordre, les quantificateurs, la récurrence et les théories spécialisées restent à intégrer.
