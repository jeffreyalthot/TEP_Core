# Jeffrey Althot — TEP 3.1.0 — 6 décembre 2026
Référence officielle : https://www.claymath.org/millennium-problems/ et https://www.claymath.org/resource/book-title-the-millennium-prize-problems/
Les formulations ci-dessous sont des descriptions de cibles, non des objets de preuve formels exécutables. Les sept modèles de tep_autonomous.py ne sont pas équivalents aux énoncés officiels. Aucune preuve intégrale ne peut être déclarée par cette version.

| Cible | Énoncé mathématique condensé | Formalisation restante |
|---|---|---|
| Riemann | Pour tout zéro non trivial s de la continuation méromorphe de ζ, Re(s)=1/2. | Analyse complexe, zéros, quantification sur C, théorèmes analytiques. |
| P/NP | Établir P=NP ou P≠NP pour les langages décidés par machines de Turing en temps polynomial déterministe ou non déterministe. | Sémantique des machines, encodage, complexité asymptotique, quantification sur algorithmes. |
| Navier–Stokes | Démontrer une des quatre formulations de Fefferman (existence lisse globale ou rupture admissible, sur R³ ou tore périodique, avec les hypothèses précises de données, force et énergie de l'énoncé officiel). | Espaces de fonctions, EDP, normes, conditions initiales, limites, quantification sur toutes les données admissibles. |
| Yang–Mills | Pour tout groupe de jauge compact simple G, construire une théorie quantique de Yang–Mills non triviale sur R⁴ satisfaisant les axiomes requis et possédant un gap de masse Δ>0. | Théorie quantique axiomatique, construction continue, spectre, positivité uniforme. |
| BSD | Pour toute courbe elliptique E sur Q, ordre d'annulation de L(E,s) en s=1 égal au rang de E(Q). | Groupes de Mordell–Weil, fonctions L, continuation, ordre analytique. |
| Hodge | Pour toute variété projective lisse complexe X et tout p, toute classe rationnelle de type (p,p) est combinaison rationnelle de classes de cycles algébriques de codimension p. | Cohomologie singulière, décomposition de Hodge, application classe de cycle, variétés. |
| Poincaré | Toute 3-variété topologique fermée simplement connexe est homéomorphe à S³. | Variétés, connexité, homéomorphismes, théorèmes géométriques de Perelman ou autre preuve. |

## Exécution
python tep_unbounded.py --output session31 --rounds 35
python tep_extension.py session31/progress.json session31/extensions
python -m unittest test_unbounded test_extension -v
Sans --rounds, aucun plafond de degré n'est imposé. Le moteur s'arrête lorsque les modèles fixes sont certifiés ou hors idéal. Les ressources restent finies. La reprise se fait à la dernière tentative terminée; un seul processus par dossier. L'extension génère des modules de conséquences vérifiées par un gabarit fixe, pas de nouvelles méthodes générales. Ces modules ne sont pas encore réinjectés comme nouvelles règles dans le moteur. Le noyau historique reste inchangé. Les traces sont des événements de recherche, non des traces de toutes les opérations internes.
