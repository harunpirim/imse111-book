"""Figures about layout, supply chains, and inventory."""

import numpy as np

from .style import (BLUE, BLUE_LIGHT, GOLD, GOLD_DARK, GOLD_LIGHT, GRAY, GRAY_LIGHT, GRAY_MID,
                    GREEN, GREEN_LIGHT, GREEN_MID, INK, WHITE, arrow, box, canvas, chart, figure,
                    label, money, save)


@figure("layout-types")
def layout_types():
    fig, ax = canvas(8, 5.4)
    pw, ph = 47, 31

    def panel(px, py, title, note):
        box(ax, px + pw / 2, py + ph / 2, pw, ph, fc=WHITE, ec=GRAY_MID, lw=1.1, z=0)
        label(ax, px + 2.5, py + ph - 3.6, title, ha="left", weight="bold", color=GREEN, fs=12.5)
        label(ax, px + 2.5, py + 3.0, note, ha="left", fs=10, color=GRAY)

    # (a) product layout
    px, py = 2, 35
    panel(px, py, "Product layout (line)", "One product, high volume: a car assembly line")
    xs = [px + 8.5 + i * 10 for i in range(4)]
    for i, x in enumerate(xs):
        box(ax, x, py + 16, 6.6, 6.6, str(i + 1), weight="bold")
    arrow(ax, px + 1.2, py + 16, xs[0] - 3.6, py + 16, color=GREEN)
    for a, b in zip(xs, xs[1:]):
        arrow(ax, a + 3.6, py + 16, b - 3.6, py + 16, color=GREEN)
    arrow(ax, xs[-1] + 3.6, py + 16, px + pw - 1.2, py + 16, color=GREEN)

    # (b) process layout
    px, py = 51, 35
    panel(px, py, "Process layout (functional)", "Similar machines together: a machine shop")
    dept = {"Lathes": (px + 11, py + 20.5), "Mills": (px + 36, py + 20.5),
            "Drills": (px + 11, py + 10), "Paint": (px + 36, py + 10)}
    for name, (x, y) in dept.items():
        box(ax, x, y, 14, 6.4, name, fc=GRAY_LIGHT, ec=GRAY, fs=10.8)
    lx, ly = dept["Lathes"]
    mx, my = dept["Mills"]
    dx, dy = dept["Drills"]
    qx, qy = dept["Paint"]
    arrow(ax, lx + 7.3, ly + 1, mx - 7.3, my + 1, color=GREEN)            # job A lathe -> mill
    arrow(ax, mx - 7.3, my - 2.3, dx + 7.3, dy + 2.3, color=GREEN)        # job A mill -> drill
    arrow(ax, dx + 7.3, dy - 1, qx - 7.3, qy - 1, color=GREEN)            # job A drill -> paint
    arrow(ax, dx + 4, dy + 3.5, lx + 4, ly - 3.5, color=GOLD_DARK, ls=(0, (4, 2.5)))   # job B
    arrow(ax, lx + 7.3, ly - 2.3, qx - 7.3, qy + 2.3, color=GOLD_DARK, ls=(0, (4, 2.5)))
    label(ax, px + 23.5, py + 23.6, "job A", fs=9.2, color=GREEN, weight="bold")
    label(ax, px + 6.2, py + 15.2, "job B", fs=9.2, color=GOLD_DARK, weight="bold")

    # (c) cellular layout
    px, py = 2, 2
    panel(px, py, "Cellular layout", "A small line for each family of similar parts")
    for k, (cx, color, ls) in enumerate(((px + 12.5, GREEN, "-"), (px + 35, GOLD_DARK, (0, (4, 2.5))))):
        box(ax, cx, py + 15.3, 19.5, 15.5, fc=GOLD_LIGHT if k else GREEN_LIGHT, ec=color, lw=1.3,
            ls=(0, (2, 2)), z=1)
        m = [(cx - 5.5, py + 11.5), (cx - 5.5, py + 19.5), (cx + 5.5, py + 19.5), (cx + 5.5, py + 11.5)]
        names = ["L", "M", "D", "G"] if k == 0 else ["M", "D", "D", "P"]
        for (x, y), n in zip(m, names):
            box(ax, x, y, 5.2, 5.2, n, fc=WHITE, ec=GRAY, fs=10, weight="bold", lw=1.2, r=0.8)
        arrow(ax, m[0][0], m[0][1] + 2.9, m[1][0], m[1][1] - 2.9, color=color, lw=1.5, scale=11)
        arrow(ax, m[1][0] + 2.9, m[1][1], m[2][0] - 2.9, m[2][1], color=color, lw=1.5, scale=11)
        arrow(ax, m[2][0], m[2][1] - 2.9, m[3][0], m[3][1] + 2.9, color=color, lw=1.5, scale=11)
        label(ax, cx, py + 15.5, f"cell {k + 1}", fs=9.2, color=color, weight="bold")

    # (d) fixed-position layout
    px, py = 51, 2
    panel(px, py, "Fixed-position layout", "Product too big to move: an airplane, a building")
    cx, cy = px + pw / 2, py + 15.3
    box(ax, cx, cy, 15, 7.5, "Product\nstays put", fc=GOLD_LIGHT, ec=GOLD, lw=2, fs=10.5, weight="semibold")
    around = [("Workers", -17, 5.2), ("Tools", 17, 5.2), ("Materials", -17, -5.2), ("Equipment", 17, -5.2)]
    for name, ox, oy in around:
        box(ax, cx + ox, cy + oy, 11.5, 5, name, fc=WHITE, fs=9.8)
        s = 1 if ox < 0 else -1
        arrow(ax, cx + ox + s * 6, cy + oy * 0.8, cx - s * 7.9, cy + oy * 0.35, color=GREEN, lw=1.5, scale=11)
    save(fig, "layout-types")


