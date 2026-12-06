"""Rejoue les requêtes de la SMS sur l'API OpenAlex et enrichit les fichiers de screening.

Usage :
    python scripts/fetch_openalex.py search      # rejoue Q1 et Q2, écrit data/raw_search.csv
    python scripts/fetch_openalex.py enrich      # ajoute auteurs/DOI/résumés aux études primaires

Nécessite un accès réseau. OpenAlex limite le paging (page <= 5 x 200 sans clé)
et applique un quota quotidien : renseigner OPENALEX_API_KEY si besoin.
Les compteurs peuvent différer légèrement de ceux du rapport (exécution du
2026-12-06) car l'index OpenAlex évolue en continu.
"""
import csv
import os
import sys
import time
import urllib.parse
import urllib.request
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.openalex.org/works"
KEY = os.environ.get("OPENALEX_API_KEY")

# Éditeurs retenus (lignée OpenAlex) : IEEE, ACM (dont PVLDB), Springer (3 entités), Elsevier
PUBLISHERS = "P4310319808|P4310319798|P4310319965|P4310319900|P4310319972|P4310320990"
POP = '("data warehouse" OR "data lake" OR "lakehouse" OR "OLTP" OR "operational database" OR "transactional")'
OUT = '("architecture" OR "trade-off" OR "consistency" OR "latency" OR "coupling" OR "resilience" OR "evaluation")'
QUERIES = {
    "Q1": '("change data capture" OR "data integration" OR "enterprise application integration" OR "ETL" OR "ELT" '
          'OR "iPaaS" OR "event-driven" OR "data pipeline") AND ' + POP + " AND " + OUT,
    "Q2": '("streaming" OR "Kafka" OR "message broker" OR "publish/subscribe" OR "data replication" '
          'OR "data synchronization" OR "real-time analytics") AND ' + POP + " AND " + OUT,
}
FILTER = ("publication_year:2017-2026,type:article|conference-paper|review,language:en|fr,"
          "primary_topic.field.id:17,primary_location.source.publisher_lineage:" + PUBLISHERS +
          ",title_and_abstract.search:")


def get(params):
    if KEY:
        params["api_key"] = KEY
    url = API + "?" + urllib.parse.urlencode(params, safe=":|,")
    with urllib.request.urlopen(url, timeout=60) as r:
        time.sleep(1.1)  # requêtes booléennes lourdes : 1 req/s sans clé
        return json.load(r)


def search():
    rows = {}
    for name, q in QUERIES.items():
        for page in range(1, 6):
            data = get({"filter": FILTER + q, "per-page": 200, "page": page,
                        "select": "id,doi,title,publication_year,type,primary_location"})
            if page == 1:
                print(name, "count =", data["meta"]["count"])
            for w in data["results"]:
                r = rows.setdefault(w["id"], {"openalex": w["id"].split("/")[-1], "doi": w.get("doi") or "",
                                              "year": w["publication_year"], "type": w["type"],
                                              "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name", ""),
                                              "title": w.get("title") or "", "queries": ""})
                r["queries"] = (r["queries"] + " " + name).strip()
            if len(data["results"]) < 200:
                break
    out = ROOT / "data" / "raw_search.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(next(iter(rows.values())).keys()))
        w.writeheader()
        w.writerows(rows.values())
    print("union =", len(rows), "->", out)


def enrich():
    src = ROOT / "data" / "primary_studies.tsv"
    rows = list(csv.DictReader(src.open(encoding="utf-8"), delimiter="\t"))
    ids = [r["openalex"] for r in rows]
    found = {}
    for k in range(0, len(ids), 50):
        data = get({"filter": "openalex_id:" + "|".join(ids[k:k + 50]), "per-page": 50,
                    "select": "id,authorships,abstract_inverted_index,cited_by_count"})
        for w in data["results"]:
            inv = w.get("abstract_inverted_index") or {}
            words = sorted((p, t) for t, ps in inv.items() for p in ps)
            found[w["id"].split("/")[-1]] = {
                "all_authors": "; ".join(a["author"]["display_name"] for a in w["authorships"]),
                "cited_by": w["cited_by_count"],
                "abstract_openalex": " ".join(t for _, t in words)}
    out = ROOT / "data" / "primary_studies_enriched.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        fields = list(rows[0].keys()) + ["all_authors", "cited_by", "abstract_openalex"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({**r, **found.get(r["openalex"], {})})
    print("->", out)


if __name__ == "__main__":
    {"search": search, "enrich": enrich}.get(sys.argv[1] if len(sys.argv) > 1 else "search", search)()
