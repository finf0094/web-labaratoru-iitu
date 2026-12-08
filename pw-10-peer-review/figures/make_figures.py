"""Figures for PW10 (student review process simulation).

Run from anywhere: python3 pw-10-peer-review/figures/make_figures.py
Reads ../data/feedback_items.csv and ../data/moose.csv; the Table 3 numbers below are copied
from the reviewed draft (v2), and the medians are derived from them (n = 3: middle = 3*mean - min - max).
"""
import csv
import os
from collections import Counter

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
BLUE, ORANGE, GREEN, YELLOW, PINK = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": MUTED, "axes.labelcolor": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK, "figure.facecolor": "white",
    "axes.facecolor": "white", "savefig.dpi": 200, "axes.spines.top": False, "axes.spines.right": False,
})


def read(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), bbox_inches="tight", facecolor="white")
    plt.close(fig)


# Figure 1. The review process: reviewer role (steps 1-4) and co-author role (steps 5-8).
def fig_process():
    steps = [
        ("1  Draft v2\nreceived", BLUE), ("2  First reading,\nnotes", BLUE),
        ("3  Structured review\n(MOOSE, criteria a-d)", BLUE), ("4  Feedback letter\n(Reviewer 1)", BLUE),
        ("5  Collect R1 + R2,\ncategorise 26 items", ORANGE), ("6  Revise to v3\n(text + re-run plan)", ORANGE),
        ("7  Quality check\n(language, refs, flow)", ORANGE), ("8  Reflection\n(journal entry)", ORANGE),
    ]
    fig, ax = plt.subplots(figsize=(10, 3.6))
    ax.set_xlim(0, 4); ax.set_ylim(0, 2.25); ax.axis("off")
    w, h = 0.82, 0.62
    pos = [(i + 0.09, 1.38) for i in range(4)] + [(3 - i + 0.09, 0.28) for i in range(4)]
    for (label, color), (x, y) in zip(steps, pos):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.06",
                                    fc="white", ec=color, lw=2))
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=9)
    arrow = dict(arrowstyle="-|>", color=MUTED, lw=1.4)
    for i in range(3):
        ax.annotate("", xy=(pos[i + 1][0], 1.69), xytext=(pos[i][0] + w, 1.69), arrowprops=arrow)
        ax.annotate("", xy=(pos[5 + i][0] + w, 0.59), xytext=(pos[4 + i][0], 0.59), arrowprops=arrow)
    ax.annotate("", xy=(3.5, 0.28 + h + 0.02), xytext=(3.5, 1.38 - 0.02), arrowprops=arrow)
    ax.text(0.09, 2.13, "Role 1: peer reviewer of the team draft", color=BLUE, fontsize=10, weight="bold")
    ax.text(0.09, 0.08, "Role 2: co-author who revises the draft", color=ORANGE, fontsize=10, weight="bold")
    ax.text(3.6, 1.12, "Simulated\nReviewer 2\nadded here", fontsize=8, color=MUTED, va="center")
    save(fig, "fig1_process.png")


# Figure 4. Proposed reporting of Table 3 (T_d): min, max, mean as published; median derived where n = 3.
def fig_reanalysis():
    rows = [  # scenario, n, min, max, mean, derived median (None if n != 3)
        ("S1: 10 s", 3, 78, 278, 210, 274), ("S2: 30 s", 6, 37, 290, 210, None),
        ("S3: 60 s", 3, 55, 295, 137, 61), ("S4: 120 s", 3, 43, 62, 55, 60),
    ]
    fig, ax = plt.subplots(figsize=(8, 3.2))
    for i, (name, n, lo, hi, mean, med) in enumerate(rows):
        y = len(rows) - 1 - i
        ax.plot([lo, hi], [y, y], color=BLUE, lw=2, solid_capstyle="round")
        ax.plot([lo, hi], [y, y], "|", color=BLUE, ms=12, mew=2)
        ax.plot(mean, y, "D", color=ORANGE, ms=8, mec="white", mew=1.5, zorder=3)
        if med is not None:
            ax.plot(med, y, "o", color=INK, ms=8, mec="white", mew=1.5, zorder=4)
        ax.text(312, y, f"n = {n}" + ("" if med is not None else ", median unknown"),
                va="center", fontsize=9, color=MUTED)
    ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1])
    ax.set_xlim(0, 400); ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_xticks(range(0, 301, 50))
    ax.axvspan(0, 200, color=GRID, alpha=0.5, lw=0, zorder=0)
    ax.text(100, len(rows) - 0.55, "polling interval of the measurement: 200 ms", ha="center", va="top",
            fontsize=8.5, color=MUTED)
    ax.set_xlabel("Delivery time after reconnection T_d, ms")
    ax.grid(axis="x", color=GRID, lw=0.8); ax.set_axisbelow(True)
    h = [plt.Line2D([], [], color=BLUE, lw=2, marker="|", ms=10, mew=2, label="range (min–max)"),
         plt.Line2D([], [], color=ORANGE, marker="D", ls="", ms=7, label="mean (as published)"),
         plt.Line2D([], [], color=INK, marker="o", ls="", ms=7, label="median (derived, n = 3)")]
    ax.legend(handles=h, loc="upper center", bbox_to_anchor=(0.45, -0.22), ncol=3, frameon=False, fontsize=9)
    save(fig, "fig4_reanalysis.png")


