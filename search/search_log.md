# Journal des recherches

Toutes les recherches ont été exécutées le **6 décembre 2026, vers 16h27 UTC**, sur l'API publique
d'OpenAlex (https://api.openalex.org), depuis un navigateur, sans clé d'API.

## 1. Recherche en base (Q1, Q2)

Filtres communs (paramètre `filter`) :

| Filtre | Valeur | Justification |
|---|---|---|
| `publication_year` | 2017-2026 | Critère CI2 (fenêtre de 10 ans) |
| `type` | article, conference-paper, review | Études publiées (critère CE3 sur la forme) |
| `language` | en, fr | Critère CI4 |
| `primary_topic.field.id` | 17 (Computer Science) | Domaine |
| `primary_location.source.publisher_lineage` | IEEE, ACM (incl. PVLDB), Springer (3 entités), Elsevier | Équivalent des bibliothèques IEEE Xplore, ACM DL, SpringerLink, ScienceDirect (critère qualité du forum) |
| `title_and_abstract.search` | Q1 ou Q2 | Chaîne PICO(C) |

Population (P) commune : `("data warehouse" OR "data lake" OR "lakehouse" OR "OLTP" OR "operational database" OR "transactional")`
Outcome (O) commun : `("architecture" OR "trade-off" OR "consistency" OR "latency" OR "coupling" OR "resilience" OR "evaluation")`

| Requête | Intervention (I) | Résultats |
|---|---|---|
| Q1 | `"change data capture" OR "data integration" OR "enterprise application integration" OR "ETL" OR "ELT" OR "iPaaS" OR "event-driven" OR "data pipeline"` | 243 |
| Q2 | `"streaming" OR "Kafka" OR "message broker" OR "publish/subscribe" OR "data replication" OR "data synchronization" OR "real-time analytics"` | 433 |
| Union (Q1 ∪ Q2, par identifiant OpenAlex) | | 614 (62 en commun) |
| Après dédoublonnage par titre normalisé | | 613 |

Requêtes pilotes (non retenues, conservées pour traçabilité ; types article, conférence, revue et préprint) :

| Pilote | Différence avec Q1 | Résultats | Raison de l'abandon |
|---|---|---|---|
| P0 | Q1 sans filtre éditeur ni domaine | 1 915 | Volume et forte proportion de revues non évaluées / prédatrices |
| P1 | Q1 + domaine CS, sans filtre éditeur | 1 025 | Idem (éditeurs hors bibliothèques de référence majoritaires) |
| P2 | `"change data capture"` seul, 2017-2026, sans filtre | 238 | Trop étroit (un seul paradigme) |

## 2. Snowballing (une itération, Wohlin 2014)

Ensemble de départ : les 45 études incluses à l'issue de la recherche en base.

| Étape | Arrière (références) | Avant (citations) |
|---|---|---|
| Enregistrements bruts | 815 références distinctes (798 hors corpus Q1/Q2, 778 résolues) | 496 enregistrements citants (2017-2026) |
| Types et années éligibles | 267 | 434 |
| Préfiltre sur le titre (expression ci-dessous), hors doublons et hors corpus | 169 candidats (arrière + avant) | |
| Inclus | 26 | |

Préfiltre sur le titre (expression régulière, insensible à la casse) :
`change data capture|CDC|ETL|ELT|extract.transform|data warehous|lakehouse|data lake|HTAP|OLTP|OLAP|real-time analytic|data integration|data pipeline|event-driven|event sourcing|freshness|ingestion|replicat|zero-?ETL|operational data|transactional analytic|streaming ETL|data mesh|iPaaS|enterprise (application )?integration|outbox|CQRS`

Critère de forum appliqué au snowballing : mêmes éditeurs que la recherche en base, plus une
exception documentée pour **CIDR** (conférence de référence du domaine, actes en accès ouvert).

## 3. Recherche des études secondaires existantes

`("systematic literature review" OR "systematic mapping" OR "mapping study" OR "multivocal") AND ("data integration" OR "ETL" OR "change data capture" OR "data lake" OR "lakehouse" OR "data mesh" OR "data pipeline" OR "event-driven" OR "HTAP" OR "data warehouse" OR "integration platform")`
mêmes filtres que Q1/Q2 → 57 résultats, triés par citations et lus sur titre. Complétée par les études
secondaires rencontrées pendant le screening (codes `E-SEC`) et par une recherche web ciblée (data mesh).

## Codes de décision

| Code | Signification |
|---|---|
| IN:Sxx | Inclus, identifiant d'étude primaire |
| E-SCOPE | Hors périmètre : pas de pont entre une source opérationnelle et une plateforme analytique |
| E-ENGINE | CE1 : optimisation interne d'un moteur (SGBD/HTAP) sans question d'intégration |
| E-ML | CE2 : contribution d'apprentissage automatique sans dimension architecturale du flux |
| E-GOV | Qualité / gouvernance des données sans dimension pont |
| E-INFO | Pas de résumé et titre insuffisant pour décider |
| E-KEYNOTE | CE3 : keynote, tutoriel, résumé de conférence |
| E-SEC | Étude secondaire : analysée à part (section 3 du rapport) |
| E-DUP | Version antérieure d'une étude incluse |
| E-VENUE | Forum hors périmètre de qualité (snowballing uniquement) |
