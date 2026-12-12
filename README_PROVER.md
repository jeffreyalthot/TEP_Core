# TEP Universal Mathematical Prover 2.0.0 — Jeffrey Althot

Prototype de recherche de conséquences polynomiales sur Q. Les sept problèmes sont représentés par des modèles locaux, pas par leur formalisation intégrale. Le code historique 1.0.1 est conservé. Les certificats démontrent une implication conditionnelle g = somme(m_i f_i) et rien de plus. Le vérificateur Fraction est indépendant de SymPy, mais il ne valide pas le choix des prémisses ni les énoncés du Clay. La découverte utilise la forme échelonnée réduite de l'espace de multiples de prémisses. Les candidats sont ordonnés par TEP puis complétés sans répétition. Les traces ne contiennent pas toutes les opérations internes de SymPy. Les degrés 0 à 3 sont accessibles via tep_explorer; aucune exhaustivité sur les preuves générales. Le plafond de trois lemmes par étage est un choix de prototype. Les certificats stockés peuvent être revérifiés; la reprise suppose des checkpoints locaux non altérés.

## Windows / Python 3.11+
```
python -m pip install -r requirements-algebre.txt
python -m unittest discover -s tests -v
python -m unittest test_prover -v
python tep_explorer.py --degree 2 --output nouvelle_exploration
python tep_explorer.py --degree 3 --output nouvelle_exploration
```
Les JSON dans exploration sont les résultats effectifs. Pour une nouvelle recherche, choisir un autre dossier. Le contre-modèle x=1/4,y=3/4 réfute uniquement l'implication de la symétrie abstraite vers x=1/2, et non Riemann. Le fichier proof_run.json et les modules tep_millennium.py/tep_proof.py restent des prototypes locaux; la prémisse x=y de l'ancien exemple Riemann suppose le point crucial, et ne doit pas être interprétée comme un progrès sur l'hypothèse. Le moteur principal de cette version est tep_explorer.py.

## Limites
Pas de noyau logique général, de quantificateurs, d'induction générale, de théorie des fonctions analytiques, de complexité, d'EDP, de théorie quantique constructive, de fonctions L, de cohomologie ou de flot de Ricci formalisés. Aucun des sept énoncés n'est démontré par ce code. Poincaré est un théorème connu; sa preuve n'est pas reproduite ici.
