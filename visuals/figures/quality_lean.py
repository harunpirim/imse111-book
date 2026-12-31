"""Figures about quality control and lean."""

import numpy as np

from .style import (BLUE, BLUE_LIGHT, GOLD, GOLD_DARK, GOLD_LIGHT, GRAY, GRAY_LIGHT, GRAY_MID,
                    GREEN, GREEN_LIGHT, GREEN_MID, INK, RED, RED_LIGHT, WHITE, arrow, box, canvas,
                    chart, elbow, figure, label, save)


@figure("control-chart-xbar")
def control_chart_xbar():
    fig, ax = chart(8, 4.3, left=0.1, right=0.86, bottom=0.15, top=0.95)
    means = [16.1, 15.8, 16.3, 15.9, 16.4, 16.0, 15.6, 16.2, 17.3, 16.1, 15.7, 16.0]
    n = np.arange(1, len(means) + 1)
    ax.axhspan(15, 17, color=GREEN_LIGHT, lw=0, zorder=0)
    for y, color, ls in ((17, RED, (0, (5, 3))), (15, RED, (0, (5, 3))), (16, GREEN, "-")):
        ax.axhline(y, color=color, lw=1.6, ls=ls, zorder=1)
    ax.plot(n, means, color=INK, lw=1.6, marker="o", ms=7, mfc=WHITE, mec=INK, mew=1.6, zorder=3)
    ax.plot(9, 17.3, "o", ms=13, mfc=RED, mec=WHITE, mew=1.8, zorder=4)
    ax.annotate("Out of control:\nstop and look for a\nspecial cause", xy=(9.15, 17.33), xytext=(10.25, 17.62),
                fontsize=10.8, fontweight="bold", color=RED, ha="left", va="center", linespacing=1.05,
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.3))
    kw = dict(fontsize=11.5, fontweight="bold", va="center", ha="left", clip_on=False, linespacing=1.05)
    ax.text(12.75, 17, "Upper control\nlimit = 17.0", color=RED, **kw)
    ax.text(12.75, 16, "Center line\n= 16.0", color=GREEN, **kw)
    ax.text(12.75, 15, "Lower control\nlimit = 15.0", color=RED, **kw)
    ax.text(0.65, 15.13, "Inside the limits: ordinary, common-cause variation", fontsize=10.3, color=GRAY,
            style="italic", ha="left")
    ax.set_xlim(0.4, 12.6)
    ax.set_ylim(14.6, 17.95)
    ax.set_xticks(n)
    ax.set_yticks([15, 15.5, 16, 16.5, 17, 17.5])
    ax.set_xlabel("Sample number (each sample is 9 boxes)")
    ax.set_ylabel("Sample mean weight (oz)")
    save(fig, "control-chart-xbar")


@figure("pareto-chart")
def pareto_chart():
    fig, ax = chart(8, 4.5, left=0.1, right=0.89, bottom=0.2, top=0.93)
    names = ["Long wait", "Wrong\norder", "Drink\nnot hot", "Out of\nstock", "Payment\nproblem", "Other"]
    counts = np.array([42, 27, 12, 9, 6, 4])
    cum = counts.cumsum() / counts.sum() * 100
    x = np.arange(len(names))
    colors = [GOLD, GOLD] + [GREEN_MID] * 4
    ax.bar(x, counts, color=colors, edgecolor=GREEN, lw=1.4, width=0.72, zorder=2)
    for xi, c in zip(x, counts):
        ax.text(xi, c - 2.2 if c > 8 else c + 1.2, str(c), ha="center", va="top" if c > 8 else "bottom",
                fontsize=11, fontweight="bold", color=INK if xi < 2 else (WHITE if c > 8 else INK))
    ax.set_xticks(x, names)
    ax.tick_params(axis="x", labelsize=11, labelcolor=INK, length=0)
    ax.set_ylim(0, 105)
    ax.set_xlim(-0.6, 5.6)
    ax.set_ylabel("Complaints in one month")
    ax2 = ax.twinx()
    ax2.spines["right"].set_visible(True)
    ax2.spines["top"].set_visible(False)
    ax2.set_ylim(0, 105)
    ax2.set_yticks([0, 20, 40, 60, 80, 100], ["0%", "20%", "40%", "60%", "80%", "100%"])
    ax2.set_ylabel("Cumulative share of all complaints")
    ax2.tick_params(length=4, width=1)
    ax2.plot(x, cum, color=INK, lw=1.8, marker="o", ms=7, mfc=WHITE, mec=INK, mew=1.6, zorder=4)
    for xi, c in zip(x[1:], cum[1:]):
        ax2.text(xi, c + 3.2, f"{c:.0f}%", ha="center", va="bottom", fontsize=10.5, color=INK)
    ax2.annotate("The vital few:\n2 of 6 causes produce\n69% of complaints", xy=(1.1, 66.5), xytext=(2.1, 45),
                 fontsize=11, fontweight="bold", color=GOLD_DARK, ha="left", va="center", linespacing=1.05,
                 arrowprops=dict(arrowstyle="-|>", color=GOLD_DARK, lw=1.3))
    save(fig, "pareto-chart")


