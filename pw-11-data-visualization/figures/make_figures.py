"""PW11 figures: non-standard visualisations of the exam-platform research data.

Run from the repository root or this folder:  python3 pw-11-data-visualization/figures/make_figures.py
Inputs: ../data/literature_records.csv, ../data/experiment_results.csv (made by data/prepare_data.py)
"""
import re
import subprocess
from collections import Counter
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
OUT = HERE
# categorical palette (fixed order), text inks
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2"]
INK, INK2, LINE = "#191919", "#666666", "#c8c8c8"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": LINE,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False,
                     "figure.facecolor": "white", "savefig.facecolor": "white", "savefig.dpi": 200})

lit = pd.read_csv(DATA / "literature_records.csv")
exp = pd.read_csv(DATA / "experiment_results.csv")


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def dot(src, name):
    p = OUT / name
    subprocess.run(["dot", "-Tpng", "-Gdpi=200", "-o", str(p)], input=src.encode(), check=True)
    print("wrote", name)


# 1. process flowchart ---------------------------------------------------------------------------
dot("""digraph G { rankdir=TB; nodesep=0.5; ranksep=0.6; bgcolor=white; node [shape=box style="rounded,filled" fontname="DejaVu Sans"
 fontsize=11 color="#257de0" fillcolor="#eaf2fc" penwidth=1.4]; edge [color="#666666" arrowsize=0.7];
 a [label="1. Problem\\nexams break when\\nthe Internet drops"];
 b [label="2. Literature\\n544 records →\\n43 studies (PW8)"];
 c [label="3. Hypothesis\\nlocal log keeps\\nevery answer"];
 d [label="4. Design\\nlocal-first log,\\nhash chain, sync"];
 e [label="5. Build\\nVue PWA, Fastify,\\nPostgreSQL, LiveKit"];
 f [label="6. Experiment\\n31 runs, 1000 users"];
 q [shape=diamond style=filled fillcolor="#fff4e0" color="#f2a600" label="answers\\nlost?"];
 g [label="7. Analyse\\n& report"];
 h [label="Defects found (2)\\n→ fix proposed" fillcolor="#fdeee6" color="#f47230"];
 a->b->c->d->e->f->q; q->g [label=" no (0 of 143\\nconfirmed)" fontsize=9]; q->h [label=" yes" fontsize=9];
 h->e [style=dashed]; {rank=same; a; b; c; d;} {rank=same; e; f; q; g;} {rank=same; h;} }""", "fig01_process_flow.png")

# 2. conceptual framework -------------------------------------------------------------------------
dot("""digraph F { rankdir=LR; bgcolor=white; compound=true; fontname="DejaVu Sans";
 node [shape=box style="rounded,filled" fontname="DejaVu Sans" fontsize=10 penwidth=1.2];
 edge [color="#666666" arrowsize=0.7 fontname="DejaVu Sans" fontsize=9];
 subgraph cluster_iv { label="Independent variables (conditions)"; style="rounded"; color="#f47230";
  n1 [label="Network state\\n(online / slow / offline)" fillcolor="#fdeee6" color="#f47230"];
  n2 [label="Outage length\\n10–120 s" fillcolor="#fdeee6" color="#f47230"];
  n3 [label="Load\\n(concurrent users)" fillcolor="#fdeee6" color="#f47230"]; }
 subgraph cluster_m { label="Mechanisms of the system"; style="rounded"; color="#257de0";
  m1 [label="Local event log\\n(IndexedDB)" fillcolor="#eaf2fc" color="#257de0"];
  m2 [label="Hash chain + HMAC" fillcolor="#eaf2fc" color="#257de0"];
  m3 [label="Sync with backoff" fillcolor="#eaf2fc" color="#257de0"];
  m4 [label="On-device proctoring\\n→ risk fragments" fillcolor="#eaf2fc" color="#257de0"]; }
 subgraph cluster_dv { label="Outcomes (dependent variables)"; style="rounded"; color="#008a17";
  o1 [label="Answers lost" fillcolor="#e6f3e8" color="#008a17"];
  o2 [label="Delivery time T_d" fillcolor="#e6f3e8" color="#008a17"];
  o3 [label="Tampering detected" fillcolor="#e6f3e8" color="#008a17"];
  o4 [label="Fair decision by\\nhuman reviewer" fillcolor="#e6f3e8" color="#008a17"]; }
 mod [label="Moderators: device, browser,\\nregion (urban / rural)" shape=note fillcolor="#f4f4f4" color="#999999"];
 n1->m1; n2->m3; n3->m3; m1->o1; m3->o2; m2->o3; m4->o4; m1->m2 [style=dashed];
 mod->m3 [style=dotted]; }""", "fig02_conceptual_framework.png")

