# TEP Core 1.0.0 — privé

Python 3.9+. Extraire l'archive et ouvrir un terminal dans TEP_Core. Aucun paquet externe nécessaire pour utiliser le module depuis ce dossier.

```python
import tep_core as tep
print(tep.experience(7, 10, 1000))
```

`double_sha256` et `secondaire` sont conservées. `candidats` extrait la génération originale; `experience` reproduit la boucle originale d'une expérience, y compris l'arrêt exact et le comptage des autres préimages. La génération du secret, le contrôle entre expériences et le CSV restent dans le programme expérimental d'origine. `mecanisme` expose les signaux sous forme de générateur.

`resoudre` est un adaptateur distinct qui substitue un prédicat mathématique à la validation cryptographique; il ne constitue pas le mécanisme exact. Il ne couvre que les entiers de 0 à n-1. None signifie absence de résultat dans la limite, pas absence de solution. Le mode silence ne produit aucun candidat. Aucune accélération universelle n'est démontrée.

Tests: `python -m unittest discover -s tests -v`.
Mesures: `python -m benchmarks.mesures`.
Exemple: `python -m exemples.demo`.
Installation facultative avec setuptools déjà installé: `python -m pip install --no-build-isolation --no-index .`.

Aucune fonction réseau ni télémétrie. Archive non chiffrée: conserver localement dans un emplacement protégé. Ne pas publier.
