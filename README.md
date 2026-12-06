# Ponts d'intégration entre SI transactionnels et écosystèmes de données : cartographie systématique (SMS)

Dépôt de réplication du rapport final du cours de Recherche & Développement
(Master 1 MIAGE, Ingénierie des Systèmes Intelligents, Université Paris Nanterre, 2026-2027).
Auteur : Rayen Ndiaye. Tuteur : Adel Noureddine.

## Contenu

| Chemin | Rôle |
|---|---|
| `search/search_log.md` | Chaînes de recherche exactes, filtres, date d'exécution, compteurs, requêtes pilotes, codes de décision |
| `data/screening_db_search.tsv` | Les 92 enregistrements retenus sur titre (sur 613) et la décision sur résumé |
| `data/screening_snowballing.tsv` | Les 169 candidats du snowballing (arrière/avant) et leur décision |
| `data/sms_extraction.xlsx` | Classeur Excel : études primaires, screening, études secondaires et onglet de synthèse calculé par formules |
| `data/primary_studies.tsv` | Les 71 études primaires et leur classification finale (après relecture) |
| `data/primary_studies_initial.tsv` | Classification avant relecture, conservée pour le calcul d’accord |
| `review/` | Relecture par un second évaluateur : échantillon, consigne, réponse, arbitrage, recodage |
| `data/codebook.md` | Définition de chaque facette et de chaque code |
| `data/secondary_studies.tsv` | Études secondaires existantes analysées (section 3 du rapport) |
| `data/stats.md` | Statistiques générées par `scripts/analysis.py` |
| `scripts/build_xlsx.py` | Régénère le classeur Excel à partir des fichiers TSV |
| `scripts/analysis.py` | Démographie et bubble charts (pandas, matplotlib) |
| `scripts/fetch_openalex.py` | Rejoue les requêtes Q1/Q2 et enrichit les métadonnées via l'API OpenAlex |
| `figures/` | Figures du rapport |

## Reproduire

```bash
pip install pandas matplotlib openpyxl
python scripts/analysis.py                 # régénère figures/ et data/stats.md
python scripts/build_xlsx.py               # régénère data/sms_extraction.xlsx
python scripts/fetch_openalex.py search    # rejoue la recherche (réseau requis)
python scripts/fetch_openalex.py enrich    # ajoute auteurs complets et résumés
```

Les compteurs d'OpenAlex évoluent avec l'index : une nouvelle exécution peut donner des
nombres légèrement différents de ceux du rapport (exécution du 6 décembre 2026).

## Protocole en bref

SMS selon Petersen et al. (2008, 2015), questions formalisées en PICO, recherche automatique
sur OpenAlex restreinte aux éditeurs IEEE, ACM, Springer et Elsevier, une itération de
snowballing arrière et avant (Wohlin, 2014), classification par type de recherche selon
Wieringa et al. (2006). Le détail figure dans le rapport et dans `search/search_log.md`.

## Usage de l'IA

Les recherches, le screening et la classification ont été réalisés avec l'assistance d'un
modèle de langage (Claude), sous la supervision de l'auteur. Les décisions sont toutes
consignées dans les fichiers ci-dessus pour permettre leur vérification.
