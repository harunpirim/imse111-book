"""Draws the diagram figures for Weeks 5, 7, and 13.

Run from the repository root:

    python images/make_figures.py

Needs matplotlib. The PNG files it writes are committed, so the book
renders without running this script.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch

GREEN, GOLD = "#0A5640", "#FFC82E"
INK, PAPER, PALE_GOLD, PALE_GREEN = "#1F2A27", "#FFFFFF", "#FFF3C9", "#E3EFEA"
ROOT = Path(__file__).resolve().parent

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12})


def save(fig, relpath):
    out = ROOT / relpath
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=200, facecolor=PAPER, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    print("wrote", out.relative_to(ROOT.parent))


def box(ax, x, y, text, w=3.3, h=0.95, face=PALE_GREEN, edge=GREEN, bold=False, size=11.5):
    ax.add_patch(
        FancyBboxPatch(
            (x - w / 2, y - h / 2), w, h,
            boxstyle="round,pad=0.02,rounding_size=0.12",
            facecolor=face, edgecolor=edge, linewidth=1.8,
        )
    )
    ax.text(x, y, text, ha="center", va="center", color=INK, fontsize=size,
            fontweight="bold" if bold else "normal", linespacing=1.25)


def arrow(ax, p, q, color=GREEN, style="-|>", lw=2.0, ls="-", shrink=0):
    ax.add_patch(
        FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=16, color=color,
                        linewidth=lw, linestyle=ls, shrinkA=shrink, shrinkB=shrink)
    )


def v_model():
    fig, ax = plt.subplots(figsize=(12, 6.4))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 8.2)
    ax.axis("off")

    left = [
        (1.9, 6.6, "Stakeholder needs"),
        (3.3, 5.0, "System requirements"),
        (4.7, 3.4, "Subsystem design"),
        (6.1, 1.8, "Component design"),
    ]
    right = [
        (14.1, 6.6, "Validation"),
        (12.7, 5.0, "System verification"),
        (11.3, 3.4, "Subsystem integration\nand tests"),
        (9.9, 1.8, "Component tests"),
    ]
    w = 3.3
    for (x, y, t) in left:
        box(ax, x, y, t, w=w)
    for (x, y, t) in right:
        box(ax, x, y, t, w=w, face=PALE_GOLD)
    box(ax, 8.0, 0.5, "Build", w=2.2, h=0.8, face=GOLD, bold=True)

    # Down the left arm and up the right arm.
    for a, b in zip(left[:-1], left[1:]):
        arrow(ax, (a[0] + 0.3, a[1] - 0.5), (b[0] - 0.3, b[1] + 0.5))
    for a, b in zip(right[:0:-1], right[-2::-1]):
        arrow(ax, (a[0] + 0.3, a[1] + 0.5), (b[0] - 0.3, b[1] - 0.5))
    arrow(ax, (6.5, 1.3), (7.3, 0.92))
    arrow(ax, (8.7, 0.92), (9.5, 1.3))

    # Each level on the right checks the same level on the left.
    for (lx, ly, _), (rx, ry, _) in zip(left, right):
        arrow(ax, (rx - w / 2 - 0.08, ry), (lx + w / 2 + 0.08, ry), color="#6B7772",
              style="-|>", lw=1.4, ls=(0, (4, 3)))
    ax.text(8.0, 6.83, "Did we build the right system?", ha="center", va="bottom",
            color=INK, fontsize=11, style="italic")
    ax.text(8.0, 5.23, "Did we build the system right?", ha="center", va="bottom",
            color=INK, fontsize=11, style="italic")

    ax.text(1.9, 7.75, "Define and break down", ha="center", color=GREEN, fontsize=13.5,
            fontweight="bold")
    ax.text(14.1, 7.75, "Integrate and check", ha="center", color="#8A6A00", fontsize=13.5,
            fontweight="bold")
    save(fig, "week05/v-model.png")


def automation_types():
    fig, ax = plt.subplots(figsize=(9, 5.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(INK)
        ax.spines[side].set_linewidth(1.6)
    ax.set_xticks([1.2, 5, 8.8])
    ax.set_xticklabels(["Low", "Medium", "High"])
    ax.set_yticks([1.2, 5, 8.8])
    ax.set_yticklabels(["Low", "Medium", "High"])
    ax.tick_params(length=0, labelsize=11, colors=INK)
    ax.set_xlabel("Production quantity (units per year)", fontsize=12.5, color=INK, labelpad=10)
    ax.set_ylabel("Product variety (number of different products)", fontsize=12.5, color=INK,
                  labelpad=10)

    shapes = [
        (1.15, 8.95, 1.9, 1.7, 0, "#EDEDE6", "#6B7772", "Manual\nproduction"),
        (3.6, 6.9, 3.6, 2.5, -28, PALE_GREEN, GREEN, "Programmable\nautomation"),
        (5.6, 4.7, 3.6, 2.5, -28, PALE_GOLD, "#B58A00", "Flexible\nautomation"),
        (7.9, 2.2, 3.6, 2.5, -28, GOLD, GREEN, "Fixed\nautomation"),
    ]
    for (x, y, w, h, ang, face, edge, label) in shapes:
        ax.add_patch(Ellipse((x, y), w, h, angle=ang, facecolor=face, edgecolor=edge,
                             linewidth=2, alpha=0.95))
        ax.text(x, y, label, ha="center", va="center", fontsize=12, color=INK,
                fontweight="bold", linespacing=1.2)
    save(fig, "week07/automation-types.png")


def cash_flow():
    fig, ax = plt.subplots(figsize=(8.6, 4.8))
    ax.set_xlim(-0.6, 3.7)
    ax.set_ylim(-12.5, 7.6)
    ax.axis("off")
    ax.plot([-0.25, 3.35], [0, 0], color=INK, linewidth=2)
    for t in range(4):
        ax.plot([t, t], [-0.25, 0.25], color=INK, linewidth=2)
    ax.text(3.55, 0, "Year", ha="left", va="center", color=INK, fontsize=12)
    for t in (1, 2, 3):
        ax.text(t + 0.12, -0.9, str(t), ha="left", va="center", color=INK, fontsize=12)
    ax.text(0.12, 0.9, "0", ha="left", va="center", color=INK, fontsize=12)

    arrow(ax, (0, 0), (0, -10), color="#B3261E", lw=3)
    ax.text(0.12, -9.6, r"\$10,000 first cost", ha="left", va="center", color="#B3261E",
            fontsize=12.5, fontweight="bold")
    for t in (1, 2, 3):
        arrow(ax, (t, 0), (t, 4), color=GREEN, lw=3)
        ax.text(t - 0.1, 2.2, r"\$4,000", ha="right", va="center", color=GREEN, fontsize=12.5,
                fontweight="bold")
    arrow(ax, (3, 4.15), (3, 5.5), color="#B58A00", lw=3)
    ax.text(3.1, 5.0, "\\$1,000\nsalvage", ha="left", va="center", color="#8A6A00",
            fontsize=12, fontweight="bold", linespacing=1.15)
    ax.text(1.65, 6.9, "Up arrows are money in. Down arrows are money out. MARR = 10% per year.",
            ha="center", va="center", color=INK, fontsize=11.5)
    save(fig, "week13/cash-flow-diagram.png")


if __name__ == "__main__":
    v_model()
    automation_types()
    cash_flow()