# 3. box plots ------------------------------------------------------------------------------------
fig, axs = plt.subplots(1, 2, figsize=(9, 3.6))
types = ["journal article", "conference paper", "preprint", "book chapter"]
d = lit[lit.has_abstract]
vals = [d[d.type == t].abstract_words.values for t in types]
bp = axs[0].boxplot(vals, orientation="horizontal", patch_artist=True, widths=0.55, medianprops={"color": INK},
                    flierprops={"marker": "o", "markersize": 3, "markerfacecolor": INK2, "markeredgecolor": "none"})
for p, c in zip(bp["boxes"], C):
    p.set_facecolor(c); p.set_alpha(0.75); p.set_edgecolor(c)
axs[0].set_yticks(range(1, 5), [f"{t}\n(n={len(v)})" for t, v in zip(types, vals)])
axs[0].set_xlim(0, 650)
nout = sum(int((v > 650).sum()) for v in vals)
axs[0].text(645, 4.45, f"{nout} outliers > 650 not shown", ha="right", fontsize=7, color=INK2)
axs[0].set_xlabel("Abstract length, words"); axs[0].set_title("a) Abstract length by publication type", loc="left")
grp = {"Included in PW8 review": lit[lit.included_pw8], "Not included": lit[~lit.included_pw8]}
v2 = [np.log10(g.cited_by.dropna() + 1).values for g in grp.values()]
bp = axs[1].boxplot(v2, orientation="horizontal", patch_artist=True, widths=0.55, medianprops={"color": INK},
                    flierprops={"marker": "o", "markersize": 3, "markerfacecolor": INK2, "markeredgecolor": "none"})
for p, c in zip(bp["boxes"], [C[5], C[6]]):
    p.set_facecolor(c); p.set_alpha(0.75); p.set_edgecolor(c)
axs[1].set_yticks([1, 2], [f"{k}\n(n={len(v)})" for k, v in zip(grp, v2)])
axs[1].set_xticks([0, 1, 2, 3], ["0", "9", "99", "999"]); axs[1].set_xlabel("Citations (log scale)")
axs[1].set_title("b) Citations: reviewed vs other records", loc="left")
fig.tight_layout(); save(fig, "fig03_boxplots.png")

# 4. correlation heatmap --------------------------------------------------------------------------
num = pd.DataFrame({"Year": lit.year, "Authors": lit.n_authors, "log Citations": np.log10(lit.cited_by + 1),
                    "Abstract words": lit.abstract_words.where(lit.has_abstract), "Title words": lit.title_words,
                    "Has DOI": lit.has_doi.astype(int), "Open access": lit.open_access.astype(int),
                    "KZ author": lit.kz_author.astype(int), "Included PW8": lit.included_pw8.astype(int)})
corr = num.corr(method="spearman")
fig, ax = plt.subplots(figsize=(6.4, 5.2))
mask = np.triu(np.ones_like(corr, dtype=bool), 1)
im = ax.imshow(np.ma.array(corr, mask=mask), cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(len(corr)), corr.columns, rotation=40, ha="right"); ax.set_yticks(range(len(corr)), corr.columns)
for i in range(len(corr)):
    for j in range(i + 1):
        v = corr.iloc[i, j]
        ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=7, color="white" if abs(v) > 0.55 else INK)
for s in ax.spines.values():
    s.set_visible(False)
cb = fig.colorbar(im, ax=ax, shrink=0.7); cb.set_label("Spearman ρ"); cb.outline.set_visible(False)
save(fig, "fig04_correlation_heatmap.png")

