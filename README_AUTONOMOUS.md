# TEP Autonomous Mathematical Prover 3.0.0
Auteur du projet : Jeffrey Althot. Objectif de recherche : 7/7.

La version 2.16.1 est conservée intégralement. Lancer depuis TEP_Core :

    python -m pip install -r requirements-algebre.txt
    python tep_autonomous.py --output recherche --degree 0 --budget 20
    python tep_autonomous.py --output recherche --degree 2 --budget 100
    python -m unittest test_autonomous -v

Le programme calcule une base de Gröbner des prémisses, le reste du but, et génère des candidats à partir de la base et des différences de prémisses. TEP Core choisit l'ordre, puis un parcours exhaustif complète les candidats. Le degré des multiplicateurs augmente. Chaque certificat est lié aux prémisses et au candidat et vérifié par le vérificateur rationnel historique, sans SymPy dans son calcul arithmétique. La base de connaissances est sauvegardée et ses certificats sont revérifiés à la reprise. Les tentatives identiques ne sont pas rejouées. Un reste non nul indique la non-appartenance à l'idéal, et non automatiquement la fausseté du but sur ses zéros. Les événements enregistrent les candidats, degrés, états et durées, pas toutes les opérations internes de SymPy. Les traces historiques restent disponibles.

Les modèles polynomiaux sont spécifiés manuellement. Ce moteur ne formalise pas les sept énoncés intégraux, n'utilise pas encore les certificats comme prémisses de nouveaux domaines et ne génère pas de code autonome. Les calculs de Gröbner sont confiés à SymPy. Les bornes de degré (0 à 3), de colonnes (250) et de tentatives sont intentionnelles; pas de garantie de convergence. Un seul processus par dossier. Les journaux ne sont pas authentifiés. Aucun certificat local n'est assimilé à une preuve intégrale. Le champ integral_proofs demeure 0 par construction jusqu'à la conception d'une interface de preuve intégrale formelle. La démo a été exécutée sous Linux; Windows non testé.
