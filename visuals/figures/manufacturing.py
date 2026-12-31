"""Figures about manufacturing processes, production systems, and design."""

import numpy as np

from .style import (GOLD, GOLD_DARK, GOLD_LIGHT, GRAY, GRAY_MID, GREEN, GREEN_LIGHT, INK, RED,
                    WHITE, arrow, box, canvas, chart, elbow, figure, label, save)


@figure("manufacturing-process-families")
def manufacturing_process_families():
    fig, ax = canvas(8, 5.0)
    rows = [56.5 - i * 7.3 for i in range(8)]
    h = 5.9

    def mid(a, b):
        return (rows[a] + rows[b]) / 2

    def link(x1, y1, x2, y2):
        xm = (x1 + x2) / 2
        elbow(ax, [(x1, y1), (xm, y1), (xm, y2), (x2, y2)], head=False, lw=1.4)

    root = (8, mid(0, 7))
    box(ax, *root, 14, 9, "Manufacturing\nprocesses", fc=GREEN, tc=WHITE, weight="bold", fs=11)
    l1 = {"Processing\noperations": mid(0, 5), "Assembly\noperations": mid(6, 7)}
    for text, y in l1.items():
        box(ax, 25.5, y, 15, 8, text, weight="semibold", fs=11)
        link(15, root[1], 18, y)

    l2 = [("Shaping", mid(0, 3), 0), ("Property\nenhancing", rows[4], 0),
          ("Surface\nprocessing", rows[5], 0), ("Permanent\njoining", rows[6], 1),
          ("Mechanical\nfastening", rows[7], 1)]
    parents = list(l1.values())
    for text, y, p in l2:
        box(ax, 43.5, y, 15, h, text, fc=WHITE, fs=10.8)
        link(33, parents[p], 36, y)

    l3 = ["Solidification", "Deformation", "Material\nremoval", "Additive"]
    for i, text in enumerate(l3):
        box(ax, 62, rows[i], 16, h, text, fc=GOLD_LIGHT, ec=GOLD, fs=10.8, lw=2)
        link(51, mid(0, 3), 54, rows[i])

    notes = [
        (71.5, "Liquid hardens in a mold", "casting, injection molding"),
        (71.5, "A solid is pressed into shape", "forging, rolling, bending"),
        (71.5, "Extra material is cut away", "turning, milling, drilling"),
        (71.5, "Built up layer by layer", "3D printing"),
        (52.5, "Changes strength or hardness, not shape", "heat treatment"),
        (52.5, "Cleans or covers the surface", "polishing, painting, plating"),
        (52.5, "Parts become one piece", "welding, brazing, adhesive bonding"),
        (52.5, "Parts can be taken apart again", "bolts, screws, rivets, snap fits"),
    ]
    for y, (x, what, examples) in zip(rows, notes):
        label(ax, x, y + 1.35, what, fs=10.3, ha="left", weight="semibold")
        label(ax, x, y - 1.55, examples, fs=10, ha="left", color=GRAY, style="italic")
    save(fig, "manufacturing-process-families")


@figure("product-process-matrix")
def product_process_matrix():
    fig, ax = canvas(8, 4.8)
    ox, oy = 11, 8
    ax.fill([ox + 3, ox + 27, 97, 97, 73, ox + 3], [56, 56, 22, oy + 1.5, oy + 1.5, 44],
            color=GREEN_LIGHT, zorder=0, lw=0)
    arrow(ax, ox, oy, 98.5, oy, color=INK, lw=1.6)
    arrow(ax, ox, oy, ox, 58.5, color=INK, lw=1.6)
    label(ax, 55, 3.3, "Production volume", fs=12, weight="semibold")
    label(ax, ox + 1, 4.6, "low", fs=10, color=GRAY, ha="left")
    label(ax, 97, 4.6, "high", fs=10, color=GRAY, ha="right")
    label(ax, 4.3, 33, "Product variety", fs=12, weight="semibold", rotation=90)
    label(ax, 7.6, oy + 1.5, "low", fs=10, color=GRAY, rotation=90, va="bottom")
    label(ax, 7.6, 57, "high", fs=10, color=GRAY, rotation=90, va="top")

    spots = [
        (26, 49.5, "Job shop", "custom parts, prototypes"),
        (45.5, 38.5, "Batch", "bakery items, clothing"),
        (65, 27.5, "Assembly line", "cars, phones, appliances"),
        (84, 16.5, "Continuous flow", "gasoline, paper, sugar"),
    ]
    for x, y, name, ex in spots:
        box(ax, x, y, 24, 9.4, fc=WHITE, ec=GREEN, lw=1.8)
        label(ax, x, y + 1.7, name, fs=12.5, weight="bold", color=GREEN)
        label(ax, x, y - 2.0, ex, fs=9.8, color=GRAY)
    label(ax, 78, 49, "Too flexible for the volume:\neach unit costs too much", fs=10, color=GRAY,
          style="italic")
    label(ax, 31, 17.5, "Too rigid for the variety:\ncannot make what\ncustomers ask for", fs=10,
          color=GRAY, style="italic")
    save(fig, "product-process-matrix")


@figure("design-change-cost")
def design_change_cost():
    fig, ax = chart(8, 4.3, left=0.09, bottom=0.2, top=0.95)
    x = np.linspace(0, 3, 200)
    cost = 0.05 + 0.9 * (np.exp(1.3 * x) - 1) / (np.exp(3.9) - 1)
    free = 0.03 + 0.93 * np.exp(-1.05 * x)
    ax.axvspan(-0.15, 1.0, color=GOLD_LIGHT, lw=0, zorder=0)
    ax.plot(x, free, color=GREEN)
    ax.plot(x, cost, color=RED)
    ax.set_xlim(-0.15, 3.15)
    ax.set_ylim(0, 1.05)
    ax.set_xticks([0, 1, 2, 3], ["Concept", "Detailed\ndesign", "Prototype\nand tooling", "Production"])
    ax.set_yticks([0.06, 0.97], ["Low", "High"])
    ax.tick_params(axis="y", length=0)
    ax.tick_params(axis="x", labelsize=11.5, labelcolor=INK)
    ax.text(0.42, 0.24, "Design for\nmanufacturing pays\noff most here", ha="center", va="center",
            fontsize=11, fontweight="semibold", color=GOLD_DARK, linespacing=1.02)
    ax.text(0.5, 0.71, "Freedom to change\nthe design", color=GREEN, fontsize=11.5,
            fontweight="semibold", ha="left", va="center", linespacing=1.02)
    ax.text(2.42, 0.62, "Cost of making\na change", color=RED, fontsize=11.5, fontweight="semibold",
            ha="right", va="center", linespacing=1.02)
    save(fig, "design-change-cost")
