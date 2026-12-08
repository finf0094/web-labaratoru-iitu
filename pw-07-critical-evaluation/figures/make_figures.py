"""Figure 7 of PW7: criteria scores (1-5) given to the two evaluated articles.
The scores are the author's judgements from Table 7 of the report (04-comparison-summary.md)."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
INK, MUTED = "#0b0b0b", "#52514e"
C_AVG, C_GOOD = "#eb6834", "#2a78d6"

CRITERIA = [  # (criterion, article 1 "average", article 2 "good")
    ("Clarity and rationale", 4, 4),
    ("Research design and sampling", 2, 4),
    ("Data analysis", 2, 3),
    ("Conclusions match evidence", 2, 4),
    ("Credibility and reliability", 2, 4),
    ("Transparency (data, code, details)", 2, 5),
    ("Generalizability", 2, 3),
    ("Relevance to our exam platform", 4, 5),
    ("Structure and presentation", 3, 3),
]


def main():
    labels = [c[0] for c in CRITERIA][::-1]
    a1 = [c[1] for c in CRITERIA][::-1]
    a2 = [c[2] for c in CRITERIA][::-1]
    y = range(len(labels))
    h = 0.38
    fig, ax = plt.subplots(figsize=(7.2, 4.6), dpi=200)
    ax.barh([i + h / 2 for i in y], a2, height=h, color=C_GOOD, label="Article 2: Burgess et al. (2022) - good")
    ax.barh([i - h / 2 for i in y], a1, height=h, color=C_AVG, label="Article 1: Shih et al. (2024) - average")
    for i, (v1, v2) in enumerate(zip(a1, a2)):
        ax.text(v2 + 0.06, i + h / 2, str(v2), va="center", fontsize=8, color=INK)
        ax.text(v1 + 0.06, i - h / 2, str(v1), va="center", fontsize=8, color=INK)
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels, fontsize=9, color=INK)
    ax.set_xlim(0, 5.4)
    ax.set_xticks([1, 2, 3, 4, 5])
    ax.set_xlabel("Score (1 = very weak, 5 = very strong)", fontsize=9, color=MUTED)
    m1, m2 = sum(a1) / len(a1), sum(a2) / len(a2)
    ax.set_title(f"Criteria scores: mean {m1:.1f} (article 1) vs {m2:.1f} (article 2)", fontsize=10, color=INK, loc="left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(MUTED)
    ax.spines["bottom"].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.legend(loc="lower center", bbox_to_anchor=(0.4, -0.32), ncol=1, frameon=False, fontsize=8)
    fig.tight_layout()
    fig.savefig(HERE / "fig_scores.png", facecolor="white")


if __name__ == "__main__":
    main()
