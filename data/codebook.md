# Grille d'extraction (codebook)

Une étude peut recevoir plusieurs codes dans les facettes `paradigm`, `decoupling` et `quality`
(séparateur `|`). Les facettes `research_type` et `contribution` sont à valeur unique.

| Facette | QR | Codes |
|---|---|---|
| `paradigm` | QR1 | BATCH lots ETL/ELT · NRT ETL quasi temps réel, micro-lots, incrémental · CDC capture des changements · EVENT messagerie, flux, événementiel · HTAP moteur hybride, zero-ETL, couplage de moteurs existants · VIRT intégration logique / requêtes fédérées · MESH data mesh · API synchrone (REST, SOA) |
| `decoupling` | QR2 | LOG lecture non intrusive du journal · REPLICA réplica ou copie dédiée à l'analytique · BUFFER file ou broker comme tampon · CQRS CQRS / event sourcing · ISOL isolation des ressources (HTAP, ordonnancement) · DECENTR décentralisation par domaine · STRANGLER migration progressive · NONE aucune stratégie explicite |
| `quality` | QR3, QR4, QR5 | FRESH fraîcheur / latence · PERF débit / scalabilité · CONS cohérence · SRC impact sur la source · RES résilience / tolérance aux pannes · COST coût · CPLX complexité, opérabilité, gouvernance |
| `research_type` | QR5 | Wieringa et al. (2006) : SP proposition de solution · VAL validation (expériences en laboratoire) · EVAL évaluation (en conditions réelles, industriel) · PHIL philosophique / conceptuel · OPIN opinion · EXP retour d'expérience |
| `contribution` | QR5 | ARCH architecture · SYS système / outil · BENCH benchmark ou méthode d'évaluation · METH méthode / algorithme · CONC conceptuelle · LESS leçons apprises |
| `domain` | - | FIN, ECOM, HEALTH, TELCO, CITY, IOT, WEB, GEN (générique), OTHER |
| `tradeoff` | QR3 | Y seulement si le résumé affirme en toutes lettres qu'un gain sur un attribut qualité se paie sur un autre (ou demande d'arbitrer entre eux). Une amélioration simultanée de plusieurs attributs n'est pas un compromis. Sans résumé : N |
| `abstract` | - | Y si un résumé était disponible dans OpenAlex (sinon classement sur titre, forum et métadonnées) |

## Règles de décision ajoutées après la relecture (6 décembre 2026)

- On code uniquement ce que le titre et le résumé affirment, pas ce que l'on sait de l'article par ailleurs.
- `research_type` : se poser les questions dans l'ordre. Évaluation en conditions réelles (production, client réel) : EVAL. Sinon expérimentation en laboratoire (benchmark, données synthétiques) : VAL. Sinon SP, PHIL, OPIN ou EXP. Si plusieurs niveaux sont atteints, retenir le plus élevé.
- `quality` : coder un attribut s'il est mesuré ou posé comme objectif dans le résumé.
- Études sans résumé : coder ce que le titre affirme et le signaler ; la version de conférence d'un article peut servir de résumé.
- La facette `tradeoff` a été recodée sur tout le corpus avec la règle stricte (voir `review/recodage_tradeoff.tsv`).
