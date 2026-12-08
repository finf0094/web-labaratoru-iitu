"""Figures for PW9 (research ethics of the offline-capable exam platform).

Run: python3 figures/make_figures.py   (from the lab folder or anywhere)
Creates fig1_principles_map.png, fig2_consent_flow.png, fig3_data_lifecycle.png, fig4_risk_matrix.png.
The risk scores in RISKS are the author's qualitative judgement (they repeat Table 3 of the report).
All content is qualitative (no measured data) except the facts taken from the repository README/AGENTS.md.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent
BLUE, ORANGE, GREEN, YELLOW, PINK = "#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"
INK, MUTED = "#0b0b0b", "#52514e"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "text.color": INK,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "savefig.dpi": 200,
    "savefig.facecolor": "white",
})


def tint(hex_color, k=0.82):
    """Light version of a palette colour for box fills."""
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(int(c + (255 - c) * k) for c in (r, g, b))


def box(ax, x, y, w, h, text, color, size=8.5, bold=False, align="center"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.008,rounding_size=0.015",
                                linewidth=1.2, edgecolor=color, facecolor=tint(color)))
    tx = x + w / 2 if align == "center" else x + 0.012
    ax.text(tx, y + h / 2, text, ha=align, va="center", fontsize=size,
            fontweight="bold" if bold else "normal", color=INK, linespacing=1.25)


def arrow(ax, p, q, color=MUTED, style="-|>", lw=1.0, rad=0.0, ls="-"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=10, color=color, lw=lw,
                                 connectionstyle=f"arc3,rad={rad}", linestyle=ls, shrinkA=2, shrinkB=2))


def canvas(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(-0.01, 1.01)
    ax.set_ylim(-0.01, 1.01)
    ax.axis("off")
    return fig, ax


# ---------------------------------------------------------------- Figure 1: principles map
def fig1():
    fig, ax = canvas(10, 6.2)
    cols = [0.01, 0.255, 0.53]
    heads = ["Belmont Report (1979)", "APA Ethics Code\n(General Principles)", "Design decision in the platform / pilot"]
    for x, t, w in zip(cols, heads, [0.2, 0.22, 0.46]):
        ax.text(x + w / 2, 0.97, t, ha="center", va="top", fontsize=10, fontweight="bold", color=INK)

    bel = [("Respect for\npersons", 0.70, BLUE), ("Beneficence", 0.42, GREEN), ("Justice", 0.13, ORANGE)]
    for t, y, c in bel:
        box(ax, cols[0], y, 0.2, 0.14, t, c, size=10, bold=True)

    apa = [("E. Respect for rights\nand dignity", 0.775, BLUE),
           ("B. Fidelity and\nresponsibility", 0.62, YELLOW),
           ("A. Beneficence and\nnonmaleficence", 0.465, GREEN),
           ("C. Integrity", 0.31, PINK),
           ("D. Justice", 0.155, ORANGE)]
    for t, y, c in apa:
        box(ax, cols[1], y, 0.22, 0.1, t, c, size=8.5)

    dec = [("Clear consent screen: what is recorded, sent, deleted;\nseparate research consent; withdrawal at any time", 0.80, BLUE),
           ("On-device analysis; only risk and control fragments leave\nthe device; recordings deleted 30 days after the decision", 0.665, BLUE),
           ("Only local, pre-trained models - no external AI services;\nthe team does not collect training data", 0.53, YELLOW),
           ("Hints instead of accusations; a network drop is never a\nviolation; answers kept on the device until delivered", 0.395, GREEN),
           ("Hash-chained, append-only event log; report every run,\nincluding failures and defects", 0.26, PINK),
           ("Risk score only sorts the queue - a human examiner decides;\nfalse-flag rates checked per subgroup; individual exceptions", 0.125, ORANGE),
           ("Recruit students from remote AND urban areas; equal\nalternative for those who decline", 0.0, ORANGE)]
    for t, y, c in dec:
        box(ax, cols[2], y + 0.005, 0.46, 0.105, t, c, size=7.8, align="left")

    # Belmont -> APA
    links1 = [(0.77, 0.825), (0.77, 0.67), (0.49, 0.515), (0.49, 0.36), (0.2, 0.205), (0.77, 0.36)]
    for a, b in links1:
        arrow(ax, (cols[0] + 0.2, a), (cols[1], b))
    # APA -> decisions
    links2 = [(0.825, 0.857), (0.825, 0.722), (0.67, 0.587), (0.515, 0.452), (0.36, 0.317),
              (0.205, 0.182), (0.205, 0.057), (0.515, 0.722)]
    for a, b in links2:
        arrow(ax, (cols[1] + 0.22, a), (cols[2], b))
    fig.savefig(OUT / "fig1_principles_map.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 2: consent flow
def fig2():
    fig, ax = canvas(10, 5.0)
    w, h = 0.18, 0.27
    xs = [0.0, 0.205, 0.41, 0.615, 0.82]
    y = 0.70
    steps = [("1. Invitation", "by a team member who\nis NOT the examiner;\nno grades or credit\nattached", BLUE),
             ("2. Information", "information sheet in\nKazakh, Russian or English:\nrisks, benefits, data,\nrights", BLUE),
             ("3. Time to decide", "at least 48 hours;\nquestions by e-mail or\na short online meeting", BLUE),
             ("4. Choice", "the examiner is not told\nwho agreed or declined", YELLOW),
             ("5. Consent", "checklist, each item\nticked separately;\nthe student keeps a copy", GREEN)]
    for x, (t, s_, c) in zip(xs, steps):
        box(ax, x, y, w, h, "", c)
        ax.text(x + w / 2, y + h - 0.03, t, ha="center", va="top", fontsize=9, fontweight="bold")
        ax.text(x + w / 2, y + h - 0.085, s_, ha="center", va="top", fontsize=7.4, color=INK, linespacing=1.25)
    for i in range(4):
        arrow(ax, (xs[i] + w, y + h / 2), (xs[i + 1], y + h / 2), lw=1.3)

    bw, bh = 0.2, 0.2
    box(ax, 0.565, 0.36, bw, bh, "Declines\nthe same exam in the usual\nformat, without the pilot's\nrecording; no penalty", ORANGE, size=7.6)
    arrow(ax, (xs[3] + w / 2, y), (0.665, 0.56), color=ORANGE, lw=1.3)
    ax.text(0.715, 0.62, "no", color=ORANGE, fontsize=9, fontweight="bold")
    box(ax, 0.80, 0.36, bw, bh, "Takes part\npilot session with on-device\nproctoring; consent screen\nshown again in the app", GREEN, size=7.6)
    arrow(ax, (xs[4] + w / 2, y), (0.90, 0.56), color=GREEN, lw=1.3)
    ax.text(0.915, 0.62, "yes", color=GREEN, fontsize=9, fontweight="bold")
    box(ax, 0.80, 0.03, bw, bh, "Withdraw at any time\n(before, during, after):\nresearch copy deleted,\nexam result not affected", PINK, size=7.6)
    arrow(ax, (0.90, 0.36), (0.90, 0.23), color=PINK, lw=1.3)
    box(ax, 0.565, 0.03, bw, bh, "Debriefing (everyone)\nsummary of results;\ncontact for questions\nand complaints", BLUE, size=7.6)
    arrow(ax, (0.80, 0.13), (0.765, 0.13), color=MUTED, lw=1.1)
    arrow(ax, (0.665, 0.36), (0.665, 0.23), color=MUTED, lw=1.1)

    ax.text(0.0, 0.52, "Safeguards for voluntariness", fontsize=9.5, fontweight="bold", va="center")
    ax.text(0.0, 0.36,
            "- research consent is separate from the exam\n- no reward that is hard to refuse\n"
            "- the teacher never sees the list of participants\n- the right to stop without giving a reason\n"
            "- adults only (18+); pilot not on a high-stakes exam",
            fontsize=8, va="center", color=INK, linespacing=1.45)
    fig.savefig(OUT / "fig2_consent_flow.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 3: data lifecycle
def fig3():
    fig, ax = canvas(10, 5.8)
    zones = [(0.0, "Student's device (browser)", BLUE, 0.33),
             (0.375, "Exam server (university)", GREEN, 0.29),
             (0.705, "Examiner / research team", ORANGE, 0.295)]
    for x, t, c, w in zones:
        ax.add_patch(FancyBboxPatch((x, 0.16), w, 0.82, boxstyle="round,pad=0.005,rounding_size=0.02",
                                    linewidth=1.0, edgecolor=c, facecolor="white", linestyle="--"))
        ax.text(x + w / 2, 0.955, t, ha="center", va="top", fontsize=10, fontweight="bold", color=c)

    bx, bw = 0.015, 0.30
    box(ax, bx, 0.76, bw, 0.12, "Camera, microphone, page events\n(face, head turn, noise, tab switch)", BLUE, size=7.8)
    box(ax, bx, 0.57, bw, 0.13, "On-device analysis\n(MediaPipe in a Web Worker):\nhints to the student, risk level", BLUE, size=7.8)
    box(ax, bx, 0.38, bw, 0.13, "Ring buffer: last ~3 min of video\nin 10 s chunks; older chunks\nare erased on the device", BLUE, size=7.8)
    box(ax, bx, 0.19, bw, 0.13, "Event log: answers + events,\nSHA-256 hash chain + HMAC,\nkept until the server confirms", BLUE, size=7.8)
    arrow(ax, (bx + bw / 2, 0.76), (bx + bw / 2, 0.70))
    arrow(ax, (bx + bw / 2, 0.57), (bx + bw / 2, 0.51))
    arrow(ax, (bx + 0.02, 0.57), (bx + 0.02, 0.32), rad=0.0)

    sx, sw = 0.39, 0.26
    box(ax, sx, 0.66, sw, 0.15, "Short fragments only:\nat risk moments + a few\nrandom control fragments", GREEN, size=8)
    box(ax, sx, 0.43, sw, 0.15, "Events stored append-only;\nchain verified; markers\nand a risk score computed", GREEN, size=8)
    box(ax, sx, 0.20, sw, 0.15, "Retention job (hourly):\nrecordings deleted 30 days\nafter the decision", GREEN, size=8)
    arrow(ax, (bx + bw, 0.445), (sx, 0.735), color=BLUE, lw=1.4)
    arrow(ax, (bx + bw, 0.255), (sx, 0.505), color=BLUE, lw=1.4)
    ax.text(sx + sw / 2, 0.87, "receives data over TLS\nwhenever the network allows", fontsize=7.5, color=MUTED, ha="center", va="center")

    ex, ew = 0.72, 0.265
    box(ax, ex, 0.66, ew, 0.15, "Examiner reviews the queue\nsorted by risk and DECIDES\n(the system gives no verdict)", ORANGE, size=8)
    box(ax, ex, 0.43, ew, 0.15, "Research dataset (pilot):\npseudonymous IDs, delivery\ntimes, flag counts - no video", ORANGE, size=8)
    box(ax, ex, 0.20, ew, 0.15, "Published results:\naggregated numbers only;\nno faces, no names", ORANGE, size=8)
    arrow(ax, (sx + sw, 0.735), (ex, 0.735), color=GREEN, lw=1.4)
    arrow(ax, (sx + sw, 0.505), (ex, 0.505), color=GREEN, lw=1.4)
    arrow(ax, (ex + ew / 2, 0.43), (ex + ew / 2, 0.35), color=ORANGE, lw=1.3)
    arrow(ax, (ex, 0.68), (sx + sw, 0.30), color=ORANGE, lw=1.0, ls="--")
    ax.text(ex + ew / 2 + 0.01, 0.62, "dashed: the decision starts the 30-day clock", fontsize=7, color=ORANGE, ha="center", va="center")

    ax.text(0.0, 0.095, "Never leaves the device: the continuous recording (unless an exam uses the optional full-recording profile).",
            fontsize=8, color=MUTED)
    ax.text(0.0, 0.05, "Never sent anywhere: data to external AI services or cloud language models.   "
            "Kept longer: the event log (evidence of answers).", fontsize=8, color=MUTED)
    ax.text(0.0, 0.005, "Proposed for the pilot: backups follow the same retention rule; the research dataset is deleted after the thesis defence.",
            fontsize=8, color=MUTED)
    fig.savefig(OUT / "fig3_data_lifecycle.png", bbox_inches="tight")
    plt.close(fig)


# ---------------------------------------------------------------- Figure 4: risk matrix
RISKS = [
    # (label, likelihood before, severity before, likelihood after, severity after), 1-5 scales;
    # a qualitative judgement by the author (Table 3), not a measurement.
    ("R1  False flag leads to an unfair accusation", 3, 5, 1, 3),
    ("R2  Stress, feeling watched", 4, 3, 3, 2),
    ("R3  Leak of video fragments", 2, 5, 1, 4),
    ("R4  Face detector works worse for some groups", 3, 4, 2, 2),
    ("R5  Answers lost on a bad network", 2, 4, 1, 2),
    ("R6  Pressure to consent (teacher-student)", 4, 3, 1, 3),
    ("R7  Data re-used for another purpose", 2, 4, 1, 3),
    ("R8  Extra costs: mobile data, time", 3, 2, 2, 1),
]


def fig4():
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    ax.axvspan(0, 6.5, color=tint(GREEN, 0.75), lw=0)
    ax.axvspan(6.5, 12.5, color=tint(YELLOW, 0.75), lw=0)
    ax.axvspan(12.5, 25.5, color=tint(ORANGE, 0.75), lw=0)
    for t, x in (("low", 3.2), ("medium", 9.5), ("high", 19)):
        ax.text(x, len(RISKS) - 0.35, t, ha="center", va="bottom", fontsize=8.5, color=MUTED, fontweight="bold")
    for i, (lab, lb, sb, la, sa) in enumerate(RISKS):
        y = len(RISKS) - 1 - i
        before, after = lb * sb, la * sa
        ax.plot([after, before], [y, y], color=MUTED, lw=1.4, zorder=2)
        ax.scatter([before], [y], s=60, color=ORANGE, edgecolor=INK, linewidth=0.6, zorder=3)
        ax.scatter([after], [y], s=60, color=BLUE, edgecolor=INK, linewidth=0.6, zorder=3)
        ax.text(before + 0.5, y, f"{before}", va="center", fontsize=7.5, color=INK)
        ax.text(after - 0.5, y, f"{after}", va="center", ha="right", fontsize=7.5, color=INK)
    ax.set_yticks(range(len(RISKS)), [r[0] for r in RISKS][::-1])
    ax.set_xlim(0, 25.5)
    ax.set_ylim(-0.6, len(RISKS) - 0.1)
    ax.set_xlabel("Risk score = likelihood (1-5) x severity (1-5)")
    ax.tick_params(axis="y", length=0, labelsize=8.5, labelcolor=INK)
    for s_ in ("top", "right", "left"):
        ax.spines[s_].set_visible(False)
    ax.scatter([], [], s=50, color=ORANGE, edgecolor=INK, label="before mitigation")
    ax.scatter([], [], s=50, color=BLUE, edgecolor=INK, label="after mitigation")
    ax.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="white", fontsize=8)
    fig.savefig(OUT / "fig4_risk_matrix.png", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    fig4()
    print("figures written to", OUT)
