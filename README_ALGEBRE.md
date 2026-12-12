# TEP Algebra Universal Solver 1.0.0
Projet de Jeffrey Althot — extension locale privée.

Python 3.11 recommandé. Depuis TEP_Core :

    python -m pip install -r requirements-algebre.txt
    python -m unittest discover -s tests -v
    python solveur_algebrique.py "2*x+15=125"
    python solveur_algebrique.py "x+y=5" "x-y=1" --variables x y
    python solveur_algebrique.py "x^2+1=0" --domaine complex
    python solveur_algebrique.py "x^2=9" --mode exhaustive --borne 100 --journal essais.jsonl
    python solveur_algebrique.py "2*x+15=125" --mode tep --borne 100
    python solveur_algebrique.py "x^2-9" --mode factor

Modes: solve, tep, exhaustive, simplify, expand, factor, cancel, differentiate, integrate.
Syntaxe: multiplication explicite *, puissance ^ ou **, sqrt, abs, sin, cos, exp, log.
TEP appelle directement resoudre du module original, avec encodage des tuples entiers signés.
Exhaustive visite chaque tuple entier de la boîte [-borne, borne] une fois au maximum.
Solve délègue le calcul symbolique à SymPy; les résultats symboliques ne constituent pas une preuve indépendante. Les systèmes paramétriques et les restrictions de domaine non résolues nécessitent une vérification supplémentaire. Les branches complexes, les conditions des logarithmes et des racines et les singularités implicites ne sont pas entièrement auditées. Les transformations ne garantissent pas à elles seules l'équivalence de domaine. Les intégrales sont données sans constante additive. Le journal consigne les candidats TEP/exhaustifs et les résultats, pas les opérations internes de SymPy. Aucun délai maximal pour le calcul symbolique. Utiliser uniquement des expressions locales de confiance. Aucun gain universel de rapidité ni résolution de toute équation n'est démontré.

Tous les fichiers originaux sont conservés sans modification; l'archive source est incluse.