@figure("supply-chain-flows")
def supply_chain_flows():
    fig, ax = canvas(8, 3.7)
    stages = [("Supplier", "raw materials"), ("Manufacturer", "makes it"), ("Distributor", "stores and ships"),
              ("Retailer", "sells it"), ("Customer", "buys and uses it")]
    xs = [10.5 + i * 19.75 for i in range(5)]
    y = 24
    for x, (name, role) in zip(xs, stages):
        last = name == "Customer"
        box(ax, x, y, 16.5, 10, fc=GOLD_LIGHT if last else WHITE, ec=GOLD if last else GREEN, lw=2 if last else 1.6)
        label(ax, x, y + 1.7, name, weight="bold", fs=11.8)
        label(ax, x, y - 2.1, role, fs=9.8, color=GRAY)
    for a, b in zip(xs, xs[1:]):
        arrow(ax, a + 8.6, y, b - 8.6, y, color=GREEN, lw=2)
    arrow(ax, xs[0] - 8, 37.5, xs[-1] + 8, 37.5, color=GREEN, lw=2.6, scale=18)
    label(ax, 50, 41.2, "Materials and products flow downstream", color=GREEN, weight="bold", fs=11.5)
    arrow(ax, xs[-1] + 8, 11.5, xs[0] - 8, 11.5, color=GOLD_DARK, lw=2.6, scale=18)
    label(ax, 50, 14.3, "Orders and money flow upstream", color=GOLD_DARK, weight="bold", fs=11.5)
    arrow(ax, xs[0] - 8, 3.3, xs[-1] + 8, 3.3, color=BLUE, lw=2, ls=(0, (4, 3)), style="<|-|>", scale=16)
    label(ax, 50, 6.1, "Information flows both ways", color=BLUE, weight="bold", fs=11.5)
    save(fig, "supply-chain-flows")