# 5. color-coded comparison table -----------------------------------------------------------------
rows = [("Proctorio", "±–+––"), ("Respondus Monitor", "––+––"), ("ExamSoft Examplify", "–++–±"),
        ("Inspera", "±+±–±"), ("Moodle App", "±+–––"), ("TestReach", "–±±––"),
        ("Platonus + Examus", "±–+––"), ("ProctorEdu", "+–+––"), ("OES", "+–+––"),
        ("Proctor SU", "±–+––"), ("This system", "+++++")]  # team article, Table 1


def parse(s):
    return list(s)


crit = ["K1 Browser only", "K2 Works offline", "K3 Proctoring", "K4 Oral exam", "K5 Tamper detection"]
col = {"+": "#8fd19e", "±": "#ffe08a", "–": "#f4b6a6"}
score = {"+": 1, "±": 0.5, "–": 0}
fig, ax = plt.subplots(figsize=(8, 4.6))
for i, (name, s) in enumerate(rows):
    marks = parse(s)
    assert len(marks) == 5, (name, marks)
    y = len(rows) - 1 - i
    for j, m in enumerate(marks):
        ax.add_patch(plt.Rectangle((j + 0.04, y + 0.06), 0.92, 0.88, color=col[m], lw=0))
        ax.text(j + 0.5, y + 0.5, m, ha="center", va="center", fontsize=12, color=INK)
    tot = sum(score[m] for m in marks)
    ax.text(5.25, y + 0.5, f"{tot:g}/5", va="center", fontsize=9, color=INK, weight="bold" if name == "This system" else None)
    ax.text(-0.1, y + 0.5, name, ha="right", va="center", fontsize=9, weight="bold" if name == "This system" else None)
for j, c in enumerate(crit):
    ax.text(j + 0.5, len(rows) + 0.15, c.replace(" ", "\n"), ha="center", va="bottom", fontsize=8)
ax.text(5.25, len(rows) + 0.15, "Score", ha="left", va="bottom", fontsize=8)
ax.set_xlim(-2.6, 6); ax.set_ylim(-0.9, len(rows) + 1.2); ax.axis("off")
for k, (m, lab) in enumerate([("+", "yes"), ("±", "partly"), ("–", "no / not stated")]):
    ax.add_patch(plt.Rectangle((k * 1.6, -0.8), 0.3, 0.4, color=col[m], lw=0))
    ax.text(k * 1.6 + 0.4, -0.6, lab, va="center", fontsize=8)
save(fig, "fig05_comparison_table.png")

# 6. dumbbell (delivery time min–max) -------------------------------------------------------------
e = exp[exp.td_min_ms.notna() & (exp.scenario != "S10")].iloc[::-1].reset_index(drop=True)
fig, ax = plt.subplots(figsize=(8, 3.6))
for i, r in e.iterrows():
    ax.plot([r.td_min_ms, r.td_max_ms], [i, i], color=LINE, lw=2, zorder=1)
    ax.scatter([r.td_min_ms], [i], s=55, color=C[0], zorder=2, edgecolor="white", linewidth=1.5)
    ax.scatter([r.td_max_ms], [i], s=55, color=C[1], zorder=2, edgecolor="white", linewidth=1.5)
    ax.text(r.td_max_ms * 1.12, i, f"{int(r.td_min_ms)}–{int(r.td_max_ms)} ms", va="center", fontsize=8, color=INK2)
ax.set_xscale("log"); ax.set_xlim(25, 80000)
ax.set_yticks(range(len(e)), [f"{s}  {d}" for s, d in zip(e.scenario, e.description)])
ax.set_xlabel("Time after the connection returns, ms (log scale)")
ax.axvline(1000, color=INK2, lw=0.8, ls=":"); ax.text(1050, len(e) - 0.4, "1 s", fontsize=8, color=INK2)
ax.scatter([], [], color=C[0], label="minimum"); ax.scatter([], [], color=C[1], label="maximum")
ax.legend(frameon=False, loc="lower right", fontsize=8)
save(fig, "fig06_dumbbell_delivery.png")

# 7. visual abstract + timeline -------------------------------------------------------------------
fig = plt.figure(figsize=(9, 5.2))
ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 60)
ax.text(50, 57, "Exam platform for unstable Internet — visual abstract", ha="center", fontsize=14, weight="bold")
ax.text(50, 53.3, "Local-first exam client: answers are written to the device first, signed into a hash chain, "
        "and sent when the network returns", ha="center", fontsize=9, color=INK2)
