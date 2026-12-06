"""Analyse démographique et cartographie (bubble charts) de la SMS.

Usage : python scripts/analysis.py   (depuis la racine du dépôt)
Entrée : data/primary_studies.tsv
Sorties : figures/*.png et data/stats.md
"""
from collections import Counter
from itertools import product
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

# Palette de référence (slots catégoriels 1-2, encres de texte, grille)
BLUE, ORANGE = "#257de0", "#f47230"
TEXT, TEXT2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID,
    "axes.labelcolor": TEXT2, "xtick.color": TEXT2, "ytick.color": TEXT2,
    "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 160,
})

df = pd.read_csv(ROOT / "data" / "primary_studies.tsv", sep="\t", dtype=str,
                 keep_default_na=False)
df["year"] = df["year"].astype(int)
N = len(df)

LABELS = {
    "paradigm": {"BATCH": "Lots ETL/ELT", "NRT": "ETL quasi temps réel / micro-lots",
                 "CDC": "Capture des changements (CDC)", "EVENT": "Événementiel / messagerie",
                 "HTAP": "HTAP / zero-ETL", "VIRT": "Intégration logique (virtuelle)",
                 "MESH": "Data mesh", "API": "Synchrone (API / SOA)"},
    "decoupling": {"LOG": "Lecture non intrusive (journal)", "REPLICA": "Réplica / copie dédiée",
                   "BUFFER": "Tampon (file, broker)", "CQRS": "CQRS / event sourcing",
                   "ISOL": "Isolation des ressources", "DECENTR": "Décentralisation par domaine",
                   "STRANGLER": "Migration progressive (strangler)", "NONE": "Aucune explicite"},
    "quality": {"FRESH": "Fraîcheur / latence", "PERF": "Débit / scalabilité",
                "CONS": "Cohérence", "SRC": "Impact sur la source", "RES": "Résilience",
                "COST": "Coût", "CPLX": "Complexité / gouvernance"},
    "research_type": {"SP": "Proposition de solution", "VAL": "Recherche de validation",
                      "EVAL": "Recherche d'évaluation", "PHIL": "Article philosophique",
                      "OPIN": "Opinion", "EXP": "Retour d'expérience"},
    "contribution": {"ARCH": "Architecture", "SYS": "Système / outil", "BENCH": "Benchmark / évaluation",
                     "METH": "Méthode / algorithme", "CONC": "Conceptuelle", "LESS": "Leçons apprises"},
}


def explode(col):
    return df.assign(**{col: df[col].str.split("|")}).explode(col)


def count(col):
    c = Counter(explode(col)[col])
    return [(k, c.get(k, 0)) for k in LABELS[col] if c.get(k, 0) > 0]


def save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG / name, bbox_inches="tight", facecolor="white")
    plt.close(fig)


# 1. Publications par année, empilées par origine (base vs snowballing)
years = list(range(2017, 2027))
db = [((df.year == y) & (df.source == "DB")).sum() for y in years]
sb = [((df.year == y) & (df.source == "SB")).sum() for y in years]
fig, ax = plt.subplots(figsize=(7.2, 3.4))
ax.bar(years, db, width=0.6, color=BLUE, label="Recherche en base", edgecolor="white", linewidth=1)
ax.bar(years, sb, width=0.6, bottom=db, color=ORANGE, label="Snowballing", edgecolor="white", linewidth=1)
for y, a, b in zip(years, db, sb):
    ax.text(y, a + b + 0.2, str(a + b), ha="center", va="bottom", color=TEXT, fontsize=9)
ax.set_xticks(years)
ax.set_ylabel("Nombre d'études")
ax.yaxis.grid(True, color=GRID); ax.set_axisbelow(True)
ax.set_ylim(0, max(a + b for a, b in zip(db, sb)) + 3)
ax.legend(frameon=False, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.0))
ax.set_title(f"Études primaires par année (N = {N})", loc="left", color=TEXT, fontsize=11)
save(fig, "fig1_annees.png")

# 2. Type de support x éditeur
pub_order = df.publisher.value_counts().index.tolist()
j = [((df.publisher == p) & (df.type == "journal")).sum() for p in pub_order]
c = [((df.publisher == p) & (df.type == "conference")).sum() for p in pub_order]
fig, ax = plt.subplots(figsize=(7.2, 2.8))
yy = range(len(pub_order))[::-1]
ax.barh(list(yy), c, color=BLUE, label="Conférence / atelier", height=0.6, edgecolor="white", linewidth=1)
ax.barh(list(yy), j, left=c, color=ORANGE, label="Revue", height=0.6, edgecolor="white", linewidth=1)
for y_, a, b in zip(yy, c, j):
    ax.text(a + b + 0.3, y_, str(a + b), va="center", color=TEXT, fontsize=9)
