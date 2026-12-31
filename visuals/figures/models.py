"""Figures about operations research, queues, and simulation."""

import numpy as np

from .style import (BLUE, GOLD, GOLD_DARK, GOLD_LIGHT, GRAY, GRAY_MID, GREEN, GREEN_LIGHT,
                    GREEN_MID, INK, RED, RED_LIGHT, WHITE, arrow, box, canvas, chart, figure, label,
                    save)
from .style import plt


@figure("lp-feasible-region")
def lp_feasible_region():
    fig, ax = chart(8, 4.9, left=0.09, right=0.97, bottom=0.13, top=0.96)
    corners = [(0, 0), (10, 0), (8, 4), (4, 8), (0, 10)]
    ax.fill(*zip(*corners), color=GREEN_LIGHT, lw=0, zorder=0)
    x = np.array([0, 20])
    ax.plot(x, (20 - x) / 2, color=GREEN, lw=1.8)
    ax.plot(x, 12 - x, color=GREEN, lw=1.8)
    ax.plot(x, 20 - 2 * x, color=GREEN, lw=1.8)
    ax.plot([0, 8], [6, 0], color=GRAY_MID, lw=1.5, ls=(0, (4, 3)))
    ax.plot([0, 12.4], [11, 1.7], color=GOLD_DARK, lw=2, ls=(0, (4, 3)))
    kw = dict(fontsize=10.5, color=GREEN, fontweight="semibold", va="center")
    ax.text(3.8, 12.9, "Finishing hours: 2x + y ≤ 20", ha="left", **kw)
    ax.text(12.3, 0.7, "Assembly hours: x + y ≤ 12", ha="left", **kw)
    ax.text(13.2, 4.2, "Cutting hours: x + 2y ≤ 20", ha="left", **kw)
    ax.text(5.35, 2.65, "profit = $240", fontsize=10, color=GRAY, rotation=-29.8, ha="center", va="center")
    ax.text(10.75, 3.75, "profit = $440", fontsize=10.5, color=GOLD_DARK, fontweight="bold", rotation=-29.8,
            ha="center", va="center")
    ax.text(3.6, 5.2, "Feasible region:\nevery plan here\nobeys all three limits", ha="center", va="center",
            fontsize=11, color=GREEN, linespacing=1.05)
    names = {(0, 0): (0.3, 0.55, "left"), (10, 0): (9.5, 0.6, "right"), (8, 4): (7.6, 3.8, "right"),
             (4, 8): (3.65, 7.25, "right"), (0, 10): (0.3, 8.85, "left")}
    for c, (tx, ty, ha) in names.items():
        if c != (4, 8):
            ax.plot(*c, "o", ms=8, mfc=WHITE, mec=GREEN, mew=2, zorder=5, clip_on=False)
        ax.text(tx, ty, f"({c[0]}, {c[1]})", fontsize=10.3, ha=ha, va="center")
    ax.plot(4, 8, "*", ms=24, mfc=GOLD, mec=GREEN, mew=1.8, zorder=6)
    ax.annotate("Best plan", xy=(4.4, 8.25), xytext=(6.0, 9.9), fontsize=12, fontweight="bold", ha="left",
                va="center", arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3))
    # corner table
    tx0, tx1, ty = 12.9, 17.6, 12.6
    ax.text(tx0, ty, "Corner (x, y)", fontsize=10.5, fontweight="bold", ha="left", va="center")
    ax.text(tx1, ty, "Profit", fontsize=10.5, fontweight="bold", ha="right", va="center")
    ax.plot([tx0 - 0.2, tx1 + 0.2], [ty - 0.55, ty - 0.55], color=INK, lw=1.1)
    for i, c in enumerate(corners):
        y = ty - 1.2 - i * 0.95
        best = c == (4, 8)
        if best:
            ax.fill([tx0 - 0.2, tx1 + 0.2, tx1 + 0.2, tx0 - 0.2], [y - 0.46, y - 0.46, y + 0.46, y + 0.46],
                    color=GOLD, lw=0, zorder=1)
        ax.text(tx0, y, f"({c[0]}, {c[1]})", fontsize=10.5, ha="left", va="center",
                fontweight="bold" if best else "normal")
        ax.text(tx1, y, f"${30 * c[0] + 40 * c[1]}", fontsize=10.5, ha="right", va="center",
                fontweight="bold" if best else "normal")
    ax.text((tx0 + tx1) / 2, ty - 6.75, "Profit = $30x + $40y", fontsize=10, color=GRAY, ha="center", va="center")
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 13.6)
    ax.set_xticks(range(0, 19, 2))
    ax.set_yticks(range(0, 14, 2))
    ax.set_xlabel("Chairs made per week (x)")
    ax.set_ylabel("Tables made per week (y)")
    save(fig, "lp-feasible-region")


