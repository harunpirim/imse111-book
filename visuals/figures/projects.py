"""Figures about project management and sustainability."""

from matplotlib.patches import Circle

from .style import (BLUE, BLUE_LIGHT, GOLD, GOLD_DARK, GOLD_LIGHT, GRAY, GRAY_MID, GREEN, GREEN_LIGHT,
                    GREEN_MID, INK, WHITE, arrow, box, canvas, chart, figure, label, save)

# One small project, shared by the Gantt chart, the network diagram, and the activity table.
# id: (name, duration in weeks, predecessors)
ACTIVITIES = {
    "A": ("Define requirements", 2, ""),
    "B": ("Choose and order printer", 3, "A"),
    "C": ("Prepare the room", 4, "A"),
    "D": ("Write safety instructions", 2, "A"),
    "E": ("Install and calibrate", 2, "BC"),
    "F": ("Train the operators", 1, "DE"),
    "G": ("Run a pilot batch", 1, "F"),
}


def schedule():
    """Forward and backward pass. Returns {id: (ES, EF, LS, LF)}."""
    es, ef = {}, {}
    for k, (_, d, pred) in ACTIVITIES.items():
        es[k] = max((ef[p] for p in pred), default=0)
        ef[k] = es[k] + d
    end = max(ef.values())
    ls, lf = {}, {}
    for k in reversed(list(ACTIVITIES)):
        succ = [s for s, (_, _, pred) in ACTIVITIES.items() if k in pred]
        lf[k] = min((ls[s] for s in succ), default=end)
        ls[k] = lf[k] - ACTIVITIES[k][1]
    return {k: (es[k], ef[k], ls[k], lf[k]) for k in ACTIVITIES}


@figure("gantt-chart")
def gantt_chart():
    fig, ax = chart(8, 4.3, left=0.3, right=0.97, bottom=0.15, top=0.9)
    sched = schedule()
    keys = list(ACTIVITIES)
    for i, k in enumerate(keys):
        es, ef, ls, lf = sched[k]
        y = len(keys) - 1 - i
        critical = es == ls
        if not critical:
            ax.barh(y, lf - ef, left=ef, height=0.5, color=GOLD_LIGHT, edgecolor=GOLD_DARK, lw=1.2,
                    ls=(0, (3, 2)), zorder=2)
        ax.barh(y, ef - es, left=es, height=0.5, color=GREEN if critical else GREEN_MID, zorder=3, lw=0)
    ax.set_yticks([])
    for i, k in enumerate(keys):
        y = len(keys) - 1 - i
        ax.text(-0.44, y, k, transform=ax.get_yaxis_transform(), fontsize=12, fontweight="bold", ha="left",
                va="center", color=GREEN, clip_on=False)
        ax.text(-0.39, y, ACTIVITIES[k][0], transform=ax.get_yaxis_transform(), fontsize=11.5, ha="left",
                va="center", clip_on=False)
    ax.set_xlim(0, 10.6)
    ax.set_ylim(-0.6, len(keys) - 0.4)
    ax.set_xticks(range(0, 11))
    ax.xaxis.grid(True, color=GRAY_MID, lw=0.6, alpha=0.6)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Week")
    ax.axvline(10, color=INK, lw=1.4, ls=(0, (4, 3)))
    ax.text(10, len(keys) - 0.25, "Finish: week 10", ha="right", va="bottom", fontsize=11, fontweight="bold",
            clip_on=False)
    ax.annotate("Slack: D can slip 4 weeks\nwithout delaying the project", xy=(6.6, 3.3), xytext=(6.25, 4.03),
                fontsize=10.5, color=GOLD_DARK, fontweight="bold", ha="left", va="center", linespacing=1.05,
                arrowprops=dict(arrowstyle="-|>", color=GOLD_DARK, lw=1.2))
    ax.text(2.2, 6.0, "Dark bars are critical: no slack", fontsize=10.5, color=GREEN, fontweight="bold",
            ha="left", va="center")
    save(fig, "gantt-chart")


