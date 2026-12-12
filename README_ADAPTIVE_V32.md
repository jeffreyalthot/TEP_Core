# TEP Autonomous Mathematical Prover 3.2.0
Auteur du projet : Jeffrey Althot. Objectif de recherche : 7/7, sans exception.

Le nouveau moteur tep_adaptive.py alterne la recherche polynomiale locale, la recherche logique bornée, la recherche de contre-modèles locaux, la création de lemmes logiques, et la compilation algébrique de résidus propositionnels. Il sauvegarde chaque étape achevée et recharge les certificats contrôlés. Les extensions Python sont générées par gabarit, pas par invention de code général. Les lemmes logiques fermés sont réutilisés en mémoire après vérification. Aucun résultat local ne clôt un problème du millénaire.

## Commandes (Python 3.11, CPU)
python -m pip install -r requirements-algebre.txt
python tep_adaptive.py --output recherche --rounds 5 --budget 100
python tep_adaptive.py --output recherche --continuous --budget 1000
python -m unittest discover -s tests -v
python -m unittest discover -s . -p "test_*.py" -v

Ctrl+C interrompt la recherche ; la dernière étape complète est sauvegardée. Reprendre avec le même dossier. Ne pas lancer deux processus sur le même dossier. Le budget limite les recherches locales, pas la durée totale ni toutes les allocations. Une exécution continue n'offre pas une garantie de progression ou de terminaison.

## Représentations algébriques
Le compilateur tep_representation.py construit un circuit de portes à partir d'une formule propositionnelle structurée, sans équation dédiée fournie. Chaque atome possède une variable rationnelle contrainte par v²-v=0 ; faux donne v=0 ; ET donne v=ab ; implication donne v=1-a+ab. L'objectif est v_racine-1=0. Les équations sont produites automatiquement. Pour chaque valuation booléenne, les contraintes déterminent les valeurs des portes dans l'ordre topologique. Réciproquement, chaque solution rationnelle des contraintes est une valuation cohérente du circuit. Le vérificateur distinct reconstruit la formule depuis le circuit. Les équations sont recalculées par le compilateur ; le vérificateur structurel ne prouve pas leur sémantique dans un noyau formel. La recherche utilise ensuite une réduction de Gröbner puis, si possible, un certificat polynomial vérifié. Un résidu non nul ne réfute pas l'énoncé mathématique original. Les atomes restent abstraits ; les quantificateurs ne sont pas traduits en équations finies. Le test A implique A produit un certificat exact, mais les représentations issues des sept objectifs abstraits n'ont pas fourni de certificat polynomial pendant la session.

## Résultats et limites
verified_v32 contient les cinq passages réalisés (35 étapes, reprise après quatre passages). Les objectifs sont encore des abstractions à prédicats opaques et des modèles polynomiaux locaux. Le moteur ne comprend pas automatiquement un énoncé en langue naturelle et ne sait pas inventer une représentation équivalente arbitraire de fonctions, variétés, limites, etc. Les 7 problèmes ne sont pas intégralement formalisés. La profondeur logique est limitée par la pile Python ; les recherches de certificats de représentations sont limitées au degré 1, les candidats de lemmes sont plafonnés par étape ; il n'y a pas de complétude démontrée. Les contre-modèles locaux sauvegardés ne sont pas revérifiés lors de la reprise. Les traces concernent les étapes de recherche, pas toutes les opérations internes de SymPy. Tests sous Linux uniquement. Aucune démonstration intégrale obtenue.