def _pile(ax, x, y, n, color=GOLD, ec=GOLD_DARK):
    """Inventory triangles (the value-stream-map symbol), n of them side by side."""
    w = 3.4
    start = x - (n - 1) * w / 2
    for i in range(n):
        cx = start + i * w
        ax.fill([cx - 1.6, cx + 1.6, cx], [y, y, y + 3.4], fc=color, ec=ec, lw=1.2, zorder=3)


@figure("push-vs-pull")
def push_vs_pull():
    fig, ax = canvas(8, 4.7)
    xs = [34, 54, 74]
    cust = 92.5

    def row(y, piles):
        for i, x in enumerate(xs):
            box(ax, x, y, 11.5, 7.6, f"Station {i + 1}", fs=10.5, weight="semibold")
        box(ax, cust, y, 11.5, 7.6, "Customer", fc=GOLD_LIGHT, ec=GOLD, lw=2, fs=10.5, weight="semibold")
        stops = xs + [cust]
        for a, b, n in zip(stops, stops[1:], piles):
            arrow(ax, a + 6, y, b - 6, y, color=GREEN, lw=2)
            _pile(ax, (a + b) / 2, y - 7.6, n)

    # push
    y = 40
    label(ax, 3, 55, "PUSH", ha="left", fs=15, weight="bold", color=GREEN)
    label(ax, 14.5, 54.8, "make to a forecast", ha="left", fs=11.5, color=GRAY)
    box(ax, 12, y, 16, 9, "Forecast and\nschedule", fc=BLUE_LIGHT, ec=BLUE, fs=10.5)
    row(y, [3, 3, 2])
    for x in xs:
        elbow(ax, [(12, y + 4.6), (12, y + 9.6), (x, y + 9.6), (x, y + 4)], color=BLUE, lw=1.4,
              ls=(0, (4, 2.5)), z=3)
    label(ax, 44, y + 11.6, "every station is told what to make", fs=10, color=BLUE, weight="semibold")
    label(ax, 54, y - 11.3, "inventory piles up between stations", fs=10, color=GOLD_DARK, weight="semibold")

    ax.plot([3, 97], [26.3, 26.3], color=GRAY_MID, lw=1)

    # pull
    y = 12
    label(ax, 3, 23, "PULL", ha="left", fs=15, weight="bold", color=GREEN)
    label(ax, 13.2, 22.8, "make to real demand", ha="left", fs=11.5, color=GRAY)
    row(y, [1, 1, 1])
    stops = xs + [cust]
    for a, b in zip(stops, stops[1:]):
        arrow(ax, b - 2, y + 4.1, a + 2, y + 4.1, color=BLUE, lw=1.4, ls=(0, (4, 2.5)), rad=0.45)
    label(ax, 64, y + 10.9, "each station makes more only when the next one signals (kanban)", fs=10, color=BLUE,
          weight="semibold")
    label(ax, 13.5, y, "Raw\nmaterial", fs=10, color=GRAY)
    arrow(ax, 19.5, y, xs[0] - 6, y, color=GREEN, lw=2)
    label(ax, 54, y - 10.4, "only a small buffer is needed", fs=10, color=GOLD_DARK, weight="semibold")
    save(fig, "push-vs-pull")


