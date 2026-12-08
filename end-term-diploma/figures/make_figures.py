"""End-of-term (diploma chapter 1) figures. White background, no grid, no bar/line/pie/scatter/histogram.

Data: ../../pw-11-data-visualization/data/*.csv (cleaned literature records, experiment results),
      ../../pw-08-systematic-review/search/extraction.json (43 reviewed studies).
Run:  python3 end-term-diploma/figures/make_figures.py
"""
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
lit = pd.read_csv(ROOT / "pw-11-data-visualization/data/literature_records.csv")
exp = pd.read_csv(ROOT / "pw-11-data-visualization/data/experiment_results.csv")
ext = json.loads((ROOT / "pw-08-systematic-review/search/extraction.json").read_text())

C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2"]
INK, INK2, LINE = "#191919", "#666666", "#c8c8c8"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": LINE, "axes.grid": False,
                     "axes.spines.top": False, "axes.spines.right": False, "xtick.color": INK2, "ytick.color": INK2,
                     "figure.facecolor": "white", "axes.facecolor": "white", "savefig.dpi": 200})


def save(fig, name):
    fig.savefig(HERE / name, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name)


def shot(html_path, png_name, w=1000, h=620):
    """Render a Plotly HTML file to PNG with the pre-installed Chromium."""
    from playwright.sync_api import sync_playwright
    exe = next(iter(sorted(Path("/opt/pw-browsers").glob("chromium-*/chrome-linux64/chrome"))), None)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=str(exe) if exe else None)
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
        pg.goto(html_path.resolve().as_uri()); pg.wait_for_timeout(1200)
        pg.screenshot(path=str(HERE / png_name)); b.close()
    print("wrote", png_name)


# Fig 1. Bullet chart: measured results against the project's targets -------------------------------
metrics = [  # name, measured, target, poor-zone upper bound, unit
    ("Confirmed answers lost", 0, 0, 3, "answers"),
    ("Delivery after reconnect, max S1–S4", 0.295, 10, 30, "s"),
    ("UI confirmation, max S1–S4", 0.302, 10, 30, "s"),
    ("Local save time, p95", 28, 100, 300, "ms"),
    ("API response p95 at 1 000 users", 746, 1000, 3000, "ms"),
    ("Tamper detection rate", 100, 100, 100, "%"),
]
fig, axs = plt.subplots(len(metrics), 1, figsize=(8, 4.4))
for ax, (n, v, t, hi, u) in zip(axs, metrics):
    if u == "%":
        bands = [(0, 50, "#eeeeee"), (50, 90, "#dddddd"), (90, 100, "#cccccc")]
        good = v >= t
    else:
        bands = [(0, t, "#cccccc"), (t, hi * 0.6, "#dddddd"), (hi * 0.6, hi, "#eeeeee")]
        good = v <= t
    for a, b, c in bands:
        ax.barh(0, b - a, left=a, height=0.9, color=c, lw=0)
    ax.barh(0, max(v, hi * 0.004), height=0.3, color=C[5] if good else C[1], lw=0)
    ax.plot([t, t], [-0.4, 0.4], color=INK, lw=2)
    ax.set_xlim(0, hi); ax.set_yticks([]); ax.spines["left"].set_visible(False)
    ax.tick_params(axis="x", labelsize=7)
    ax.text(-0.01, 0, n, transform=ax.get_yaxis_transform(), ha="right", va="center", fontsize=8)
    ax.text(1.01, 0, f"{v:g} {u}  (target {'≥' if u == '%' else '≤'} {t:g})", transform=ax.get_yaxis_transform(),
            va="center", fontsize=7.5, color=INK2)
fig.subplots_adjust(hspace=0.9, left=0.3, right=0.78)
save(fig, "fig01_bullet_targets.png")

# Fig 2. Violin plot: publication year by publication type --------------------------------------------
types = ["journal article", "conference paper", "preprint", "book chapter", "review"]
data = [lit[lit.type == t].year.values for t in types]
fig, ax = plt.subplots(figsize=(8, 3.6))
parts = ax.violinplot(data, positions=range(len(types)), showmedians=True, widths=0.8)
for b, c in zip(parts["bodies"], C):
    b.set_facecolor(c); b.set_edgecolor(c); b.set_alpha(0.6)
for k in ("cmedians", "cmins", "cmaxes", "cbars"):
    parts[k].set_color(INK); parts[k].set_linewidth(0.8)
ax.set_xticks(range(len(types)), [f"{t}\n(n={len(d)})" for t, d in zip(types, data)])
ax.set_ylabel("Publication year")
save(fig, "fig02_violin_years.png")

