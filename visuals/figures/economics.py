"""Figures about engineering economics."""

import numpy as np

from .style import (BLUE, GOLD, GOLD_DARK, GOLD_LIGHT, GRAY, GREEN, GREEN_LIGHT, INK, RED, RED_LIGHT,
                    WHITE, arrow, canvas, chart, figure, label, money, save)


@figure("compound-interest")
def compound_interest():
    fig, ax = chart(8, 4.4, left=0.11, right=0.8, bottom=0.15, top=0.95)
    n = np.arange(0, 11)
    simple = 1000 * (1 + 0.10 * n)
    comp = 1000 * 1.10 ** n
    ax.fill_between(n, simple, comp, color=GOLD_LIGHT, lw=0)
    ax.plot(n, simple, color=BLUE, lw=2, marker="o", ms=5)
    ax.plot(n, comp, color=GREEN, lw=3, marker="o", ms=6)
    kw = dict(fontsize=11.5, fontweight="bold", ha="left", va="center", clip_on=False, linespacing=1.05)
    ax.text(10.25, comp[-1], "Compound interest\n$2,594", color=GREEN, **kw)
    ax.text(10.25, simple[-1], "Simple interest\n$2,000", color=BLUE, **kw)
    ax.annotate("Year 3: $1,331", xy=(3, 1331), xytext=(1.2, 1750), fontsize=10.8, ha="center",
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
    ax.annotate("The gap is interest\nearned on interest", xy=(8.55, 2040), xytext=(5.3, 2380), fontsize=10.8,
                color=GOLD_DARK, fontweight="bold", ha="center", va="center", linespacing=1.05,
                arrowprops=dict(arrowstyle="-|>", color=GOLD_DARK, lw=1.3))
    ax.set_xlim(0, 10.1)
    ax.set_ylim(900, 2750)
    ax.set_xticks(n)
    ax.yaxis.set_major_formatter(money)
    ax.set_xlabel("Years")
    ax.set_ylabel("Balance")
    save(fig, "compound-interest")


@figure("cash-flow-diagram")
def cash_flow_diagram():
    fig, ax = canvas(8, 4.2)
    y0 = 28
    xs = [13 + 14 * k for k in range(6)]
    ax.plot([xs[0] - 4, xs[-1] + 5], [y0, y0], color=INK, lw=2, zorder=2)
    for k, x in enumerate(xs):
        ax.plot([x, x], [y0 - 0.9, y0 + 0.9], color=INK, lw=1.6, zorder=2)
        label(ax, x - (2.4 if k == 0 else 0), y0 - 3.4, str(k), fs=12, weight="bold")
    label(ax, xs[-1] + 9.5, y0 - 3.4, "end of year", fs=10, color=GRAY)
    # first cost
    arrow(ax, xs[0], y0, xs[0], y0 - 21, color=RED, lw=3.2, scale=20)
    label(ax, xs[0] + 2.2, y0 - 16.5, "$10,000", ha="left", weight="bold", color=RED, fs=13)
    label(ax, xs[0] + 2.2, y0 - 20.2, "pay for the machine today", ha="left", fs=10.5)
    # savings
    for x in xs[1:]:
        arrow(ax, x, y0, x, y0 + 7.5, color=GREEN, lw=3.2, scale=20)
    ax.plot([xs[1], xs[1], xs[4], xs[4]], [y0 + 9.3, y0 + 10.6, y0 + 10.6, y0 + 9.3], color=GREEN, lw=1.2)
    label(ax, (xs[1] + xs[4]) / 2, y0 + 15.2, "$3,000", weight="bold", color=GREEN, fs=13)
    label(ax, (xs[1] + xs[4]) / 2, y0 + 12.3, "saved at the end of every year", fs=10.5)
    # salvage
    arrow(ax, xs[5], y0 + 7.4, xs[5], y0 + 13.2, color=GOLD_DARK, lw=3.2, scale=20)
    label(ax, xs[5] + 2.2, y0 + 12.6, "+ $2,000", ha="left", weight="bold", color=GOLD_DARK, fs=13)
    label(ax, xs[5] + 2.2, y0 + 9.3, "resale value", ha="left", fs=10.5)
    # key
    label(ax, 62, 10.5, "Arrow up = money in.  Arrow down = money out.", fs=10.5, color=GRAY, ha="left")
    label(ax, 62, 6.8, "Interest rate: 10% per year", fs=10.5, color=GRAY, ha="left")
    save(fig, "cash-flow-diagram")


@figure("break-even-chart")
def break_even_chart():
    fig, ax = chart(8, 4.4, left=0.135, right=0.78, bottom=0.15, top=0.95)
    q = np.linspace(0, 4000, 200)
    fixed, var, price = 20000, 15, 25
    cost, rev = fixed + var * q, price * q
    ax.fill_between(q, cost, rev, where=q <= 2000, color=RED_LIGHT, lw=0)
    ax.fill_between(q, cost, rev, where=q >= 2000, color=GREEN_LIGHT, lw=0)
    ax.plot(q, np.full_like(q, fixed), color=GRAY, lw=1.8, ls=(0, (5, 3)))
    ax.plot(q, cost, color=RED, lw=2.4)
    ax.plot(q, rev, color=GREEN, lw=3)
    ax.plot([2000, 2000], [0, 50000], color=INK, lw=1.2, ls=(0, (4, 3)))
    ax.plot(2000, 50000, "o", ms=12, mfc=GOLD, mec=GREEN, mew=2.2, zorder=5)
    ax.annotate("Break-even point\n2,000 units, $50,000", xy=(1930, 51500), xytext=(250, 76000), fontsize=11.5,
                fontweight="bold", ha="left", va="center", linespacing=1.05,
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3))
    ax.text(820, 27500, "Loss", color=RED, fontsize=12.5, fontweight="bold", ha="center", va="center")
    ax.text(3350, 76500, "Profit", color=GREEN, fontsize=12.5, fontweight="bold", ha="center", va="center")
    kw = dict(fontsize=11.5, fontweight="bold", ha="left", va="center", clip_on=False, linespacing=1.05)
    ax.text(4070, 100000, "Revenue\n$25 per unit", color=GREEN, **kw)
    ax.text(4070, 80000, "Total cost\nfixed + $15 per unit", color=RED, **kw)
    ax.text(4070, 20000, "Fixed cost\n$20,000", color=GRAY, **kw)
    ax.set_xlim(0, 4000)
    ax.set_ylim(0, 105000)
    ax.set_xticks([0, 1000, 2000, 3000, 4000], ["0", "1,000", "2,000", "3,000", "4,000"])
    ax.yaxis.set_major_formatter(money)
    ax.set_xlabel("Units made and sold")
    ax.set_ylabel("Dollars")
    save(fig, "break-even-chart")
