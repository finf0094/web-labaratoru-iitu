"""Figures for PW8 (PRISMA systematic review). Run: python3 figures/make_figures.py"""
import json
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = Path(__file__).parent
DATA = HERE.parent / "search"
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"
PAL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]
THEMES = {"T1": "T1 Connectivity as a barrier", "T2": "T2 Less network-dependent proctoring",
          "T3": "T3 Exam continuity without network", "T4": "T4 Tamper-evident exam records"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": INK,
                     "axes.edgecolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
                     "axes.spines.right": False, "figure.dpi": 200, "savefig.bbox": "tight", "savefig.facecolor": "white"})

counts = json.loads((DATA / "screening_result.json").read_text())["counts"]
rows = json.loads((DATA / "extraction.json").read_text())


def box(ax, x, y, w, h, text, fc="white", ec=MUTED, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=0.012", fc=fc, ec=ec, lw=0.9))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=7.4,
            fontweight="bold" if bold else "normal", color=INK)


def arrow(ax, x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=0.9))


def prisma():
    c = counts
    excl = c["excluded_eligibility"]
    fig, ax = plt.subplots(figsize=(7.2, 7.4))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    for y, h, lab in ((0.80, 0.17, "Identification"), (0.42, 0.34, "Screening"), (0.03, 0.34, "Included")):
        ax.add_patch(FancyBboxPatch((0.0, y), 0.06, h, boxstyle="round,pad=0.004", fc="#dbe8f8", ec="none"))
        ax.text(0.03, y + h / 2, lab, rotation=90, ha="center", va="center", fontsize=8.5, fontweight="bold", color=INK)
    L, R, W = 0.09, 0.58, 0.40
    box(ax, L, 0.82, W, 0.13, f"Records identified from databases (n = {c['identified']}):\n"
        f"OpenAlex (n = {c['by_source']['OpenAlex']}), arXiv (n = {c['by_source']['arXiv']})\nSearch date: 2026-12-08")
    box(ax, R, 0.82, W, 0.13, f"Records removed before screening:\nduplicate records (n = {c['duplicates_removed']})")
    arrow(ax, L + W, 0.885, R, 0.885)
    box(ax, L, 0.60, W, 0.12, f"Records screened (titles and abstracts)\n(n = {c['screened']})")
    box(ax, R, 0.585, W, 0.16, f"Records excluded (n = {c['excluded_no_abstract'] + c['excluded_stage1_rules']}):\n"
        f"no abstract available (n = {c['excluded_no_abstract']})\nno exam term together with a connectivity,\n"
        f"offline or record-integrity term (n = {c['excluded_stage1_rules']})")
    arrow(ax, L + W / 2, 0.82, L + W / 2, 0.72); arrow(ax, L + W, 0.66, R, 0.66)
    box(ax, L, 0.40, W, 0.12, f"Records assessed for eligibility\n(abstract and metadata)\n(n = {c['assessed_for_eligibility']})")
    box(ax, R, 0.355, W, 0.20, f"Records excluded (n = {sum(excl.values())}):\nE1 not an online exam system (n = {excl.get('E1', 0)})\n"
        f"E2 no connectivity or record-integrity\naspect (n = {excl.get('E2', 0)})\nE3 not a scholarly study or a\nduplicate report (n = {excl.get('E3', 0)})")
    arrow(ax, L + W / 2, 0.60, L + W / 2, 0.52); arrow(ax, L + W, 0.46, R, 0.46)
    t = Counter(r["theme"] for r in rows)
    box(ax, L, 0.08, W, 0.20, f"Studies included in the review\n(n = {c['included']})\n\n" +
        "\n".join(f"{THEMES[k].split(' ', 1)[0]}: {t[k]}" for k in sorted(THEMES)), fc="#eef4fc", ec=PAL[0], bold=False)
    arrow(ax, L + W / 2, 0.40, L + W / 2, 0.28)
    box(ax, R, 0.08, W, 0.20, "\n".join(f"{v}" for v in THEMES.values()), fc="white")
    fig.savefig(HERE / "fig1_prisma.png"); plt.close(fig)


