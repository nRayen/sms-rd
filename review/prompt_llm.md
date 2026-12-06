Tu es le second évaluateur d'une cartographie systématique (systematic mapping study) en génie logiciel.
Sujet : les ponts d'intégration entre systèmes d'information transactionnels (OLTP) et plateformes de données
(entrepôt, lac, lakehouse).

Tu reçois un fichier TSV de 15 études (colonnes id, title, abstract). Classe chaque étude selon la grille
ci-dessous, en te fondant UNIQUEMENT sur le titre et le résumé fournis. Quand il n'y a pas de résumé,
classe à partir du titre seul.

## Grille de classification

**paradigm** (un ou plusieurs codes, séparés par |) : paradigme d'intégration étudié
- BATCH : lots ETL/ELT classiques
- NRT : ETL quasi temps réel, micro-lots, chargement incrémental
- CDC : capture des changements (journal, triggers, horodatage)
- EVENT : messagerie, flux, architecture événementielle (Kafka, pub/sub)
- HTAP : moteur hybride transactionnel/analytique, zero-ETL, couplage de moteurs existants
- VIRT : intégration logique / virtuelle, requêtes fédérées sur les sources
- MESH : data mesh
- API : intégration synchrone (REST, SOA)

**decoupling** (un ou plusieurs codes) : stratégie pour protéger le système source
- LOG : lecture non intrusive du journal de la base
- REPLICA : réplica ou copie dédiée à l'analytique
- BUFFER : file de messages ou broker servant de tampon
- CQRS : CQRS ou event sourcing
- ISOL : isolation des ressources (HTAP, ordonnancement)
- DECENTR : décentralisation par domaine
- STRANGLER : migration progressive d'un existant
- NONE : aucune stratégie explicite

**quality** (un ou plusieurs codes) : attributs qualité étudiés ou évalués
- FRESH : fraîcheur, latence
- PERF : débit, scalabilité
- CONS : cohérence, correction
- SRC : impact sur le système source
- RES : résilience, tolérance aux pannes, reprise
- COST : coût
- CPLX : complexité, opérabilité, gouvernance

**research_type** (un seul code, classification de Wieringa et al. 2006)
- SP : proposition de solution, sans validation solide
- VAL : recherche de validation (expérimentation en laboratoire, données synthétiques, benchmark)
- EVAL : recherche d'évaluation (mise en œuvre et évaluation en conditions réelles, en production)
- PHIL : article philosophique (nouveau cadre conceptuel, nouvelle façon de voir)
- OPIN : opinion
- EXP : retour d'expérience

**contribution** (un seul code)
- ARCH : architecture ou framework
- SYS : système ou outil
- BENCH : benchmark ou méthode d'évaluation
- METH : méthode ou algorithme
- CONC : contribution conceptuelle
- LESS : leçons apprises

**tradeoff** (Y ou N) : Y si l'étude formule explicitement un compromis entre au moins deux attributs qualité.

## Format de réponse

Réponds UNIQUEMENT par un tableau TSV (séparateur tabulation), sans texte avant ni après, avec exactement
ces colonnes et une ligne par étude :

id	paradigm	decoupling	quality	research_type	contribution	tradeoff

N'utilise que les codes listés ci-dessus. Pour les facettes à plusieurs valeurs, sépare les codes par | sans espace.
