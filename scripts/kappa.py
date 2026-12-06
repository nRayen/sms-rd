"""Accord entre la classification initiale et celle du second évaluateur (LLM).

Usage : python scripts/kappa.py
Entrées : data/primary_studies_initial.tsv (classification initiale, avant arbitrage)
          review/llm_codes.tsv     (réponse du second évaluateur, format décrit dans review/prompt_llm.md)
Sorties : affichage des kappas par facette et review/arbitrage.tsv (un désaccord par ligne, à trancher)
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MULTI = {"paradigm": ["BATCH", "NRT", "CDC", "EVENT", "HTAP", "VIRT", "MESH", "API"],
         "decoupling": ["LOG", "REPLICA", "BUFFER", "CQRS", "ISOL", "DECENTR", "STRANGLER", "NONE"],
         "quality": ["FRESH", "PERF", "CONS", "SRC", "RES", "COST", "CPLX"]}
SINGLE = ["research_type", "contribution", "tradeoff"]


def load(path):
    with open(path, encoding="utf-8") as f:
        return {r["id"].strip(): {k: (v or "").strip() for k, v in r.items()}
                for r in csv.DictReader(f, delimiter="\t")}


def cohen(a, b):
    """Kappa de Cohen pour deux listes d'étiquettes de même longueur."""
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    labels = set(a) | set(b)
    pe = sum((a.count(l) / n) * (b.count(l) / n) for l in labels)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe), po


def landis_koch(k):
    for seuil, txt in [(0.8, "presque parfait"), (0.6, "substantiel"), (0.4, "modéré"),
                       (0.2, "passable"), (0.0, "faible")]:
        if k > seuil:
            return txt
    return "nul"


init = load(ROOT / "data" / "primary_studies_initial.tsv")  # classification avant arbitrage
llm = load(ROOT / "review" / "llm_codes.tsv")
ids = sorted(llm)
missing = [i for i in ids if i not in init]
assert not missing, f"identifiants inconnus : {missing}"
print(f"Études comparées : {len(ids)}\n")
print(f"{'Facette':<15}{'kappa':>8}{'accord':>9}  interprétation (Landis et Koch)")

rows = []
for facet in SINGLE:
    a = [init[i][facet] for i in ids]
    b = [llm[i][facet] for i in ids]
    k, po = cohen(a, b)
    print(f"{facet:<15}{k:>8.2f}{po:>9.0%}  {landis_koch(k)}")
    rows += [(i, facet, x, y) for i, x, y in zip(ids, a, b) if x != y]

for facet, codes in MULTI.items():
    ks, exact = [], 0
    for code in codes:
        a = [code in init[i][facet].split("|") for i in ids]
        b = [code in llm[i][facet].split("|") for i in ids]
        if any(a) or any(b):  # code présent chez au moins un évaluateur
            ks.append(cohen(a, b)[0])
    for i in ids:
        x, y = set(init[i][facet].split("|")), set(llm[i][facet].split("|"))
        exact += x == y
        if x != y:
            rows.append((i, facet, "|".join(sorted(x)), "|".join(sorted(y))))
    k = sum(ks) / len(ks)
    print(f"{facet:<15}{k:>8.2f}{exact / len(ids):>9.0%}  {landis_koch(k)} (moyenne des kappas par code)")

out = ROOT / "review" / "desaccords.tsv"  # ne pas écraser arbitrage.tsv (décisions de l'auteur)
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "facette", "code_initial", "code_llm", "decision_finale", "justification"])
    w.writerows([*r, "", ""] for r in rows)
print(f"\n{len(rows)} désaccords à trancher -> {out}")