# Fig 3. Stream graph: records per year by type -------------------------------------------------------
yt = lit.groupby(["year", "type"]).size().unstack(fill_value=0).reindex(columns=types, fill_value=0)
yt = yt.reindex(range(2015, 2027), fill_value=0)
x = np.linspace(yt.index.min(), yt.index.max(), 200)
ys = [np.interp(x, yt.index, yt[t].values) for t in types]
fig, ax = plt.subplots(figsize=(8, 3.8))
ax.stackplot(x, ys, baseline="sym", colors=C[:5], alpha=0.85, labels=types, edgecolor="white", linewidth=0.6)
ax.set_yticks([]); ax.spines["left"].set_visible(False)
ax.set_xticks(range(2015, 2027, 1)); ax.tick_params(axis="x", labelsize=7.5)
ax.legend(frameon=False, ncol=5, fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.1))
ax.annotate("COVID-19: move to remote exams\n(19 records in 2020)", (2020, 10), (2015.3, 45), fontsize=7.5, color=INK2,
            arrowprops={"arrowstyle": "-", "color": LINE})
ax.annotate("136 records in 2025", (2025, 68), (2021.6, 62), fontsize=7.5, color=INK2,
            arrowprops={"arrowstyle": "-", "color": LINE})
save(fig, "fig03_stream_records.png")

# Fig 4. Bubble chart: countries — records, median year, citations ------------------------------------
rows = []
for code in ["IN", "US", "ID", "AU", "CN", "MY", "KZ"]:
    sub = lit[lit.countries.fillna("").str.split(",").map(lambda s: code in s)]
    rows.append((code, len(sub), sub.year.median(), sub.cited_by.fillna(0).sum()))
cb = pd.DataFrame(rows, columns=["country", "records", "median_year", "citations"])
fig, ax = plt.subplots(figsize=(7.6, 4))
for i, r in cb.iterrows():
    c = C[1] if r.country == "KZ" else C[0]
    ax.scatter(r.records, r.median_year, s=120 + r.citations * 2.2, color=c, alpha=0.55, edgecolor="white", linewidth=1.5)
    off = {"MY": (-0.17, 0.35), "CN": (0.15, -0.45)}.get(r.country, (0, 0))
    ax.text(r.records * 10 ** off[0] if off[0] else r.records, r.median_year + off[1], f"{r.country}\n{int(r.records)} rec., {int(r.citations)} cit.", ha="center", va="center", fontsize=7, color=INK)
ax.set_xscale("log"); ax.set_xlim(3, 250); ax.set_ylim(2021.3, 2026.2)
ax.set_xticks([5, 10, 20, 50, 100, 200], ["5", "10", "20", "50", "100", "200"])
ax.set_xlabel("Records with an author from the country (log scale)"); ax.set_ylabel("Median publication year")
ax.text(3.3, 2025.9, "bubble area = total citations", fontsize=7.5, color=INK2)
save(fig, "fig04_bubble_countries.png")

# Fig 5. Sunburst: reviewed studies by theme and strength of evidence (Plotly) ------------------------
import plotly.graph_objects as go
tn = {"T1": "T1 Connectivity<br>as a barrier", "T2": "T2 Less network-<br>dependent proctoring",
      "T3": "T3 Exam continuity<br>without network", "T4": "T4 Tamper-evident<br>records"}
tc = {"T1": C[0], "T2": C[2], "T3": C[1], "T4": C[6]}
cnt = Counter((s["theme"], s["evidence"]) for s in ext)
ids, labels, parents, values, colors = ["all"], ["43 studies"], [""], [len(ext)], ["#ffffff"]
for t in tn:
    ids.append(t); labels.append(tn[t]); parents.append("all"); values.append(sum(v for (a, _), v in cnt.items() if a == t)); colors.append(tc[t])
    for (a, ev), v in sorted(cnt.items()):
        if a == t:
            ids.append(f"{t}/{ev}"); labels.append(f"{ev.replace(' / ', '/<br>')}<br>{v}"); parents.append(t); values.append(v); colors.append(tc[t])
sb = go.Figure(go.Sunburst(ids=ids, labels=labels, parents=parents, values=values, branchvalues="total",
                           marker={"colors": colors, "line": {"color": "white", "width": 2}},
                           insidetextorientation="horizontal", textfont={"family": "DejaVu Sans", "size": 15}))