@figure("queue-utilization-curve")
def queue_utilization_curve():
    fig, ax = chart(8, 4.4, left=0.12, right=0.96, bottom=0.16, top=0.95)
    rho = np.linspace(0, 0.957, 400)
    ax.axvspan(0.85, 1.0, color=GOLD_LIGHT, lw=0, zorder=0)
    ax.plot(rho, rho / (1 - rho), color=GREEN, lw=3)
    pts = [(0.5, "50% busy\nwait = 1 service time", (-0.02, 3.3), "right"),
           (0.8, "80% busy\nwait = 4", (-0.025, 6.6), "right"),
           (0.9, "90% busy\nwait = 9", (-0.03, 11.4), "right"),
           (0.95, "95% busy\nwait = 19", (-0.035, 19.6), "right")]
    for r, text, (dx, ty), ha in pts:
        w = r / (1 - r)
        ax.plot(r, w, "o", ms=9, mfc=GOLD, mec=GREEN, mew=2, zorder=5)
        ax.annotate(text, xy=(r - 0.006, w + 0.15), xytext=(r + dx, ty), fontsize=10.5, ha=ha, va="center",
                    linespacing=1.05, arrowprops=dict(arrowstyle="-", color=GRAY, lw=1))
    ax.text(0.925, 1.6, "A little more\nload, a lot\nmore waiting", ha="center", va="center", fontsize=10.5,
            fontweight="bold", color=GOLD_DARK, linespacing=1.05)
    ax.set_xlim(0, 1.0)
    ax.set_ylim(0, 22)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1.0], ["0%", "20%", "40%", "60%", "80%", "100%"])
    ax.set_yticks([0, 5, 10, 15, 20])
    ax.set_xlabel("Utilization: share of time the server is busy")
    ax.set_ylabel("Average wait in line\n(number of service times)", linespacing=1.1)
    save(fig, "queue-utilization-curve")


