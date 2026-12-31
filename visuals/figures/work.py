"""Figures about work measurement and human factors."""

import numpy as np

from .style import (BLUE, GOLD, GOLD_DARK, GOLD_LIGHT, GRAY, GREEN, GREEN_LIGHT, GREEN_MID, INK,
                    arrow, canvas, chart, figure, label, save)


@figure("standard-time-buildup")
def standard_time_buildup():
    fig, ax = canvas(8, 3.7)
    x0, scale, h = 27, 50, 6.4
    rows = [
        (38.5, "Observed time", [(0.93, GREEN)], "0.93 min",
         "Average stopwatch time for one box, over 5 cycles"),
        (25.0, "Normal time", [(0.93, GREEN), (0.07, GREEN_MID)], "1.00 min",
         "Adjusted for how fast the worker was (performance rating)"),
        (11.5, "Standard time", [(0.93, GREEN), (0.07, GREEN_MID), (0.15, GOLD)], "1.15 min",
         "Normal time plus 15% allowances for personal needs, fatigue, and delays"),
    ]
    for y, name, parts, value, note in rows:
        label(ax, x0 - 2, y, name, ha="right", weight="bold", fs=12.5)
        x = x0
        for t, color in parts:
            ax.barh(y, t * scale, left=x, height=h, color=color, zorder=2, lw=0)
            x += t * scale
        label(ax, x + 1.5, y, value, ha="left", weight="bold", fs=12.5,
              color=GOLD_DARK if len(parts) == 3 else INK)
        label(ax, x0, y - 5.4, note, ha="left", fs=10.2, color=GRAY)
    ax.plot([x0, x0], [5, 43.5], color=INK, lw=1.2, zorder=3)
    label(ax, x0 + 0.965 * scale, 30.2, "rating", fs=9.5, color=GREEN_MID, weight="bold")
    label(ax, x0 + 1.075 * scale, 16.7, "allowances", fs=9.5, color=GOLD_DARK, weight="bold")
    save(fig, "standard-time-buildup")


@figure("anthropometry-percentiles")
def anthropometry_percentiles():
    fig, ax = chart(8, 4.3, left=0.04, right=0.96, bottom=0.2, top=0.97)
    z = np.linspace(-3.6, 3.6, 400)
    pdf = np.exp(-z ** 2 / 2) / np.sqrt(2 * np.pi)
    zc = 1.645
    ax.fill_between(z, pdf, where=abs(z) <= zc, color=GREEN_LIGHT, lw=0)
    ax.fill_between(z, pdf, where=z <= -zc, color=GOLD, lw=0)
    ax.fill_between(z, pdf, where=z >= zc, color=GOLD, lw=0)
    ax.plot(z, pdf, color=GREEN)
    for x in (-zc, zc):
        ax.plot([x, x], [0, 0.33], color=INK, lw=1.4, ls=(0, (4, 3)))
    ax.plot([0, 0], [0, 0.399], color=GREEN, lw=1.2, ls=(0, (2, 3)))
    ax.set_xlim(-3.6, 3.6)
    ax.set_ylim(0, 0.47)
    ax.spines["left"].set_visible(False)
    ax.set_yticks([])
    ax.set_xticks([-zc, 0, zc], ["5th percentile", "50th percentile\n(average)", "95th percentile"])
    ax.tick_params(axis="x", labelsize=11.5, labelcolor=INK)
    ax.set_xlabel("Body dimension, for example standing height", labelpad=8)
    ax.text(0, 0.17, "90% of people", ha="center", fontsize=15, fontweight="bold", color=GREEN)
    ax.annotate("", xy=(-zc, 0.105), xytext=(zc, 0.105),
                arrowprops=dict(arrowstyle="<|-|>", color=GREEN, lw=1.6, mutation_scale=14))
    ax.text(0, 0.065, "Adjustable designs cover this range", ha="center", fontsize=11, color=INK)
    ax.text(-2.55, 0.035, "5%", ha="center", fontsize=10.5, fontweight="bold", color=GOLD_DARK)
    ax.text(2.55, 0.035, "5%", ha="center", fontsize=10.5, fontweight="bold", color=GOLD_DARK)
    for x, head, body in ((-zc, "Reach", "design for the smallest users,\nso everyone can reach"),
                          (zc, "Clearance", "design for the largest users,\nso everyone can fit")):
        ax.text(x, 0.425, head, ha="center", va="center", fontsize=12, fontweight="bold", color=GREEN)
        ax.text(x, 0.375, body, ha="center", va="center", fontsize=10.5, linespacing=1.05)
    save(fig, "anthropometry-percentiles")