@figure("critical-path-network")
def critical_path_network():
    fig, ax = canvas(8, 4.0)
    sched = schedule()
    pos = {"A": (18, 28), "B": (38, 42), "C": (38, 28), "D": (38, 11), "E": (58, 35), "F": (76, 24), "G": (92, 24)}
    w, h = 12, 9.5
    crit = {k for k, (es, _, ls, _) in sched.items() if es == ls}
    start = (4.5, 28)
    ax.add_patch(Circle(start, 3.4, fc=WHITE, ec=GREEN, lw=1.8, zorder=3))
    label(ax, *start, "Start", fs=9.5, weight="semibold")
    arrow(ax, start[0] + 3.6, 28, pos["A"][0] - w / 2 - 0.4, 28, color=GOLD_DARK, lw=3)
    for k, (name, d, pred) in ACTIVITIES.items():
        x, y = pos[k]
        c = k in crit
        box(ax, x, y, w, h, fc=GOLD_LIGHT if c else WHITE, ec=GOLD if c else GREEN, lw=2.4 if c else 1.6)
        label(ax, x, y + 1.6, k, fs=15, weight="bold")
        label(ax, x, y - 2.3, f"{d} week" + ("s" if d > 1 else ""), fs=10, color=GRAY if not c else INK)
        for p in pred:
            px, py = pos[p]
            both = p in crit and c
            dy = (y - py)
            arrow(ax, px + w / 2 + 0.4, py + (1.6 if dy > 0 else -1.6 if dy < 0 else 0), x - w / 2 - 0.4,
                  y + (-1.6 if dy > 0 else 1.6 if dy < 0 else 0), color=GOLD_DARK if both else GREEN,
                  lw=3 if both else 1.6)
    label(ax, 50, 3.2, "Critical path:  A → C → E → F → G  =  2 + 4 + 2 + 1 + 1  =  10 weeks", fs=11.5,
          weight="bold", color=GOLD_DARK)
    save(fig, "critical-path-network")


@figure("triple-bottom-line")
def triple_bottom_line():
    fig, ax = canvas(8, 4.7)
    r = 16.5
    spots = [(39.5, 36, GREEN_LIGHT, GREEN), (60.5, 36, BLUE_LIGHT, BLUE), (50, 20.5, GOLD_LIGHT, GOLD)]
    for x, y, fc, ec in spots:
        ax.add_patch(Circle((x, y), r, fc=fc, ec=ec, lw=2, alpha=0.78, zorder=2))
    label(ax, 31, 42, "People", fs=14, weight="bold", color=GREEN)
    label(ax, 31, 37.6, "safe, fair jobs", fs=10)
    label(ax, 69, 42, "Planet", fs=14, weight="bold", color=BLUE)
    label(ax, 69, 37.6, "less waste\nand energy", fs=10)
    label(ax, 50, 12.8, "Profit", fs=14, weight="bold", color=GOLD_DARK)
    label(ax, 50, 8.9, "lower cost,\nloyal customers", fs=10)
    label(ax, 50, 31.5, "Sustainable", fs=11, weight="bold")
    label(ax, 50, 42.5, "bearable", fs=9.5, color=GRAY, style="italic")
    label(ax, 39.3, 25.5, "fair", fs=9.5, color=GRAY, style="italic")
    label(ax, 60.7, 25.5, "viable", fs=9.5, color=GRAY, style="italic")
    notes = [(10.5, 36, "Ergonomics\nSafety\nTraining"), (89.5, 36, "Lean (less scrap)\nEnergy studies\nRecycling"),
             (82, 12, "Productivity\nQuality\nEngineering economics")]
    for x, y, text in notes:
        label(ax, x, y, text, fs=10, color=GRAY)
    label(ax, 10.5, 43.6, "IE tools", fs=10, weight="bold", color=GREEN)
    label(ax, 89.5, 43.6, "IE tools", fs=10, weight="bold", color=BLUE)
    label(ax, 82, 19.6, "IE tools", fs=10, weight="bold", color=GOLD_DARK)
    save(fig, "triple-bottom-line")