cards = [("0 of 143", "confirmed offline\nanswers lost", C[5]),
         ("≤ 295 ms", "delivery after the\nnetwork returns (S1–S4)", C[0]),
         ("11–31 ms", "local save of an\nanswer (IndexedDB)", C[2]),
         ("3 / 3", "tampering attempts\ndetected", C[6]),
         ("1000", "simulated users,\nmedian 44 ms, p95 746 ms", C[1])]
for k, (big, small, c) in enumerate(cards):
    x = 2 + k * 19.6
    ax.add_patch(FancyBboxPatch((x, 30), 17.6, 19, boxstyle="round,pad=0,rounding_size=1.5", fc="white", ec=c, lw=2))
    ax.text(x + 8.8, 42.5, big, ha="center", fontsize=17, weight="bold", color=INK)
    ax.text(x + 8.8, 35, small, ha="center", va="center", fontsize=8, color=INK2)
    ax.add_patch(plt.Rectangle((x, 47.6), 17.6, 1.4, color=c, lw=0))
# timeline of the field
ev = [(2013, "KZ Law 94-V\non personal data"), (2016, "First invigilated\nonline exam trials"),
      (2020, "COVID-19: mass\nremote exams"), (2021, "Ethics of online\nproctoring (Coghlan)"),
      (2022, "Proctoring software\naudits (Burgess)"), (2024, "EU AI Act:\neducation = high risk"),
      (2026, "This project:\nlocal-first exams")]
x0, x1 = 6, 94
xs = lambda y: x0 + (y - 2013) / (2026 - 2013) * (x1 - x0)
ax.plot([x0, x1], [14, 14], color=LINE, lw=3)
for k, (y, t) in enumerate(ev):
    c = C[1] if y == 2026 else C[0]
    ax.scatter(xs(y), 14, s=90, color=c, zorder=3, edgecolor="white", linewidth=2)
    up = k % 2 == 0
    ax.plot([xs(y), xs(y)], [14, 19 if up else 9], color=LINE, lw=1)
    ax.text(xs(y), 20 if up else 8, t, ha="center", va="bottom" if up else "top", fontsize=7.5, color=INK)
    ax.text(xs(y), 15.6 if not up else 12.2, str(y), ha="center", va="center", fontsize=7.5, color=INK2, weight="bold")
ax.text(2, 26, "Timeline of the field", fontsize=10, weight="bold")
save(fig, "fig07_visual_abstract.png")

# 8. geographic map -------------------------------------------------------------------------------
try:
    import geopandas as gpd
    import pycountry
    world = gpd.read_file(gpd.datasets.get_path("naturalearth_lowres"))
    fix = {"France": "FRA", "Norway": "NOR", "Kosovo": "XKX"}
    world["iso3"] = [fix.get(n, a) for n, a in zip(world.name, world.iso_a3)]
    cnt = Counter(x for s in lit.countries if s != "n/r" for x in s.split(","))
    iso3 = {}
    for a2, n in cnt.items():
        c = pycountry.countries.get(alpha_2=a2)
        if c:
            iso3[c.alpha_3] = iso3.get(c.alpha_3, 0) + n
    world["n"] = world.iso3.map(iso3).fillna(0)
    world = world[world.name != "Antarctica"]
    fig, ax = plt.subplots(figsize=(10, 5))
    world.plot(ax=ax, color="#f0f0f0", edgecolor="white", linewidth=0.4)
    has = world[world.n > 0]
    has.plot(ax=ax, column=np.log10(has.n), cmap="Blues", vmin=-0.3, vmax=2.1, edgecolor="white", linewidth=0.4)
    kz = world[world.iso3 == "KAZ"]
    kz.boundary.plot(ax=ax, color=C[1], linewidth=1.8)
    cx, cy = kz.geometry.centroid.iloc[0].x, kz.geometry.centroid.iloc[0].y
    ax.annotate(f"Kazakhstan: {iso3.get('KAZ', 0)} records", (cx, cy), (cx + 25, cy + 22), fontsize=9,
                color=INK, arrowprops={"arrowstyle": "-", "color": C[1]})
    for code in ["IND", "USA", "IDN"]:
        g = world[world.iso3 == code]
        p = g.geometry.representative_point().iloc[0]
        ax.text(p.x, p.y, str(int(iso3[code])), ha="center", va="center", fontsize=8, color="white", weight="bold")
    ax.axis("off")
    sm = plt.cm.ScalarMappable(cmap="Blues", norm=plt.Normalize(-0.3, 2.1))
    cb = fig.colorbar(sm, ax=ax, shrink=0.5, orientation="horizontal", pad=0.02, aspect=40)
    cb.set_ticks([0, 1, 2], labels=["1", "10", "100"]); cb.set_label("Records with an author from the country (log scale)")
    cb.outline.set_visible(False)
    save(fig, "fig08_map.png")
