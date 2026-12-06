"""Construit data/sms_extraction.xlsx à partir des fichiers TSV du dépôt."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
read = lambda f: pd.read_csv(D / f, sep="\t", dtype=str, keep_default_na=False)
prim, sdb, ssb, sec = (read(f) for f in ["primary_studies.tsv", "screening_db_search.tsv",
                                         "screening_snowballing.tsv", "secondary_studies.tsv"])
prim["year"] = prim["year"].astype(int)
for df in (sdb, ssb):
    if "year" in df: df["year"] = df["year"].astype(int)

F = "Arial"; HEAD = PatternFill("solid", fgColor="DDE7F5")
wb = Workbook()

def sheet(title, df, widths=None):
    ws = wb.create_sheet(title)
    ws.append(list(df.columns))
    for row in df.itertuples(index=False):
        ws.append(list(row))
    for c in ws[1]:
        c.font = Font(name=F, bold=True); c.fill = HEAD
    for row in ws.iter_rows(min_row=2):
        for c in row: c.font = Font(name=F)
    ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
    for i, col in enumerate(df.columns, 1):
        w = (widths or {}).get(col, min(max(len(col), df[col].astype(str).str.len().max()) + 2, 60))
        ws.column_dimensions[get_column_letter(i)].width = w
    return ws

# Lisez-moi
ws = wb.active; ws.title = "Lisez-moi"
lines = [
    ("Cartographie systématique - ponts d'intégration SI transactionnel / écosystème de données", True),
    ("Auteur : Rayen Ndiaye - M1 MIAGE, Université Paris Nanterre - décembre 2026", False),
    ("Source des données : API OpenAlex, requêtes exécutées le 6 décembre 2026 (voir search/search_log.md).", False),
    ("", False),
    ("Onglets", True),
    ("Etudes primaires : les 71 études retenues et leur classification (une ligne par étude).", False),
    ("Synthese : comptages calculés par formules à partir de l'onglet Etudes primaires.", False),
    ("Screening base : les 92 enregistrements retenus sur titre (sur 613) et la décision sur résumé.", False),
    ("Screening snowballing : les 169 candidats du snowballing et leur décision.", False),
    ("Etudes secondaires : les 18 études secondaires du tableau 1 du rapport.", False),
    ("", False),
    ("Codes de classification (plusieurs codes séparés par | dans paradigm, decoupling, quality)", True),
    ("paradigm : BATCH lots ETL/ELT, NRT ETL quasi temps réel, CDC capture des changements, EVENT événementiel, HTAP hybride / zero-ETL, VIRT intégration logique, MESH data mesh, API synchrone", False),
    ("decoupling : LOG lecture du journal, REPLICA réplica dédié, BUFFER file/broker, CQRS, ISOL isolation des ressources, DECENTR décentralisation, STRANGLER migration progressive, NONE aucune", False),
    ("quality : FRESH fraîcheur/latence, PERF débit/scalabilité, CONS cohérence, SRC impact source, RES résilience, COST coût, CPLX complexité/gouvernance", False),
    ("research_type (Wieringa et al., 2006) : SP solution, VAL validation, EVAL évaluation, PHIL philosophique, OPIN opinion, EXP retour d'expérience", False),
    ("contribution : ARCH architecture, SYS système/outil, BENCH benchmark, METH méthode, CONC conceptuelle, LESS leçons", False),
    ("tradeoff : Y si un compromis entre deux attributs est explicite ; abstract : Y si un résumé était disponible", False),
    ("", False),
    ("Codes de décision : IN:Sxx inclus, E-SCOPE hors périmètre, E-ENGINE moteur interne, E-ML apprentissage automatique, E-GOV gouvernance, E-INFO information insuffisante, E-KEYNOTE keynote/tutoriel, E-SEC étude secondaire, E-DUP doublon de version, E-VENUE forum hors périmètre", False),
]
for text, bold in lines:
    ws.append([text]); ws.cell(ws.max_row, 1).font = Font(name=F, bold=bold, size=12 if ws.max_row == 1 else 10)
ws.column_dimensions["A"].width = 150

sheet("Etudes primaires", prim, {"title": 70, "authors": 30, "venue": 22})
sheet("Screening base", sdb, {"title": 80, "venue": 40})
sheet("Screening snowballing", ssb, {"title": 80})
sheet("Etudes secondaires", sec, {"title": 70, "authors": 30})

# Synthese avec formules
s = wb.create_sheet("Synthese", 1)
N = len(prim) + 1  # dernière ligne de données
cols = {c: get_column_letter(i + 1) for i, c in enumerate(prim.columns)}
rng = lambda c: f"'Etudes primaires'!${cols[c]}$2:${cols[c]}${N}"
r = 1
def title(t):
    global r
    s.cell(r, 1, t).font = Font(name=F, bold=True, size=11); r += 1
    for j, h in enumerate(["Code", "Libellé", "Études", "Part"], 1):
        c = s.cell(r, j, h); c.font = Font(name=F, bold=True); c.fill = HEAD
    r += 1
def facet(col, items, multi=True):
    global r
    for code, label in items:
        s.cell(r, 1, code); s.cell(r, 2, label)
        if multi:
            f = f'=SUMPRODUCT(--ISNUMBER(SEARCH("|{code}|","|"&{rng(col)}&"|")))'
        else:
            f = f'=COUNTIF({rng(col)},"{code}")'
        s.cell(r, 3, f); s.cell(r, 4, f"=C{r}/$C$2").number_format = "0%"
        for j in range(1, 5): s.cell(r, j).font = Font(name=F)
        r += 1
    r += 1

s.cell(1, 1, "Total études primaires").font = Font(name=F, bold=True)
s.cell(2, 1, "N").font = Font(name=F); s.cell(2, 3, f"=COUNTA({rng('id')})").font = Font(name=F, bold=True)
r = 4
title("Origine"); facet("source", [("DB", "Recherche en base"), ("SB", "Snowballing")], multi=False)
title("Type de support"); facet("type", [("journal", "Revue"), ("conference", "Conférence / atelier")], multi=False)
title("Éditeur"); facet("publisher", [(p, p) for p in ["IEEE", "Springer", "ACM", "Elsevier", "CIDR"]], multi=False)
title("Année"); 
for y in range(2017, 2027):
    s.cell(r, 1, str(y)); s.cell(r, 2, "Année de publication")
    s.cell(r, 3, f"=COUNTIF({rng('year')},{y})"); s.cell(r, 4, f"=C{r}/$C$2").number_format = "0%"
    for j in range(1, 5): s.cell(r, j).font = Font(name=F)
    r += 1
r += 1
title("QR1 - Paradigme"); facet("paradigm", [("NRT", "ETL quasi temps réel"), ("EVENT", "Événementiel"), ("HTAP", "HTAP / zero-ETL"), ("BATCH", "Lots ETL/ELT"), ("CDC", "Capture des changements"), ("MESH", "Data mesh"), ("VIRT", "Intégration logique"), ("API", "Synchrone (API/SOA)")])
title("QR2 - Découplage"); facet("decoupling", [("NONE", "Aucune explicite"), ("LOG", "Lecture du journal"), ("BUFFER", "Tampon (file, broker)"), ("ISOL", "Isolation des ressources"), ("REPLICA", "Réplica dédié"), ("DECENTR", "Décentralisation"), ("CQRS", "CQRS / event sourcing"), ("STRANGLER", "Migration progressive")])
title("QR3-QR4 - Attributs qualité"); facet("quality", [("FRESH", "Fraîcheur / latence"), ("PERF", "Débit / scalabilité"), ("CPLX", "Complexité / gouvernance"), ("CONS", "Cohérence"), ("SRC", "Impact sur la source"), ("COST", "Coût"), ("RES", "Résilience")])
title("QR3 - Compromis explicite"); facet("tradeoff", [("Y", "Compromis explicite"), ("N", "Pas de compromis explicite")], multi=False)
title("QR5 - Type de recherche"); facet("research_type", [("VAL", "Validation"), ("PHIL", "Philosophique"), ("SP", "Proposition de solution"), ("EVAL", "Évaluation"), ("EXP", "Retour d'expérience"), ("OPIN", "Opinion")], multi=False)
title("QR5 - Contribution"); facet("contribution", [("SYS", "Système / outil"), ("ARCH", "Architecture"), ("BENCH", "Benchmark"), ("CONC", "Conceptuelle"), ("METH", "Méthode / algorithme"), ("LESS", "Leçons apprises")], multi=False)
s.cell(r, 1, "Les colonnes paradigm, decoupling et quality admettent plusieurs codes : leurs totaux dépassent N.").font = Font(name=F, italic=True)
for col, w in zip("ABCD", [14, 30, 10, 8]): s.column_dimensions[col].width = w

out = D / "sms_extraction.xlsx"; wb.save(out); print(out)