def by_year():
    years = list(range(2016, 2027))
    fig, ax = plt.subplots(figsize=(7.0, 3.0))
    bottom = [0] * len(years)
    for i, k in enumerate(sorted(THEMES)):
        vals = [sum(1 for r in rows if r["theme"] == k and r["year"] == y) for y in years]
        ax.bar(years, vals, bottom=bottom, color=PAL[i], width=0.68, label=THEMES[k], edgecolor="white", lw=0.6)
        bottom = [b + v for b, v in zip(bottom, vals)]
    for y, b in zip(years, bottom):
        if b: ax.text(y, b + 0.15, str(b), ha="center", fontsize=8, color=INK)
    ax.set_xticks(years); ax.set_ylabel("Included studies"); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=7.5, ncol=2, loc="upper left")
    fig.savefig(HERE / "fig2_years_themes.png"); plt.close(fig)


def heatmap():
    levels = ["No evaluation reported", "Functional test / pilot", "Controlled experiment / simulation",
              "Survey / qualitative", "Review"]
    ks = sorted(THEMES)
    m = [[sum(1 for r in rows if r["theme"] == k and r["evidence"] == lv) for lv in levels] for k in ks]
    fig, ax = plt.subplots(figsize=(7.0, 2.7))
    ax.imshow(m, cmap="Blues", vmin=0, vmax=max(max(r) for r in m) * 1.25, aspect="auto")
    for i, row in enumerate(m):
        for j, v in enumerate(row):
            ax.text(j, i, str(v), ha="center", va="center", fontsize=9, color="white" if v >= 7 else INK)
    ax.set_xticks(range(len(levels)), [lv.replace(" / ", " /\n") for lv in levels], fontsize=7.5)
    ax.set_yticks(range(len(ks)), [THEMES[k] for k in ks], fontsize=7.5)
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0)
    fig.savefig(HERE / "fig3_evidence_heatmap.png"); plt.close(fig)


def coverage():
    """Which of four capabilities each design study (T2–T4) offers, from the coding."""
    caps = ["Low network use\nfor proctoring", "Exam continues\nwithout network", "Tamper-evident\nrecords", "Evaluated under\nnetwork faults"]
    sel = [r for r in rows if r["theme"] in ("T2", "T3", "T4") and r["evidence"] != "Review"]

    def has(r):
        off = r["offline"].lower()
        return [r["theme"] == "T2" or "edge" in off or "local" in off,
                off.startswith("yes"),
                any(k in r["integrity"].lower() for k in ("hash", "blockchain", "tamper", "ledger", "verifiable", "smart-contract", "ethereum")),
                False]  # no included design study reported an evaluation under emulated or real network faults
    fig, ax = plt.subplots(figsize=(7.0, 6.6))
    for i, r in enumerate(sel):
        for j, v in enumerate(has(r)):
            ax.scatter(j, i, s=55, color=PAL[["T2", "T3", "T4"].index(r["theme"])] if v else "white",
                       edgecolor=MUTED if not v else "none", lw=0.6)
    our = len(sel) + 0.6
    for j in range(4):
        ax.scatter(j, our, s=70, marker="D", color=INK)
    ax.set_yticks(list(range(len(sel))) + [our], [r["id"] for r in sel] + ["This project (diploma)"], fontsize=7)
    ax.set_xticks(range(4), caps, fontsize=7.5); ax.xaxis.tick_top()
    ax.set_xlim(-0.5, 3.5); ax.invert_yaxis()
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0)
    for j in range(4):
        ax.axvline(j, color=GRID, lw=0.6, zorder=0)
    fig.savefig(HERE / "fig4_capability_matrix.png"); plt.close(fig)


if __name__ == "__main__":
    prisma(); by_year(); heatmap(); coverage()
    print("figures written")