except Exception as ex:  # geopandas optional
    print("map skipped:", ex)

# 9. concept co-occurrence network ----------------------------------------------------------------
import networkx as nx
CONCEPTS = {
    "online exam": r"online exam|e-exam|online assessment|computer-based (test|exam)",
    "proctoring": r"proctor|invigilat",
    "cheating": r"cheat|dishonest|misconduct|integrity",
    "face / gaze": r"\bfac(e|es|ial)\b|gaze|\beyes?\b|head pose",
    "deep learning": r"deep learning|cnn|neural network|yolo",
    "privacy": r"privacy|surveillance",
    "connectivity": r"internet|bandwidth|connectivity|offline|network (connection|failure|outage|disruption|instabilit|issue|problem)|unstable connection|connection (loss|drop|failure)",
    "students' perception": r"perception|attitude|satisfaction|anxiety",
    "fairness / bias": r"\bfair(ness)?\b|\bbias|discriminat|equit",
    "blockchain / hash": r"blockchain|hash|tamper|ledger",
    "mobile / app": r"mobile|smartphone|android|\bapps?\b",
    "COVID-19": r"covid|pandemic",
    "audio / speech": r"audio|speech|voice",
    "browser lockdown": r"lockdown|safe exam browser|secure browser",
}
docs = (lit.title.fillna("") + " " + lit.abstract.fillna("")).str.lower()
pres = pd.DataFrame({k: docs.str.contains(v, regex=True, flags=re.I) for k, v in CONCEPTS.items()})
G = nx.Graph()
for k in CONCEPTS:
    G.add_node(k, n=int(pres[k].sum()))
for a, b in combinations(CONCEPTS, 2):
    w = int((pres[a] & pres[b]).sum())
    if w >= 8:
        G.add_edge(a, b, w=w)
pos = nx.circular_layout(sorted(G.nodes, key=lambda n: -G.nodes[n]["n"]))
pos = nx.spring_layout(G, pos=pos, k=2.2, seed=7, weight=None, iterations=30)
fig, ax = plt.subplots(figsize=(9, 6.2))
ws = np.array([G[u][v]["w"] for u, v in G.edges])
nx.draw_networkx_edges(G, pos, ax=ax, width=0.4 + 4 * ws / ws.max(), edge_color=LINE, alpha=0.9)
gap = {"connectivity", "blockchain / hash"}
ncol = [C[1] if n in gap else C[0] for n in G.nodes]
nx.draw_networkx_nodes(G, pos, ax=ax, node_size=[40 + 4 * G.nodes[n]["n"] for n in G.nodes], node_color=ncol,
                       edgecolors="white", linewidths=1.5, alpha=0.9)
for n, (x, y) in pos.items():
    ax.text(x, y - 0.09, f"{n} ({G.nodes[n]['n']})", ha="center", va="top", fontsize=8, color=INK,
            bbox={"fc": "white", "ec": "none", "alpha": 0.8, "pad": 0.5})
ax.scatter([], [], color=C[0], label="other topics"); ax.scatter([], [], color=C[1], label="core topics of this project")
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 0), ncol=2, fontsize=8); ax.axis("off")
ax.margins(0.08)
save(fig, "fig09_concept_network.png")
pres.sum().to_csv(DATA / "concept_counts.csv", header=["records"])

