# TEP 2.6.0 — Analyse complexe certifiée
Auteur du projet : Jeffrey Althot. Date : 6 décembre 2026.

Tous les fichiers de V2.5 sont conservés. Nouveau module autonome CPU, sans dépendance externe pour les calculs complexes.

Pour s dans un rectangle a<=Re(s)<=b, c<=Im(s)<=d avec 0<a<=b<1,
eta(s)=sum_{k>=1} [(2k-1)^(-s)-(2k)^(-s)] = (1-2^(1-s))*zeta(s).
Le facteur ne s'annule pas dans cette bande puisque |2^(1-s)|>1.
La différence de chaque paire vaut l'intégrale de s*x^(-s-1) sur [2k-1,2k].
Le reste après N paires est donc borné en module par
(b+max(|c|,|d|))/a * (2N)^(-a), via l'intégrale sur [2N,infty).
Cette borne donne la convergence uniforme sur les compacts du demi-plan Re(s)>0.
La série de paires holomorphes fournit le prolongement dans la bande ouverte par l'identité connue ci-dessus.

Les intervalles sont des entiers représentant des multiples de 2^-64, arrondis vers l'extérieur après chaque opération. Le logarithme de l'entier k est réduit à log(m)+j*log(2), m dans [1,2), puis calculé via 24 termes de 2*atanh((m-1)/(m+1)) avec reste géométrique majoré. L'exponentielle complexe est réduite par divisions par deux à |Re|+|Im|<=1/2; 20 termes de Taylor (hors constante) et un reste de 2*(1/2)^21/21! encadrent chaque composante. Les élévations au carré restaurent l'échelle. Le vérificateur recalcule les bornes, sans faire confiance aux valeurs ni au drapeau du certificat. Il partage toutefois l'implémentation arithmétique avec le générateur : ce n'est pas un second oracle indépendant. Les théorèmes analytiques utilisés sont justifiés ci-dessus, pas formalisés dans un assistant de preuve externe.

TEP Core sélectionne des indices de nombres de paires, avec parcours de secours sans répétition des candidats de la grille de puissances de deux. Le statut INCONCLUSIVE ne signifie ni zéro ni contre-exemple. Les certificats portent sur des rectangles fermés, et non sur la bande entière. Aucun des sept énoncés intégraux n'est démontré par TEP. Les six autres modules historiques sont conservés sans nouvelles conclusions.

Commandes (Python 3.11+) :
```
python tep_complex.py --output nouvelle_session.json --maximum 128
python tep_complex.py --region 3/4 751/1000 0 1/1000 --maximum 128 --output zone.json
python -m unittest test_complex -v
```
Le fichier de sortie doit être nouveau. Limites : a>=1/1000, |Im(s)|<=50, 1<=N<=2048. La méthode peut être très pessimiste pour les rectangles larges et hautes fréquences. Tests exécutés sous Linux.
Référence : https://mathworld.wolfram.com/DirichletEtaFunction.html
