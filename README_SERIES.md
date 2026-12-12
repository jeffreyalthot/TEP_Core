# TEP 2.5.0 — Jeffrey Althot
Extension CPU de la version 2.4.0, conservée sans modification.

`python tep_series.py --output session.json --maximum 100 --tolerance 1/1000`

`python -m unittest test_series -v`

Règles mathématiques utilisées : pour p entier de 2 à 10, la décroissance de t^(-p) donne par comparaison intégrale un reste compris entre 1/((p-1)(n+1)^(p-1)) et 1/((p-1)n^(p-1)). Pour |r|<1, la série géométrique à partir de k=0 possède un reste en valeur absolue au plus |r|^n/(1-|r|). Pour la série harmonique alternée, le théorème des séries alternées place la somme entre deux sommes partielles consécutives. Le vérificateur recalcule les bornes en rationnels exacts; il ne formalise pas les théorèmes analytiques qui justifient les règles.

TEP Core choisit au plus 16 candidats initiaux puis une exploration exhaustive sans répétition complète la recherche si nécessaire. Les résultats sont non déterministes en ordre mais exacts en arithmétique. La tolérance porte sur la largeur de l'intervalle, non sur la valeur de la somme. BOUND_NOT_FOUND signifie seulement que la règle choisie n'a pas fourni la largeur voulue dans le domaine borné. Les sept entrées sont des tests de régression, seul zeta(2) est directement une valeur de la fonction étudiée dans Riemann; aucun énoncé intégral n'est démontré. Pas de sauvegarde intermédiaire de la nouvelle recherche. Les tests ont été exécutés sous Linux, pas Windows.