sb.update_layout(margin={"t": 5, "l": 5, "r": 5, "b": 5}, paper_bgcolor="white", width=740, height=740)
sb.update_traces(opacity=0.9)
h = HERE / "fig05_sunburst.html"; sb.write_html(h, include_plotlyjs=True); shot(h, "fig05_sunburst.png", 760, 760)

# Fig 6. Sankey: the PRISMA selection as a flow -------------------------------------------------------
nodes = ["OpenAlex (507)", "arXiv (37)", "Records (544)", "Duplicates (31)", "Screened (513)", "No abstract (48)",
         "Keyword rules not met (357)", "Assessed (108)", "E1 not online exams (17)", "E2 no connectivity /<br>integrity (41)",
         "E3 not a study / repeat (7)", "Included (43)", "T1 (16)", "T2 (12)", "T3 (5)", "T4 (10)"]
links = [(0, 2, 507), (1, 2, 37), (2, 3, 31), (2, 4, 513), (4, 5, 48), (4, 6, 357), (4, 7, 108), (7, 8, 17),
         (7, 9, 41), (7, 10, 7), (7, 11, 43), (11, 12, 16), (11, 13, 12), (11, 14, 5), (11, 15, 10)]
ncol = [C[0], C[0], C[0], LINE, C[0], LINE, LINE, C[0], LINE, LINE, LINE, C[5], C[0], C[2], C[1], C[6]]
sk = go.Figure(go.Sankey(arrangement="snap", node={"label": nodes, "color": ncol, "pad": 14, "thickness": 14,
                                                   "line": {"color": "white", "width": 0}},
                         link={"source": [a for a, _, _ in links], "target": [b for _, b, _ in links],
                               "value": [v for *_, v in links], "color": "rgba(160,170,185,0.35)"}))
sk.update_layout(font={"family": "DejaVu Sans", "size": 14, "color": INK}, paper_bgcolor="white",
                 margin={"t": 10, "l": 10, "r": 10, "b": 10}, width=1000, height=520)
h = HERE / "fig06_sankey_prisma.html"; sk.write_html(h, include_plotlyjs=True); shot(h, "fig06_sankey_prisma.png", 1000, 520)

# Fig 7. Parallel coordinates: analogues on the five criteria -----------------------------------------
an = [("Proctorio", "F", "±–+––"), ("Respondus Monitor", "F", "––+––"), ("ExamSoft Examplify", "F", "–++–±"),
      ("Inspera", "F", "±+±–±"), ("Moodle App", "F", "±+–––"), ("TestReach", "F", "–±±––"),
      ("ProctorEdu", "F", "+–+––"), ("Platonus + Examus", "KZ", "±–+––"), ("OES", "KZ", "+–+––"),
      ("Proctor SU", "KZ", "±–+––"), ("UNT (NTC)", "KZ", "––+––"), ("Q-Vision", "KZ", "––+––"), ("BlockchainStudy.kz", "KZ", "––+–±"),
      ("Proposed system", "P", "+++++")]
val = {"+": 1, "±": 0.5, "–": 0}
crit = ["K1 Browser\nonly", "K2 Works\noffline", "K3 Proctoring", "K4 Oral\nexam", "K5 Tamper\ndetection"]
fig, ax = plt.subplots(figsize=(8.4, 4.4))
rng = np.random.default_rng(3)
for name, grp, s in an:
    y = np.array([val[m] for m in s]) + (0 if grp == "P" else rng.uniform(-0.035, 0.035, 5))
    c = {"F": C[0], "KZ": C[1], "P": C[5]}[grp]
    ax.plot(range(5), y, color=c, lw=3 if grp == "P" else 1.2, alpha=1 if grp == "P" else 0.6, marker="o", ms=4)
for j in range(5):
    ax.axvline(j, color=LINE, lw=1, zorder=0)
ax.set_xticks(range(5), crit); ax.set_yticks([0, 0.5, 1], ["no / not stated", "partly", "yes"])
ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False); ax.tick_params(length=0)
ax.set_xlim(-0.2, 4.2); ax.set_ylim(-0.12, 1.12)
for lab, c in [("foreign analogues (7)", C[0]), ("Kazakhstani analogues (6)", C[1]), ("proposed system", C[5])]:
    ax.plot([], [], color=c, lw=2, label=lab)
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3, fontsize=8)
save(fig, "fig07_parallel_analogues.png")

