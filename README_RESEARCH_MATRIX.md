# TEP 2.16.0 — Inventaire des opérations et recherche ciblée
Projet Jeffrey Althot. Objectif 7/7, aucun énoncé intégral démontré par cette extension.
35 obligations macroscopiques (5 par problème), non une liste exhaustive de toutes les opérations mathématiques possibles. E = existant local, P = partiel, M = manquant. Les statuts sont un inventaire manuel, pas un résultat de preuve ni un pourcentage d'avancement.

## Résultats et justifications
Riemann : dans la dérivation V2.14, pour 1/2 <= sigma < 1, la différence entre les intégrales sur [1,2] et [2,3] est >= 1/18 : pour x dans [1,2], f(x)-f(x+1)= intégrale de (sigma+1)y^(-sigma-2) sur [x,x+1], minorée par (3/2)*3^-3=1/18. Les autres paires donnent des différences non négatives. Donc l'intégrale sur A est >= 1/(2 sigma)+1/36. Avec cos(v)>=1-v²/2 et l'intégrale du moment logarithmique 2/sigma³, Re(eta(s)/s)>=1/(2 sigma)+1/36-t²/sigma³. Multiplication par sigma³ donne >= 1/8+1/288-t²=37/288-t². Symétrie fonctionnelle : exclusion dans toute la bande pour |t|<sqrt(37/288). Le code cherche et vérifie la plus grande borne rationnelle de dénominateur donné strictement inférieure à cette limite. La preuve analytique est textuelle, non formalisée dans un noyau.
P vs NP : énumération exacte d'une instance SAT, aucune borne générale.
Navier–Stokes : u=(0,exp(-nu N²t) cos(Nx),0) sur tore normalisé, solution exacte sans force, gradient au carré N² exp(-2nu N²t)/2, intégrale temporelle 1/(4nu). Même énergie et même dissipation intégrée pour tous N, H² initial non borné. Ne réfute pas la régularité générale.
Yang–Mills : Laplacien du cycle à 4m sommets, vecteur moyenne nulle v_i=min(i,4m-i)-m. Quotient de Rayleigh 6/(2m²+1), d'où gap <= ce quotient et absence de borne positive uniforme pour ces graphes. Ce n'est pas une construction de Yang–Mills.
BSD : courbe y²=x³-25x, P=(-4,6). Bonne réduction aux premiers 7,11,13. La torsion injecte par réduction aux bons premiers pour la partie d'ordre premier à p; les trois comptages bornent l'ordre total par leur pgcd (pour chaque premier divisant la torsion utiliser les autres premiers; ici les comptages ne sont pas divisibles par leur propre caractéristique). Le multiple du pgcd est non nul, donc rang>=1. Pas de rang analytique certifié.
Hodge : pour CP^n, le théorème connu H*(CP^n;Q)=Q[h]/(h^(n+1)), h classe d'hyperplan, donne la conjecture dans cette famille (les puissances sont les classes des sous-espaces linéaires). Le code vérifie seulement les indices et dimensions attendus, pas le théorème importé.
Poincaré : subdivision stellaire d'un tétraèdre du bord du 4-simplexe, préserve le type PL par le théorème connu de subdivision. Le vérificateur reconstruit les facettes. Pas de reconnaissance générale ni reconstruction de Perelman.

## Exécution
python -m pip install -r requirements-algebre.txt
python tep_research_matrix.py --denominator 1000 --output nouvelle_session.json
python -m unittest discover -s tests -v
python -m unittest discover -s . -p 'test_*.py' -v

Sources officielles des objectifs : https://www.claymath.org/millennium-problems/ ; https://www.claymath.org/resource/book-title-the-millennium-prize-problems/
