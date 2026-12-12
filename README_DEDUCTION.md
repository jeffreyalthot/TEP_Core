# TEP Universal Mathematical Prover 2.4.0
Projet : Jeffrey Althot. Extension du 6 décembre 2026.

Conservation intégrale de V2.3.0. Nouveau noyau de déduction naturelle : implications, conjonctions, quantificateurs universels et existentiels, hypothèses locales, ex falso, contradiction classique (vérification) et récurrence (vérification dans le modèle explicite des naturels). Les règles de récurrence ne sont pas autorisées dans un domaine arbitraire. Les prédicats sont abstraits; les noms ne constituent pas une formalisation des objets mathématiques.

Recherche arrière bornée guidée par l'ordre TEP original. Elle n'est ni complète ni garantie de terminer avec une preuve. Le moteur recherche des introductions, certaines éliminations et tente la récurrence; le vérificateur accepte des arbres plus généraux que ceux que la recherche sait générer. Le certificat de récurrence testé a été fourni explicitement. Pas de recherche automatique générale par contradiction dans ce nouveau moteur (le moteur propositionnel historique reste disponible). Pas de reprise persistante des recherches de ce module; les modules historiques de sauvegarde restent présents.

## Reproduction
```
python -m pip install -r requirements-algebre.txt
python -m unittest discover -s tests -v
python -m unittest test_prover test_integral test_logic test_quantified test_deduction -v
python tep_deduction_millennium.py --output nouvelle_session.json
```

Le dernier script teste sept objectifs abstraits sans injecter l'obligation manquante, ainsi que sept tautologies de contrôle. Les tautologies ne constituent pas des progrès mathématiques propres aux conjectures. Aucun des sept énoncés intégraux n'est démontré par TEP. Les résultats historiques restent conservés. Tests réalisés dans l'environnement Linux Python disponible; Windows non testé directement.
