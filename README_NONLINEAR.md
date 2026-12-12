# TEP Universal Mathematical Prover 2.8.0
Auteur du projet : Jeffrey Althot — 2026-12-06

Cette extension conserve tous les fichiers de V2.7.0 sans modification. Elle ne résout aucun nouvel énoncé du millénaire.

## Exécution
Python 3.11+, CPU, dépendances historiques : `python -m pip install -r requirements-algebre.txt`.

```
python tep_nonlinear.py --output session.json --viscosity 9/5 --order 2
python -m unittest test_nonlinear -v
python -m unittest discover -s tests -v
python -m unittest test_prover test_integral test_logic test_quantified test_deduction test_series test_complex test_functional test_nonlinear -v
```
`--input` accepte un fichier JSON contenant des lignes `[k, a, b]`, où k est un triplet entier et a,b sont les parties réelle et imaginaire du coefficient vectoriel (triplets de fractions sous forme de chaînes). Champ réel et divergence nulle obligatoires. `--order` accepte 0 à 8 ; `--viscosity` doit être positive. La sortie ne peut pas écraser un fichier existant.

## Certificats Navier–Stokes
Sur le tore de période 2π et avec mesure normalisée, u est un polynôme trigonométrique réel sans divergence. Le produit convectif a pour coefficient c_k = i Σ_{p+q=k}(q·u_p)u_q. La projection de Leray est P_k c_k = c_k - k(k·c_k)/|k|² pour k≠0, et identité pour k=0. La dérivée instantanée est -P_k c_k - ν|k|²u_k. Tous les coefficients sont des rationnels gaussiens exacts. TEP Core sélectionne les premières paires ; la boucle déterministe termine la couverture sans répétition. La liste des paires traitées est enregistrée. Le vérificateur utilise une représentation indépendante en polynômes de Laurent SymPy et différencie symboliquement. Il rejette les coefficients falsifiés, les paires manquantes et un statut global erroné. Il ne vérifie pas une trajectoire temporelle.

Le transfert T_s = Re Σ_k (1+|k|²)^s conj(u_k)·c_k. Pour le champ incompressible périodique, T_0=0 par intégration par parties. Le certificat numérique exact vérifie cette identité sur le champ fourni. L'exemple à six modes donne T_2=3/2, illustrant que l'annulation L² n'impose pas l'annulation H². La contribution convective à la dérivée de la norme H² au carré vaut -2T_2. Il ne s'agit ni d'une divergence en temps fini ni d'une preuve de régularité globale.

## Yang–Mills
Calcul symbolique classique sur une connexion polynomiale à matrices sl2 : F_ij=∂_i A_j-∂_j A_i+[A_i,A_j]. L'identité de Bianchi covariante D_iF_jk+D_jF_ki+D_kF_ij=0 est vérifiée sur l'exemple symbolique. Cette partie utilise SymPy directement, sans certificat indépendant et sans appel à TEP Core. Elle ne construit pas de théorie quantique et n'établit pas de gap de masse.

## Limites
Complexité quadratique en nombre de modes, pas de borne uniforme en résolution, pas de preuve de régularité globale, pas de validation Windows directe. Les autres cinq problèmes gardent leurs modules historiques. Aucun nouvel énoncé intégral n'est démontré. Tests exécutés sous Linux. Le journal cumulatif contient 22+71 tests réussis.