@figure("monte-carlo-mapping")
def monte_carlo_mapping():
    fig = plt.figure(figsize=(8, 4.9))
    ax = fig.add_axes([0.17, 0.5, 0.79, 0.45])
    demand = np.arange(6)
    prob = np.array([0.10, 0.16, 0.19, 0.30, 0.20, 0.05])
    pick = 2
    colors = [GOLD if d == pick else GREEN_MID for d in demand]
    ax.bar(demand, prob, color=colors, edgecolor=GREEN, lw=1.4, width=0.7)
    for d, p in zip(demand, prob):
        ax.text(d, p + 0.008, f"{p:.2f}", ha="center", va="bottom", fontsize=11, fontweight="bold")
    ax.set_ylim(0, 0.36)
    ax.set_yticks([0, 0.1, 0.2, 0.3])
    ax.set_xticks(demand)
    ax.tick_params(axis="x", length=0, labelsize=11.5, labelcolor=INK)
    ax.set_ylabel("Probability")
    ax.set_xlabel("Daily demand (units)", labelpad=3)

    bx = fig.add_axes([0.17, 0.04, 0.79, 0.31])
    bx.set_xlim(0, 100)
    bx.set_ylim(0, 1)
    bx.axis("off")
    edges = np.concatenate([[0], np.cumsum(prob) * 100])
    for d in demand:
        lo, hi = edges[d], edges[d + 1]
        bx.fill([lo, hi, hi, lo], [0.42, 0.42, 0.72, 0.72], fc=GOLD if d == pick else (GREEN_LIGHT if d % 2 == 0 else WHITE),
                ec=GREEN, lw=1.4)
        bx.text((lo + hi) / 2, 0.57, f"{int(lo):02d}–{int(hi) - 1:02d}", ha="center", va="center",
                fontsize=10.5 if hi - lo > 6 else 8.6, fontweight="bold" if d == pick else "normal")
        bx.text((lo + hi) / 2, 0.24, str(d), ha="center", va="center", fontsize=12,
                fontweight="bold", color=GOLD_DARK if d == pick else INK)
    bx.text(-2, 0.57, "Random number", ha="right", va="center", fontsize=11, fontweight="semibold", clip_on=False)
    bx.text(-2, 0.24, "Demand", ha="right", va="center", fontsize=11, fontweight="semibold", clip_on=False)
    bx.annotate("Draw 34: it lands in 26–44, so today's demand is 2", xy=(34.5, 0.73), xytext=(34.5, 0.96),
                ha="center", va="center", fontsize=11, fontweight="bold", color=GOLD_DARK,
                arrowprops=dict(arrowstyle="-|>", color=GOLD_DARK, lw=1.5))
    save(fig, "monte-carlo-mapping")


@figure("modeling-cycle")
def modeling_cycle():
    fig, ax = canvas(8, 4.8)
    cx, cy, rx, ry = 50, 30, 34, 21
    steps = ["1  Define the\nproblem", "2  Collect\ndata", "3  Build a\nmodel", "4  Solve it or\nrun experiments",
             "5  Check against\nthe real system", "6  Put the answer\nto work"]
    angles = [90, 30, -30, -90, -150, 150]
    pos = [(cx + rx * np.cos(np.radians(a)), cy + ry * np.sin(np.radians(a))) for a in angles]
    w, h = 25, 9.4
    for (x, y), text in zip(pos, steps):
        box(ax, x, y, w, h, text, fs=11, weight="semibold")
    box(ax, cx, cy + 2.5, 22, 9, "The real\nsystem", fc=GOLD_LIGHT, ec=GOLD, lw=2.2, fs=12, weight="bold")
    # arrows around the loop (clockwise)
    arrow(ax, pos[0][0] + 12.9, pos[0][1] - 1.5, pos[1][0] - 1, pos[1][1] + 5.1, color=GREEN, lw=2, rad=-0.18)
    arrow(ax, pos[1][0], pos[1][1] - 5.1, pos[2][0], pos[2][1] + 5.1, color=GREEN, lw=2)
    arrow(ax, pos[2][0] - 1, pos[2][1] - 5.1, pos[3][0] + 12.9, pos[3][1] + 1.5, color=GREEN, lw=2, rad=-0.18)
    arrow(ax, pos[3][0] - 12.9, pos[3][1] + 1.5, pos[4][0] + 1, pos[4][1] - 5.1, color=GREEN, lw=2, rad=-0.18)
    arrow(ax, pos[4][0], pos[4][1] + 5.1, pos[5][0], pos[5][1] - 5.1, color=GREEN, lw=2)
    arrow(ax, pos[5][0] + 1, pos[5][1] + 5.1, pos[0][0] - 12.9, pos[0][1] - 1.5, color=GREEN, lw=2, rad=-0.18)
    # revise loop
    arrow(ax, pos[4][0] + 12.9, pos[4][1], pos[2][0] - 12.9, pos[2][1], color=GOLD_DARK, lw=1.6, ls=(0, (4, 3)))
    label(ax, cx, pos[2][1] + 2.2, "Does not match? Revise the model.", fs=10, color=GOLD_DARK, weight="semibold")
    save(fig, "modeling-cycle")