@figure("inventory-hides-problems")
def inventory_hides_problems():
    fig, ax = canvas(8, 4.3)
    floor = 9.5
    rocks = [("Scrap", 12), ("Late\nsuppliers", 18.5), ("Long\nsetups", 10), ("Breakdowns", 15.5)]

    def scene(px, level, title, sub, exposed_color):
        w = 45
        ax.fill([px, px + w, px + w, px], [floor, floor, level, level], color=BLUE_LIGHT, lw=0, zorder=1)
        ax.plot([px, px + w], [level, level], color=BLUE, lw=2, zorder=4)
        ax.plot([px, px + w], [floor, floor], color=INK, lw=1.5, zorder=4)
        for i, (name, height) in enumerate(rocks):
            cx = px + 6.5 + i * 10.7
            top = floor + height
            out = top > level
            ax.fill([cx - 5, cx - 1.6, cx + 1.2, cx + 5], [floor, top, top - 1.2, floor],
                    fc=exposed_color if out else GRAY_MID, ec=INK, lw=1.2, zorder=3 if out else 2)
            label(ax, cx, floor - 3.6, name, fs=9.8, weight="bold" if out else "normal",
                  color=exposed_color if out else INK)
        label(ax, px + w / 2, 50.6, title, fs=12.5, weight="bold", color=GREEN)
        label(ax, px + w / 2, 46.8, sub, fs=10.3, color=GRAY)

    def boat(cx, y, tilt=0.0):
        hull = np.array([[-5, 0], [5, 0], [3.6, -2.6], [-3.6, -2.6]])
        sail = np.array([[-0.4, 0.4], [-0.4, 7.2], [3.9, 0.4]])
        c, s = np.cos(tilt), np.sin(tilt)
        rot = np.array([[c, -s], [s, c]])
        for pts, fc in ((hull, GREEN), (sail, GOLD)):
            p = pts @ rot.T + [cx, y + 1.1]
            ax.fill(p[:, 0], p[:, 1], fc=fc, ec=INK, lw=1.2, zorder=5)

    scene(3, 34.5, "High inventory hides problems", "production sails over them", RED)
    boat(25, 34.5)
    label(ax, 4.2, 36.4, "inventory level", fs=9.8, color=BLUE, weight="semibold", ha="left")
    scene(52, 22, "Lower inventory exposes them", "now the team can see and fix them", RED)
    boat(73.2, 22, tilt=-0.16)
    label(ax, 52.6, 24.2, "inventory level", fs=9.8, color=BLUE, weight="semibold", ha="left")
    save(fig, "inventory-hides-problems")


@figure("tps-house")
def tps_house():
    fig, ax = canvas(8, 5.0)
    ax.fill([8, 92, 50], [45, 45, 61], fc=GREEN, ec=GREEN, lw=1.5, joinstyle="round", zorder=2)
    label(ax, 50, 54.3, "The goal", color=GOLD, weight="bold", fs=11)
    label(ax, 50, 49.2, "Best quality  ·  Lowest cost  ·  Shortest lead time", color=WHITE, weight="bold", fs=12)

    def pillar(cx, title, body):
        box(ax, cx, 30, 22, 26, fc=GREEN_LIGHT, ec=GREEN)
        label(ax, cx, 38.6, title, weight="bold", fs=13, color=GREEN)
        label(ax, cx, 28.3, body, fs=10.3)

    pillar(23.5, "Just-in-time", "Make only what is\nneeded, when it is\nneeded, in the amount\nneeded")
    pillar(76.5, "Jidoka", "Stop when something\ngoes wrong, so quality\nis built in at\nevery step")
    box(ax, 50, 30, 27, 26, fc=GOLD_LIGHT, ec=GOLD, lw=2.2)
    label(ax, 50, 36.6, "People and\nteamwork", weight="bold", fs=13)
    label(ax, 50, 26.2, "Continuous\nimprovement (kaizen)", fs=10.3)
    box(ax, 50, 12.2, 84, 6.4, "Leveled production (heijunka)   ·   Standardized work   ·   Visual management",
        fc=WHITE, fs=10.8, weight="semibold")
    box(ax, 50, 4.8, 90, 6, "Stability: reliable people, machines, materials, and methods", fc=GREEN, tc=WHITE,
        fs=11, weight="bold")
    save(fig, "tps-house")