# 10. interactive dashboard (Plotly, offline HTML) ------------------------------------------------
try:
    import plotly.graph_objects as go
    from plotly.subplots import make_subplots
    yt = lit.groupby(["year", "type"]).size().unstack(fill_value=0)
    db = make_subplots(rows=2, cols=2, subplot_titles=("Records per year by type (click legend to filter)",
                                                       "Delivery time after reconnect, ms",
                                                       "Concepts in titles and abstracts",
                                                       "Citations vs authors (hover for title)"),
                       vertical_spacing=0.14, horizontal_spacing=0.1)
    for k, t in enumerate(types + ["review"]):
        if t in yt:
            db.add_trace(go.Scatter(x=yt.index, y=yt[t], name=t, stackgroup="one", line={"color": C[k], "width": 1}),
                         1, 1)
    for _, r in exp.dropna(subset=["td_min_ms"]).iterrows():
        db.add_trace(go.Scatter(x=[r.td_min_ms, r.td_max_ms], y=[r.scenario] * 2, mode="lines+markers",
                                marker={"size": 9, "color": [C[0], C[1]]}, line={"color": LINE},
                                name=r.description, showlegend=False,
                                hovertemplate=f"{r.scenario} {r.description}<br>%{{x}} ms<extra></extra>"), 1, 2)
    db.update_xaxes(type="log", row=1, col=2)
    cc = pres.sum().sort_values()
    db.add_trace(go.Bar(x=cc.values, y=cc.index, orientation="h", marker_color=C[0], showlegend=False,
                        hovertemplate="%{y}: %{x} records<extra></extra>"), 2, 1)
    s = lit.dropna(subset=["cited_by"])
    db.add_trace(go.Scatter(x=s.n_authors, y=s.cited_by + 1, mode="markers", showlegend=False,
                            marker={"size": 6, "color": np.where(s.included_pw8, C[1], C[0]), "opacity": 0.6},
                            text=s.title.str.slice(0, 80), hovertemplate="%{text}<br>%{x} authors, %{y} cit.+1<extra></extra>"),
                  2, 2)
    db.update_yaxes(type="log", row=2, col=2)
    db.update_layout(template="simple_white", height=820, width=1300, title="PW11 — exam-platform research dashboard",
                     font={"family": "DejaVu Sans"}, legend={"orientation": "h", "y": 1.08})
    html = OUT / "fig10_dashboard.html"
    db.write_html(html, include_plotlyjs=True, full_html=True)
    print("wrote", html.name)
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            exe = next(iter(sorted(Path("/opt/pw-browsers").glob("chromium-*/chrome-linux64/chrome"))), None)
            b = p.chromium.launch(executable_path=str(exe) if exe else None); pg = b.new_page(viewport={"width": 1320, "height": 860})
            pg.goto(html.resolve().as_uri()); pg.wait_for_timeout(1500)
            pg.screenshot(path=str(OUT / "fig10_dashboard.png")); b.close()
        print("wrote fig10_dashboard.png")
    except Exception as ex:
        print("dashboard screenshot skipped:", ex)
except ImportError as ex:
    print("plotly missing:", ex)

# 11. project journey map -------------------------------------------------------------------------
stages = ["Prepare\nexam", "Start\nattempt", "Network\ndrops", "Work\noffline", "Reconnect\n& sync", "Submit", "Review &\ndecision"]
actor = {"Student": ["Gets link, checks\ncamera on phone", "Opens exam in\nbrowser (PWA)", "Sees 'offline'\nbadge, no penalty",
                     "Keeps answering;\nsaved in 11–31 ms", "Badge turns green;\nanswers sent", "Submits; gets\nreceipt hash", "Sees result"],
         "System": ["Preloads questions\nto the device", "Creates attempt,\nper-attempt key", "Detects state in\n800 ms / 3 failures",
                    "Appends to local\nhash-chained log", "Backoff 1–30 s,\nserver checks chain", "Seals log,\nappend-only", "Shows risk fragments,\nnot raw video"],
         "Teacher": ["Creates exam,\nchooses mode", "Monitors live\n(classroom hub)", "Sees 'network'\nnot 'violation'",
                     "—", "Sees answers\narrive", "—", "Human decides;\nrecord kept"]}