@figure("inventory-sawtooth")
def inventory_sawtooth():
    fig, ax = chart(8, 4.3, left=0.1, right=0.97, bottom=0.15, top=0.93)
    t = [0, 4, 4, 8, 8, 12]
    q = [400, 0, 400, 0, 400, 0]
    ax.fill_between(t, q, color=GREEN_LIGHT, lw=0)
    ax.plot(t, q, color=GREEN)
    ax.axhline(200, color=GOLD_DARK, lw=1.8, ls=(0, (5, 3)))
    ax.text(3.85, 236, "Average inventory\n= Q / 2 = 200", color=GOLD_DARK, fontweight="bold",
            ha="right", va="center", fontsize=11, linespacing=1.05)
    ax.axhline(100, color=BLUE, lw=1.5, ls=(0, (1.5, 2.5)))
    ax.text(0.15, 78, "Reorder point = 100", color=BLUE, fontweight="bold", ha="left", fontsize=10.5)
    for x in (3, 7, 11):
        ax.plot(x, 100, "o", ms=8, mfc=BLUE, mec="white", mew=1.5, zorder=5)
    ax.annotate("Place an order", xy=(3, 100), xytext=(1.75, 30), fontsize=10.5, ha="center",
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
    ax.annotate("It arrives one month\nlater (lead time)", xy=(4, 398), xytext=(5.55, 432), fontsize=10.5,
                ha="center", va="center", linespacing=1.05, annotation_clip=False,
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
    ax.annotate("", xy=(7.7, 0), xytext=(7.7, 400),
                arrowprops=dict(arrowstyle="<|-|>", color=INK, lw=1.3, mutation_scale=12))
    ax.text(7.55, 325, "Order size\nQ = 400", fontsize=10.5, ha="right", va="center", linespacing=1.05)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 455)
    ax.set_xticks(range(0, 13, 2))
    ax.set_yticks([0, 100, 200, 300, 400])
    ax.set_xlabel("Month")
    ax.set_ylabel("Units in stock")
    save(fig, "inventory-sawtooth")


@figure("eoq-cost-curves")
def eoq_cost_curves():
    fig, ax = chart(8, 4.4, left=0.1, right=0.83, bottom=0.15, top=0.95)
    D, S, H = 1200, 5.0, 1.2
    q = np.linspace(25, 300, 300)
    order, hold = D / q * S, q / 2 * H
    ax.plot(q, hold, color=BLUE, lw=2)
    ax.plot(q, order, color=GOLD_DARK, lw=2)
    ax.plot(q, order + hold, color=GREEN, lw=3.2)
    ax.plot([100, 100], [0, 120], color=INK, lw=1.2, ls=(0, (4, 3)))
    ax.plot(100, 120, "o", ms=12, mfc=GOLD, mec=GREEN, mew=2.2, zorder=5)
    ax.plot(100, 60, "o", ms=7, mfc="white", mec=INK, mew=1.5, zorder=5)
    ax.annotate("Lowest total cost: $120 per year\nat EOQ = 100 units", xy=(100, 124), xytext=(128, 216),
                fontsize=11.5, fontweight="bold", ha="left", va="center", linespacing=1.05,
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.3, connectionstyle="arc3,rad=0.2"))
    ax.annotate("Here ordering cost\n= holding cost = $60", xy=(102, 57), xytext=(120, 18), fontsize=10.5,
                ha="left", va="center", linespacing=1.05, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.1))
    kw = dict(fontsize=11.5, fontweight="bold", va="center", ha="left", clip_on=False, linespacing=1.05)
    ax.text(304, 213, "Total cost", color=GREEN, **kw)
    ax.text(304, 174, "Holding cost\n(Q / 2) × H", color=BLUE, **kw)
    ax.text(304, 21, "Ordering cost\n(D / Q) × S", color=GOLD_DARK, **kw)
    ax.set_xlim(0, 300)
    ax.set_ylim(0, 260)
    ax.set_xticks([0, 50, 100, 150, 200, 250, 300])
    ax.yaxis.set_major_formatter(money)
    ax.set_xlabel("Order size Q (units per order)")
    ax.set_ylabel("Cost per year")
    save(fig, "eoq-cost-curves")
