# V2.14.0 — Exclusion uniforme de zéros à faible hauteur
Projet Jeffrey Althot. Objectif 7/7 inchangé. Aucun nouvel énoncé intégral démontré.

Pour s=σ+it, σ>0, la série eta groupée par paires donne
eta(s)/s = ∫_A x^(-s-1) dx, où A est l'union des intervalles [2k-1,2k], k>=1.
En effet chaque paire est l'intégrale de s*x^(-s-1); la somme des intégrales converge absolument pour σ>0.
La fonction x^(-σ-1) est décroissante : sur chaque paire d'intervalles consécutifs de longueur 1, l'intégrale sur le premier est au moins celle sur le second. Donc ∫_A x^(-σ-1) dx >= 1/(2σ).
Par cos(v)>=1-v²/2 pour tout v réel,
Re(eta(s)/s) >= 1/(2σ) - (t²/2)∫_1^∞ x^(-σ-1)(log x)^2 dx
= 1/(2σ)-t²/σ³ = (σ²/2-t²)/σ³.
La dernière intégrale vaut 2/σ³ par substitution y=log x et deux intégrations par parties.
Si 1/2<=σ<1 et |t|<=h avec h²<1/8, le numérateur est strictement positif.
Dans la bande critique eta(s)=(1-2^(1-s))*zeta(s) et le facteur est non nul puisque |2^(1-s)|>1. Donc zeta(s) ne s'annule pas dans la moitié droite de cette région. La symétrie des zéros issue de l'équation fonctionnelle de zeta et de la conjugaison étend l'exclusion à 0<σ<1. Le résultat couvre toute cette région continue, y compris des valeurs arbitrairement proches des bords.

Le moteur original choisit les premiers candidats h=i/d; le balayage restant est exhaustif. Le vérificateur rationnel valide les conditions du théorème ci-dessus, pas la dérivation analytique elle-même. Le résultat est un lemme élémentaire et une extension de la couverture du logiciel, pas une découverte nouvelle sur zeta ni une preuve de RH.

Références : https://dlmf.nist.gov/25.10 ; https://dlmf.nist.gov/25.4 ; https://www.claymath.org/millennium-problems/

## Obligations restantes (toutes obligatoires)
- Riemann : couvrir toutes les hauteurs hors droite critique, sans conclure à partir d'une borne finie.
- P contre NP : algorithme polynomial général pour SAT ou borne inférieure excluant tout algorithme polynomial dans le modèle requis.
- Navier–Stokes : démontrer une alternative officielle complète, pas seulement une estimation pour des champs finis.
- Yang–Mills : construction quantique non triviale en dimension quatre et gap positif dans la théorie continue.
- BSD : égalité rang/ordre d'annulation pour toute courbe elliptique sur Q.
- Hodge : surjectivité de l'application classe de cycle rationnelle sur les classes de Hodge de toute variété projective complexe lisse.
- Poincaré : reconstruire et vérifier la preuve générale, indépendamment des résultats numériques particuliers; Perelman reste l'auteur de la résolution officielle.

Exécution : python tep_zero_band.py --denominator 1000 --output session.json
Tests : python -m unittest test_zero_band -v
