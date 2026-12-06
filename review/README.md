# Relecture par un second évaluateur

Échantillon : 15 études sur 71 (21 %), tirées au hasard avec la graine 2026
(`random.seed(2026); random.sample(ids, 15)` en Python) : S01, S14, S16, S29, S38, S40, S41, S49,
S50, S54, S63, S65, S66, S68, S71.

| Fichier | Rôle |
|---|---|
| `sample_abstracts.tsv` | Titres et résumés de l'échantillon, sans aucune classification |
| `prompt_llm.md` | Consigne et grille données au second évaluateur |
| `llm_codes.tsv` | Réponse brute du second évaluateur (à ajouter) |
| `arbitrage.xlsx`, `arbitrage.tsv` | Les 39 désaccords et la décision de l'auteur, avec justification |
| `recodage_tradeoff.tsv` | Recodage de la facette `tradeoff` sur les 56 autres études avec la règle stricte |

Procédure :

1. Ouvrir une conversation neuve avec un modèle différent de celui qui a assisté la classification initiale.
2. Coller le contenu de `prompt_llm.md`, puis celui de `sample_abstracts.tsv`.
3. Enregistrer la réponse telle quelle dans `llm_codes.tsv` (noter le modèle et la date ci-dessous).
4. Lancer `python scripts/kappa.py` : kappas par facette et fichier `arbitrage.tsv`.
5. Pour chaque ligne de `arbitrage.tsv`, relire le résumé et remplir `decision_finale` et `justification`.
6. Reporter les décisions dans `data/primary_studies.tsv`, puis relancer `scripts/analysis.py` et `scripts/build_xlsx.py`.

Second évaluateur utilisé : GPT-6 (OpenAI), le 6 décembre 2026.

## Résultats (accord avant arbitrage, `python scripts/kappa.py`)

| Facette | Kappa | Accord brut |
|---|---|---|
| paradigm | 0,79 | 80 % |
| decoupling | 0,62 | 73 % |
| contribution | 0,56 | 67 % |
| quality | 0,54 | 27 % de lignes identiques |
| research_type | 0,30 | 53 % |
| tradeoff | -0,05 | 40 % |

Les kappas des facettes à plusieurs codes sont la moyenne des kappas calculés code par code.
La classification d'avant arbitrage est conservée dans `data/primary_studies_initial.tsv`.
L'accord nul sur `tradeoff` (8 désaccords sur 9 dans le même sens) a conduit à durcir la règle
et à recoder cette facette sur l'ensemble du corpus : 41 études codées Y avant, 14 après.