feel = [0, 1, -2, -0.5, 1.5, 2, 1]
fig, ax = plt.subplots(figsize=(11, 6))
ax.set_xlim(-1.4, len(stages)); ax.set_ylim(-3.2, 4.4); ax.axis("off")
for i, s in enumerate(stages):
    ax.add_patch(FancyBboxPatch((i + 0.04, 3.55), 0.92, 0.7, boxstyle="round,pad=0,rounding_size=0.08", fc=C[0], ec="none"))
    ax.text(i + 0.5, 3.9, s, ha="center", va="center", color="white", fontsize=8.5, weight="bold")
for r, (who, txt) in enumerate(actor.items()):
    y = 2.7 - r * 1.05
    ax.text(-0.1, y, who, ha="right", va="center", fontsize=9, weight="bold")
    for i, t in enumerate(txt):
        ax.add_patch(FancyBboxPatch((i + 0.04, y - 0.45), 0.92, 0.9, boxstyle="round,pad=0,rounding_size=0.06",
                                    fc="#f6f8fb", ec=LINE, lw=0.6))
        ax.text(i + 0.5, y, t, ha="center", va="center", fontsize=7, color=INK)
yb = -1.9
ax.text(-0.1, yb, "Student\nfeeling", ha="right", va="center", fontsize=9, weight="bold")
ax.axhline(yb, xmin=0.13, color=LINE, lw=0.6, ls=":")
xs_ = np.arange(len(stages)) + 0.5
ys_ = yb + np.array(feel) * 0.45
ax.plot(xs_, ys_, color=INK2, lw=1.2)
for x, y, f in zip(xs_, ys_, feel):
    ax.scatter(x, y, s=120, color=C[5] if f > 0 else (C[1] if f < 0 else C[3]), edgecolor="white", linewidth=1.5, zorder=3)
ax.text(2.5, ys_[2] - 0.35, "pain point:\nfear of losing answers", ha="center", va="top", fontsize=7.5, color=C[1])
save(fig, "fig11_journey_map.png")

# 12. literature map (treemap) --------------------------------------------------------------------
import squarify
inc = lit[lit.included_pw8]
th = {"T1": "T1 Connectivity as a\nbarrier (RQ1)", "T2": "T2 Less network-\ndependent proctoring",
      "T3": "T3 Exam continuity\nwithout network", "T4": "T4 Tamper-evident\nexam records"}
grp = inc.groupby(["pw8_theme", "type"]).size().reset_index(name="n")
grp = grp.sort_values(["pw8_theme", "n"], ascending=[True, False])
tc = {"T1": C[0], "T2": C[2], "T3": C[1], "T4": C[6]}
fig, ax = plt.subplots(figsize=(9, 5))
tot = inc.pw8_theme.value_counts()
rects = squarify.squarify(squarify.normalize_sizes([tot[t] for t in th], 100, 60), 0, 0, 100, 60)
for t, r in zip(th, rects):
    sub = grp[grp.pw8_theme == t]
    inner = squarify.squarify(squarify.normalize_sizes(list(sub.n), r["dx"], r["dy"] - 7), r["x"], r["y"], r["dx"], r["dy"] - 7)
    for (_, s), q in zip(sub.iterrows(), inner):
        ax.add_patch(plt.Rectangle((q["x"], q["y"]), q["dx"], q["dy"], fc=tc[t], ec="white", lw=2,
                                   alpha=0.55 + 0.45 * (s.type == "journal article")))
        if q["dx"] > 9 and q["dy"] > 5:
            ax.text(q["x"] + q["dx"] / 2, q["y"] + q["dy"] / 2, f"{s.type}\n{s.n}", ha="center", va="center", fontsize=7.5, color=INK)
    ax.add_patch(plt.Rectangle((r["x"], r["y"] + r["dy"] - 7), r["dx"], 7, fc="white", ec="white", lw=2))
    ax.text(r["x"] + 1, r["y"] + r["dy"] - 3.5, f"{t} · {tot[t]} studies", va="center", fontsize=8.5,
            weight="bold", color=tc[t])
ax.set_xlim(0, 100); ax.set_ylim(-7, 60); ax.axis("off")
lab = [v.replace("-" + chr(10), "-").replace(chr(10), " ") for v in th.values()]
ax.text(0, -2, "   ".join(lab[:2]), fontsize=7.5, color=INK2)
ax.text(0, -5, "   ".join(lab[2:]) + "   (darker tile = journal article)", fontsize=7.5, color=INK2)
save(fig, "fig12_literature_treemap.png")
