# Relecture par un second évaluateur

Échantillon : 15 études sur 71 (21 %), tirées au hasard avec la graine 2026
(`random.seed(2026); random.sample(ids, 15)` en Python) : S01, S14, S16, S29, S38, S40, S41, S49,
S50, S54, S63, S65, S66, S68, S71.

| Fichier | Rôle |
|---|---|
| `sample_abstracts.tsv` | Titres et résumés de l'échantillon, sans aucune classification |
| `prompt_llm.md` | Consigne et grille données au second évaluateur |
| `llm_codes.tsv` | Réponse brute du second évaluateur (à ajouter) |
| `arbitrage.tsv` | Désaccords générés par `scripts/kappa.py`, tranchés par l'auteur |

Procédure :

1. Ouvrir une conversation neuve avec un modèle différent de celui qui a assisté la classification initiale.
2. Coller le contenu de `prompt_llm.md`, puis celui de `sample_abstracts.tsv`.
3. Enregistrer la réponse telle quelle dans `llm_codes.tsv` (noter le modèle et la date ci-dessous).
4. Lancer `python scripts/kappa.py` : kappas par facette et fichier `arbitrage.tsv`.
5. Pour chaque ligne de `arbitrage.tsv`, relire le résumé et remplir `decision_finale` et `justification`.
6. Reporter les décisions dans `data/primary_studies.tsv`, puis relancer `scripts/analysis.py` et `scripts/build_xlsx.py`.

Second évaluateur utilisé : (à compléter : modèle, version, date)