# Figure 3. Feedback items by article part and severity, and by decision.
def fig_comments():
    items = read("feedback_items.csv")
    order = ["Abstract & introduction", "Literature & analogues", "Methods", "Results",
             "Discussion & limitations", "Novelty & conclusion", "Figures & references"]
    cats = [("critical", ORANGE), ("major", BLUE), ("minor", YELLOW)]
    cnt = Counter((it["group"], it["category"]) for it in items)
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(10, 3.6), gridspec_kw={"width_ratios": [3, 1.3]})
    ys = range(len(order))[::-1]
    left = [0] * len(order)
    for cat, color in cats:
        vals = [cnt[(g, cat)] for g in order]
        ax.barh(list(ys), vals, left=left, color=color, height=0.6, edgecolor="white", lw=2, label=cat)
        left = [a + b for a, b in zip(left, vals)]
    for y, total in zip(ys, left):
        ax.text(total + 0.15, y, str(total), va="center", fontsize=9, color=INK)
    ax.set_yticks(list(ys)); ax.set_yticklabels(order)
    ax.set_xlabel("Number of feedback items (R1 + R2)")
    ax.set_xlim(0, max(left) + 1.5)
    ax.grid(axis="x", color=GRID, lw=0.8); ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="lower right", fontsize=9, title="severity", title_fontsize=9)
    dec = Counter(it["decision"] for it in items)
    names = ["accept", "partly", "reject"]
    vals = [dec[n] for n in names]
    ax2.bar(names, vals, color=[GREEN, YELLOW, PINK], width=0.6, edgecolor="white", lw=2)
    for i, v in enumerate(vals):
        ax2.text(i, v + 0.3, str(v), ha="center", fontsize=9, color=INK)
    ax2.set_ylabel("Number of items"); ax2.set_title("Decision", fontsize=10)
    ax2.set_ylim(0, max(vals) + 2.5)
    ax2.yaxis.get_major_locator().set_params(integer=True)
    ax2.grid(axis="y", color=GRID, lw=0.8); ax2.set_axisbelow(True)
    fig.tight_layout()
    save(fig, "fig3_comments.png")


# Figure 5. MOOSE compliance by checklist part, v2 vs v3 (planned). Yes = 1, Partly = 0.5, No = 0; N/A excluded.
def fig_moose():
    rows = read("moose.csv")
    secs = ["Background", "Search strategy", "Methods", "Results", "Discussion", "Conclusions"]
    score = {"Yes": 1.0, "Partly": 0.5, "No": 0.0}

    def pct(sec, col):
        vals = [score[r[col]] for r in rows if r["section"] == sec and r[col] != "N/A"]
        return 100 * sum(vals) / len(vals), len(vals)

    fig, ax = plt.subplots(figsize=(9, 3.4))
    x = range(len(secs))
    for off, col, color, lab in [(-0.2, "v2", ORANGE, "draft v2 (reviewed)"), (0.2, "v3", BLUE, "v3 (planned revision)")]:
        vals = [pct(s, col)[0] for s in secs]
        ax.bar([i + off for i in x], vals, width=0.38, color=color, edgecolor="white", lw=2, label=lab)
        for i, v in enumerate(vals):
            ax.text(i + off, v + 2, f"{v:.0f}", ha="center", fontsize=8.5, color=INK)
    ax.set_xticks(list(x))
    ax.set_xticklabels([f"{s}\n({pct(s, 'v2')[1]} applicable)" for s in secs], fontsize=9)
    ax.set_ylabel("Checklist score, %"); ax.set_ylim(0, 112)
    ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
    ax.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.12), fontsize=9)
    save(fig, "fig5_moose_scores.png")
    for col in ("v2", "v3"):
        app = [r for r in rows if r[col] != "N/A"]
        print(col, "overall", round(100 * sum(score[r[col]] for r in app) / len(app)), "% of", len(app),
              Counter(r[col] for r in rows))


if __name__ == "__main__":
    fig_process()
    fig_reanalysis()
    fig_comments()
    fig_moose()