ax.set_yticks(list(yy)); ax.set_yticklabels(pub_order)
ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="lower right")
ax.set_title("Éditeur et type de support", loc="left", color=TEXT, fontsize=11)
save(fig, "fig2_supports.png")


# 3. Barres horizontales pour une facette
def hbar(col, title, name):
    data = count(col)[::-1]
    fig, ax = plt.subplots(figsize=(7.2, 0.42 * len(data) + 0.9))
    ax.barh([LABELS[col][k] for k, _ in data], [v for _, v in data], color=BLUE, height=0.6)
    for i, (_, v) in enumerate(data):
        ax.text(v + 0.3, i, f"{v} ({100 * v / N:.0f} %)", va="center", color=TEXT, fontsize=9)
    ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True)
    ax.set_xlim(0, max(v for _, v in data) * 1.25)
    ax.set_title(title, loc="left", color=TEXT, fontsize=11)
    save(fig, name)


hbar("paradigm", "QR1 - Paradigmes d'intégration étudiés (une étude peut en couvrir plusieurs)", "fig3_paradigmes.png")
hbar("decoupling", "QR2 - Stratégies de découplage / protection de la source", "fig4_decouplage.png")


# 4. Bubble charts (style Petersen)
def bubble(row_col, col_col, title, name):
    e = explode(row_col)
    e = e.assign(**{col_col: e[col_col].str.split("|")}).explode(col_col)
    rows = [k for k, _ in count(row_col)]
    cols = [k for k, _ in count(col_col)]
    m = Counter(zip(e[row_col], e[col_col]))
    fig, ax = plt.subplots(figsize=(1.0 * len(cols) + 3.2, 0.55 * len(rows) + 1.6))
    for (i, r), (k, cc) in product(enumerate(rows[::-1]), enumerate(cols)):
        v = m.get((r, cc), 0)
        if v:
            ax.scatter(k, i, s=160 + v * 75, color=BLUE, alpha=0.85, edgecolors="white", linewidths=2)
            ax.text(k, i, str(v), ha="center", va="center", fontsize=8.5,
                    color="white")
    ax.set_xticks(range(len(cols)))
    ax.set_xticklabels([LABELS[col_col][x] for x in cols], rotation=30, ha="right")
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([LABELS[row_col][x] for x in rows[::-1]])
    ax.set_xlim(-0.6, len(cols) - 0.4); ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.grid(True, color=GRID); ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(title, loc="left", color=TEXT, fontsize=11)
    save(fig, name)
    return rows, cols, m


bubble("paradigm", "quality", "Bubble chart - paradigme x attribut qualité évalué", "fig5_bubble_paradigme_qualite.png")
bubble("paradigm", "research_type", "Bubble chart - paradigme x type de recherche (Wieringa)", "fig6_bubble_paradigme_recherche.png")
hbar("quality", "QR3-QR5 - Attributs qualité étudiés ou évalués", "fig7_qualites.png")

# 5. Statistiques texte
lines = [f"# Statistiques (N = {N})", ""]
lines += [f"- Base : {(df.source == 'DB').sum()}, snowballing : {(df.source == 'SB').sum()}"]
lines += [f"- Revues : {(df.type == 'journal').sum()}, conférences : {(df.type == 'conference').sum()}"]
lines += [f"- 2017-2021 : {(df.year <= 2021).sum()}, 2022-2026 : {(df.year >= 2022).sum()}"]
lines += [f"- Compromis explicite (tradeoff=Y) : {(df.tradeoff == 'Y').sum()}"]
lines += [f"- Résumé disponible : {(df.abstract == 'Y').sum()}"]
for col in ["paradigm", "decoupling", "quality", "research_type", "contribution", "domain"]:
    lines += ["", f"## {col}"]
    if col in LABELS:
        lines += [f"- {LABELS[col][k]} : {v} ({100 * v / N:.0f} %)" for k, v in count(col)]
    else:
        lines += [f"- {k} : {v}" for k, v in df[col].value_counts().items()]
lines += ["", "## venues (top)"] + [f"- {k} : {v}" for k, v in df.venue.value_counts().head(10).items()]
lines += ["", "## Résilience (RES) par paradigme"]
e = explode("paradigm")
res = e[e.quality.str.split("|").apply(lambda q: "RES" in q)]
lines += [f"- {LABELS['paradigm'][k]} : {v}" for k, v in res.paradigm.value_counts().items()]
lines += ["", "## Types de recherche avec évaluation empirique (VAL+EVAL)"]
lines += [f"- {((df.research_type == 'VAL') | (df.research_type == 'EVAL')).sum()}"]
(ROOT / "data" / "stats.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