# Fig 8. Word cloud of titles and abstracts of the 43 reviewed studies --------------------------------
from wordcloud import STOPWORDS, WordCloud
inc = lit[lit.included_pw8]
text = " ".join((inc.title.fillna("") + " " + inc.abstract.fillna("")).str.lower())
stop = set(STOPWORDS) | {"study", "paper", "using", "used", "also", "based", "results", "proposed", "system", "systems",
                         "will", "can", "may", "one", "two", "however", "well", "new", "use", "shows", "approach"}
wc = WordCloud(width=1600, height=800, background_color="white", stopwords=stop, max_words=90, collocations=True,
               color_func=lambda word, **k: [C[0], C[2], C[6], C[1]][ord(word[0]) % 4],
               random_state=7, prefer_horizontal=0.95).generate(text)
fig, ax = plt.subplots(figsize=(8, 4)); ax.imshow(wc, interpolation="bilinear"); ax.axis("off")
save(fig, "fig08_wordcloud.png")

# Fig 9. Bubble map: records by country, Kazakhstan highlighted ---------------------------------------
try:
    import geopandas as gpd
    import pycountry
    world = gpd.read_file(gpd.datasets.get_path("naturalearth_lowres"))
    world = world[world.name != "Antarctica"]
    fix = {"France": "FRA", "Norway": "NOR"}
    world["iso3"] = [fix.get(n, a) for n, a in zip(world.name, world.iso_a3)]
    cnt = Counter(x for s in lit.countries if s != "n/r" for x in s.split(","))
    pts = world.set_index("iso3").geometry.representative_point()
    fig, ax = plt.subplots(figsize=(10, 4.8))
    world.plot(ax=ax, color="#f2f2f2", edgecolor="white", linewidth=0.5)
    world[world.iso3 == "KAZ"].plot(ax=ax, color="#fde3d3", edgecolor=C[1], linewidth=1.2)
    for a2, n in cnt.items():
        c = pycountry.countries.get(alpha_2=a2)
        if not c or c.alpha_3 not in pts.index:
            continue
        p = pts[c.alpha_3]
        ax.scatter(p.x, p.y, s=8 + n * 6, color=C[1] if a2 == "KZ" else C[0], alpha=0.55, edgecolor="white", linewidth=0.8)
        if n >= 14 or a2 == "KZ":
            ax.text(p.x, p.y - 7 - np.sqrt(n), f"{a2} {n}", ha="center", va="top", fontsize=7, color=INK)
    for n in (5, 25, 100):
        ax.scatter([], [], s=8 + n * 6, color=C[0], alpha=0.55, label=f"{n} records")
    ax.legend(frameon=False, loc="lower left", fontsize=7.5, labelspacing=1.6, borderpad=1.2)
    ax.axis("off")
    save(fig, "fig09_bubble_map.png")
except Exception as e:
    print("map skipped:", e)

# Fig 10. Decision tree: how the client classifies the connection and treats an attempt ---------------
dot = r"""digraph D { rankdir=TB; bgcolor=white; node [fontname="DejaVu Sans" fontsize=10 style="rounded,filled" shape=box
 color="#257de0" fillcolor="#eaf2fc"]; edge [color="#666666" fontname="DejaVu Sans" fontsize=9 arrowsize=0.7];
 q1 [shape=diamond fillcolor="#fff4e0" color="#f2a600" label="Sync request\nsucceeded?"];
 q2 [shape=diamond fillcolor="#fff4e0" color="#f2a600" label="Response\n> 800 ms?"];
 q3 [shape=diamond fillcolor="#fff4e0" color="#f2a600" label="3 failures\nin a row?"];
 on [label="ONLINE\nsend every batch" fillcolor="#e6f3e8" color="#008a17"];
 sl [label="SLOW\nkeep sending,\nsmaller batches"];
 of [label="OFFLINE\nseal answers locally,\nretry 1–30 s ±25 %" fillcolor="#fdeee6" color="#f47230"];
 rk [label="Risk score\nunchanged\n(drop ≠ violation)" shape=note fillcolor="#f4f4f4" color="#999999"];
 rv [label="On reconnect: server checks\nthe hash chain → human review\nif the chain is broken" shape=note fillcolor="#f4f4f4" color="#999999"];
 q1 -> q2 [label=" yes"]; q1 -> q3 [label=" no"]; q2 -> sl [label=" yes"]; q2 -> on [label=" no"];
 q3 -> of [label=" yes"]; q3 -> sl [label=" no (1–2)"]; of -> rk [style=dashed]; of -> rv [style=dashed]; }"""
subprocess.run(["dot", "-Tpng", "-Gdpi=200", "-o", str(HERE / "fig10_decision_tree.png")], input=dot.encode(), check=True)
print("wrote fig10_decision_tree.png")
