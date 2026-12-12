# V2.15 — Jeffrey Althot — recherche P contre NP
Sur l'entrée tout-zéro, tout algorithme déterministe exact de OR qui s'arrête avant de lire les n bits laisse au moins un indice j non consulté. L'entrée avec uniquement le bit j égal à 1 donne le même transcript (par induction sur les requêtes adaptatives), mais exige une réponse différente. Donc au moins n requêtes dans le pire cas. Lire tous les bits suffit : la complexité en requêtes est exactement n. TEP Core sélectionne un indice non consulté et un vérificateur séparé contrôle le témoin. Ce théorème connu porte sur OR, pas sur la complexité générale de SAT ni sur P contre NP. Le raisonnement universel ci-dessus est textuel, non formalisé dans le noyau logique. Les six autres modules restent intacts. Objectif 7/7, résultat intégral 0/7.

python tep_complexity.py --maximum 128 --output session.json
python -m unittest test_complexity -v
