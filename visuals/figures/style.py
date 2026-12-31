"""House style for IMSE 111 teaching figures.

One look for every figure in the book: NDSU green and gold on an off-white
card, Source Sans 3 type, direct labels instead of legends, and gold reserved
for the one thing the student should look at first.
"""

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager as fm  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
OUT = ROOT / "images" / "figures"

# --- Palette (matches styles/custom.scss) ---------------------------------
GREEN = "#0A5640"  # NDSU green: structure, main series
GREEN_MID = "#4E9A7C"
GREEN_LIGHT = "#DDEDE5"
GOLD = "#FFC82E"  # NDSU gold: the focus of the figure
GOLD_LIGHT = "#FFEFC0"
GOLD_DARK = "#9A7200"  # gold that is readable as text
INK = "#1F2A2E"  # text
GRAY = "#5F6B70"  # secondary text
GRAY_MID = "#A9B2B5"
GRAY_LIGHT = "#E6E9E8"
BLUE = "#1D5F8C"  # second series when green and gold are taken
BLUE_LIGHT = "#D9E8F2"
RED = "#B5402D"  # problems, out-of-control points, losses
RED_LIGHT = "#F6DDD7"
PAPER = "#FBF9F3"  # figure background
WHITE = "#FFFFFF"

FIGURES = {}


def figure(name):
    """Register a drawing function under its catalog id."""

    def wrap(fn):
        FIGURES[name] = fn
        return fn

    return wrap


def setup():
    """Load fonts and set matplotlib defaults. Call once before drawing."""
    for path in sorted((HERE.parent / "fonts").glob("*.ttf")):
        fm.fontManager.addfont(str(path))
    available = {f.name for f in fm.fontManager.ttflist}
    family = "Source Sans 3" if "Source Sans 3" in available else "DejaVu Sans"
    mpl.rcParams.update(
        {
            "font.family": family,
            "font.size": 11.5,
            "text.color": INK,
            "axes.labelcolor": INK,
            "axes.edgecolor": GRAY,
            "axes.linewidth": 1.0,
            "axes.facecolor": PAPER,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.labelsize": 12,
            "axes.titlesize": 13,
            "axes.titleweight": "bold",
            "xtick.color": GRAY,
            "ytick.color": GRAY,
            "xtick.labelsize": 11,
            "ytick.labelsize": 11,
            "figure.facecolor": PAPER,
            "savefig.facecolor": PAPER,
            "lines.linewidth": 2.4,
            "lines.solid_capstyle": "round",
            "svg.hashsalt": "imse111",
            "svg.fonttype": "path",
            "text.parse_math": False,  # a dollar sign is a dollar sign
        }
    )
    return family


def canvas(w=8.0, h=4.5, xmax=100.0):
    """Blank drawing area for diagrams. x runs 0..xmax, y keeps the aspect."""
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, xmax * h / w)
    ax.axis("off")
    return fig, ax


def chart(w=8.0, h=4.5, left=0.11, right=0.96, bottom=0.15, top=0.94):
    """Axes for a data chart, with room for labels."""
    fig, ax = plt.subplots(figsize=(w, h))
    fig.subplots_adjust(left=left, right=right, bottom=bottom, top=top)
    ax.tick_params(length=4, width=1)
    return fig, ax


def box(ax, cx, cy, w, h, text="", fc=GREEN_LIGHT, ec=GREEN, tc=INK, fs=11.5, weight="normal",
        lw=1.6, r=1.2, ls="-", z=2, **kw):
    """Rounded box centered on (cx, cy) with centered text."""
    patch = FancyBboxPatch(
        (cx - w / 2 + r, cy - h / 2 + r), w - 2 * r, h - 2 * r,
        boxstyle=f"round,pad={r},rounding_size={r}", fc=fc, ec=ec, lw=lw, ls=ls, zorder=z,
    )
    ax.add_patch(patch)
    if text:
        ax.text(cx, cy, text, ha="center", va="center", color=tc, fontsize=fs, fontweight=weight,
                zorder=z + 1, linespacing=1.02, **kw)
    return patch


def arrow(ax, x1, y1, x2, y2, color=INK, lw=1.8, style="-|>", ls="-", rad=0.0, z=3, scale=14,
          shrink=0):
    """Arrow from (x1, y1) to (x2, y2). rad bends it."""
    patch = FancyArrowPatch(
        (x1, y1), (x2, y2), arrowstyle=style, mutation_scale=scale, color=color, lw=lw, ls=ls,
        connectionstyle=f"arc3,rad={rad}", zorder=z, shrinkA=shrink, shrinkB=shrink,
        joinstyle="round", capstyle="round",
    )
    ax.add_patch(patch)
    return patch


def label(ax, x, y, s, fs=11.5, color=INK, weight="normal", ha="center", va="center", style="normal",
          z=5, **kw):
    return ax.text(x, y, s, fontsize=fs, color=color, fontweight=weight, ha=ha, va=va,
                   fontstyle=style, zorder=z, linespacing=1.02, **kw)


def heading(ax, x, y, s, color=GRAY, fs=10, ha="center"):
    """Small all-caps column or panel heading."""
    return ax.text(x, y, s.upper(), fontsize=fs, color=color, fontweight="bold", ha=ha, va="center",
                   zorder=5)


def money(x, _pos=None):
    return f"${x:,.0f}"


def save(fig, name):
    """Write images/figures/<name>.svg and .png."""
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.svg", metadata={"Date": None, "Creator": "IMSE 111 visuals"})
    fig.savefig(OUT / f"{name}.png", dpi=220, metadata={"Software": "IMSE 111 visuals"})
    plt.close(fig)


def elbow(ax, pts, color=GREEN, lw=1.5, head=True, ls="-", z=1, scale=13):
    """Polyline through pts with square corners and an optional arrowhead at the end."""
    xs, ys = zip(*pts)
    if head:
        ax.plot(xs[:-1], ys[:-1], color=color, lw=lw, ls=ls, zorder=z, solid_capstyle="round",
                solid_joinstyle="round")
        arrow(ax, xs[-2], ys[-2], xs[-1], ys[-1], color=color, lw=lw, ls=ls, z=z, scale=scale)
    else:
        ax.plot(xs, ys, color=color, lw=lw, ls=ls, zorder=z, solid_capstyle="round",
                solid_joinstyle="round")
