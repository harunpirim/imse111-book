"""Draw the figures of the Quantitative Core chapters.

    pip install matplotlib numpy
    python core/figures.py            # all figures
    python core/figures.py normal clt # only figures whose name contains a word

Writes images/core/<name>.png (1760 px wide) and <name>.svg. Quarto does not
run this script. The images are committed, so the book builds without Python.

House style: NDSU green carries the structure, NDSU gold marks the one thing
to look at first, labels sit on the drawing, and there is no title inside the
figure (the caption does that job). The palette and defaults below match
styles/custom.scss and the book's other teaching figures.

Every figure is drawn from the same numbers as the worked example next to it,
and every random draw uses a fixed seed, so the files are reproducible.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib import font_manager as fm  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "core"

GREEN = "#0A5640"
GREEN_MID = "#4E9A7C"
GREEN_LIGHT = "#DDEDE5"
GOLD = "#FFC82E"
GOLD_LIGHT = "#FFEFC0"
GOLD_DARK = "#9A7200"
INK = "#1F2A2E"
GRAY = "#5F6B70"
GRAY_MID = "#A9B2B5"
GRAY_LIGHT = "#E6E9E8"
BLUE = "#1D5F8C"
RED = "#B5402D"
PAPER = "#FBF9F3"
WHITE = "#FFFFFF"

FIGURES = {}


def figure(fn):
    FIGURES[fn.__name__.replace("_", "-")] = fn
    return fn


def setup():
    """Load Source Sans 3 if its .ttf files are in visuals/fonts/, else fall back."""
    for path in sorted((ROOT / "visuals" / "fonts").glob("*.ttf")):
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
            "mathtext.fontset": "custom",
            "mathtext.rm": family,
            "mathtext.it": f"{family}:italic",
            "mathtext.bf": f"{family}:bold",
        }
    )
    return family


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.svg", metadata={"Date": None, "Creator": "IMSE 111 core figures"})
    fig.savefig(OUT / f"{name}.png", dpi=220, metadata={"Software": "IMSE 111 core figures"})
    plt.close(fig)


def phi(z):
    """Standard normal cumulative distribution."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def normal_pdf(x, mu=0.0, sigma=1.0):
    return np.exp(-((x - mu) ** 2) / (2 * sigma**2)) / (sigma * np.sqrt(2 * np.pi))


# --- Probability -----------------------------------------------------------


@figure
def normal_curve():
    fig, ax = plt.subplots(figsize=(8, 4.2))
    fig.subplots_adjust(left=0.04, right=0.96, bottom=0.16, top=0.97)
    x = np.linspace(-3.9, 3.9, 600)
    y = normal_pdf(x)
    for k, color in ((3, GREEN_LIGHT), (2, "#A9D0BE"), (1, GREEN_MID)):
        m = np.abs(x) <= k
        ax.fill_between(x[m], y[m], color=color, lw=0)
    ax.plot(x, y, color=GREEN, lw=2.6)
    for k in (-3, -2, -1, 1, 2, 3):
        ax.plot([k, k], [0, normal_pdf(np.array([k]))[0]], color=WHITE, lw=1.2)
    # brackets with the three probabilities
    for k, yb, text in ((1, 0.455, "68.3% within 1σ"), (2, 0.515, "95.4% within 2σ"), (3, 0.575, "99.7% within 3σ")):
        ax.annotate("", xy=(-k, yb), xytext=(k, yb), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.3))
        ax.text(0, yb + 0.012, text, ha="center", va="bottom", fontsize=11.5,
                fontweight="bold" if k == 3 else "normal", color=GOLD_DARK if k == 3 else INK)
        for s in (-k, k):
            ax.plot([s, s], [normal_pdf(np.array([s]))[0] + 0.01, yb], color=GRAY_MID, lw=0.9, ls=(0, (3, 3)))
    ax.set_ylim(0, 0.64)
    ax.set_xlim(-3.9, 3.9)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks(range(-3, 4))
    ax.set_xticklabels(["μ − 3σ", "μ − 2σ", "μ − σ", "μ", "μ + σ", "μ + 2σ", "μ + 3σ"])
    ax.set_xlabel("Value of the measurement")
    save(fig, "normal-curve")


@figure
def clt_sample_means():
    rng = np.random.default_rng(111)
    mean = 75.0
    reps = 20000
    fig, axes = plt.subplots(1, 3, figsize=(8, 3.5), sharey=False)
    fig.subplots_adjust(left=0.03, right=0.985, bottom=0.2, top=0.86, wspace=0.12)
    for ax, n in zip(axes, (1, 5, 30)):
        means = rng.exponential(mean, size=(reps, n)).mean(axis=1)
        hi = 330 if n == 1 else (200 if n == 5 else 130)
        lo = 0 if n < 30 else 30
        ax.hist(means, bins=np.linspace(lo, hi, 46), density=True, color=GREEN_LIGHT, edgecolor=GREEN_MID, lw=0.6)
        if n == 30:
            xs = np.linspace(lo, hi, 300)
            ax.plot(xs, normal_pdf(xs, mean, mean / math.sqrt(n)), color=GOLD_DARK, lw=2.4)
            ax.text(96, normal_pdf(np.array([92.0]), mean, mean / math.sqrt(n))[0] * 1.02,
                    "normal curve,\nσ/√n = 13.7 s", fontsize=10, color=GOLD_DARK, ha="left", va="bottom",
                    fontweight="bold", linespacing=1.05)
        ax.axvline(mean, color=GREEN, lw=1.6, ls=(0, (4, 3)))
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_xlim(lo, hi)
        title = "Single service times" if n == 1 else f"Averages of {n}"
        ax.set_title(title, fontsize=12, fontweight="bold", color=INK, pad=8)
        ax.set_xlabel("Seconds")
        sd = means.std(ddof=1)
        ax.text(0.97, 0.93, f"std. dev. {sd:.1f} s", transform=ax.transAxes, ha="right", va="top", fontsize=10.5,
                color=GRAY)
    axes[0].text(78, axes[0].get_ylim()[1] * 0.62, "mean\n75 s", color=GREEN, fontsize=10.5, ha="left", va="center",
                 linespacing=1.05)
    save(fig, "clt-sample-means")


# --- Statistics ------------------------------------------------------------

ORDERS_X = np.array([10, 20, 30, 40, 50], dtype=float)
ORDERS_Y = np.array([3.4, 4.6, 7.5, 8.4, 11.1])


@figure
def least_squares_line():
    x, y = ORDERS_X, ORDERS_Y
    b1 = ((x - x.mean()) * (y - y.mean())).sum() / ((x - x.mean()) ** 2).sum()
    b0 = y.mean() - b1 * x.mean()
    fig, ax = plt.subplots(figsize=(8, 4.4))
    fig.subplots_adjust(left=0.09, right=0.97, bottom=0.15, top=0.96)
    xs = np.array([0, 56])
    ax.plot(xs, b0 + b1 * xs, color=GREEN, lw=2.6, zorder=2)
    for xi, yi in zip(x, y):
        ax.plot([xi, xi], [yi, b0 + b1 * xi], color=RED, lw=2.2, zorder=3)
    ax.plot(x, y, "o", ms=9.5, mfc=GOLD, mec=GREEN, mew=2, zorder=4)
    ax.plot(0, b0, "o", ms=8, mfc=WHITE, mec=GREEN, mew=2, zorder=4, clip_on=False)
    ax.annotate(f"Intercept {b0:.2f} h:\nsetup time", xy=(0.5, b0 + 0.1), xytext=(3.0, 4.6), fontsize=11, ha="left",
                va="center", linespacing=1.05, arrowprops=dict(arrowstyle="-", color=GRAY, lw=1))
    ax.text(38.0, 4.3, f"ŷ = {b0:.2f} + {b1:.3f}x", fontsize=13, fontweight="bold", color=GREEN, ha="left",
            va="center")
    ax.text(38.0, 3.45, f"each extra unit adds\nabout {b1:.3f} h ({b1 * 60:.1f} min)", fontsize=10.5, color=GRAY,
            ha="left", va="center", linespacing=1.05)
    ax.annotate("Residual: the vertical gap\nbetween a point and the line", xy=(29.7, 7.25), xytext=(15.5, 9.9),
                fontsize=11, ha="center", va="center", color=RED, linespacing=1.05,
                arrowprops=dict(arrowstyle="-", color=RED, lw=1))
    ax.plot(x.mean(), y.mean(), "+", ms=13, mew=2, color=INK, zorder=5)
    ax.text(31.3, 6.45, "(x̄, ȳ) = (30, 7.0)", fontsize=10.5, ha="left", va="center")
    ax.set_xlim(0, 56)
    ax.set_ylim(0, 12.2)
    ax.set_xlabel("Order size x (units)")
    ax.set_ylabel("Total time y (hours)")
    save(fig, "least-squares-line")


# --- Optimization ----------------------------------------------------------


@figure
def convex_vs_nonconvex():
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.9))
    fig.subplots_adjust(left=0.03, right=0.97, bottom=0.14, top=0.87, wspace=0.1)
    # convex
    ax = axes[0]
    x = np.linspace(0.3, 5.7, 300)
    f = lambda t: 0.55 * (t - 3) ** 2 + 1.0  # noqa: E731
    ax.plot(x, f(x), color=GREEN, lw=2.8)
    a, b = 1.0, 5.2
    ax.plot([a, b], [f(a), f(b)], color=GRAY, lw=1.6, ls=(0, (4, 3)))
    ax.plot([a, b], [f(a), f(b)], "o", ms=7, mfc=WHITE, mec=GRAY, mew=1.6)
    ax.text(3.1, 4.55, "every chord lies\non or above the curve", fontsize=10.5, color=GRAY, ha="center",
            va="center", linespacing=1.05)
    ax.plot(3, f(3), "o", ms=11, mfc=GOLD, mec=GREEN, mew=2, zorder=5)
    ax.annotate("Global minimum", xy=(3, f(3) - 0.12), xytext=(3, 0.2), fontsize=11.5, fontweight="bold",
                ha="center", va="center", arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
    ax.set_title("Convex: one valley", fontsize=12.5, fontweight="bold", pad=8)
    # non-convex
    ax = axes[1]
    g = lambda t: 0.22 * (t - 3) ** 4 - 1.35 * (t - 3) ** 2 + 0.55 * (t - 3) + 3.6  # noqa: E731
    x = np.linspace(0.55, 5.35, 400)
    ax.plot(x, g(x), color=GREEN, lw=2.8)
    xs = np.linspace(0.6, 5.3, 4000)
    left = xs[xs < 3][np.argmin(g(xs[xs < 3]))]
    right = xs[xs > 3][np.argmin(g(xs[xs > 3]))]
    ax.plot(left, g(left), "o", ms=11, mfc=GOLD, mec=GREEN, mew=2, zorder=5)
    ax.plot(right, g(right), "o", ms=9, mfc=WHITE, mec=RED, mew=2, zorder=5)
    ax.annotate("Global minimum", xy=(left, g(left) - 0.12), xytext=(left + 0.75, -0.02), fontsize=11.5,
                fontweight="bold", ha="left", va="center", arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
    ax.annotate("Local minimum:\na downhill search\ncan stop here", xy=(right, g(right) - 0.12),
                xytext=(right - 0.15, 0.95), fontsize=10.5, color=RED, ha="center", va="center", linespacing=1.05,
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.2))
    ax.plot([left, right], [g(left), g(right)], color=GRAY, lw=1.6, ls=(0, (4, 3)))
    ax.text(3.05, 5.15, "here the curve rises above the chord", fontsize=10.5, color=GRAY, ha="center", va="center",
            linespacing=1.05)
    ax.set_title("Not convex: more than one valley", fontsize=12.5, fontweight="bold", pad=8)
    for ax in axes:
        ax.set_ylim(-0.4, 5.6)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_xlabel("Decision x")
        ax.set_ylabel("Cost f(x)", labelpad=4)
    save(fig, "convex-vs-nonconvex")


# --- Operations research ---------------------------------------------------

DEMAND_P = np.array([0.10, 0.16, 0.19, 0.30, 0.20, 0.05])


@figure
def monte_carlo_convergence():
    rng = np.random.default_rng(2027)
    n = 10000
    values = np.arange(6)
    mu = float((values * DEMAND_P).sum())
    sigma = math.sqrt(float((values**2 * DEMAND_P).sum()) - mu**2)
    draws = rng.choice(values, size=n, p=DEMAND_P)
    k = np.arange(1, n + 1)
    running = draws.cumsum() / k
    fig, ax = plt.subplots(figsize=(8, 4.2))
    fig.subplots_adjust(left=0.1, right=0.97, bottom=0.16, top=0.96)
    ax.fill_between(k, mu - 1.96 * sigma / np.sqrt(k), mu + 1.96 * sigma / np.sqrt(k), color=GOLD_LIGHT, lw=0)
    ax.axhline(mu, color=GOLD_DARK, lw=1.8, ls=(0, (4, 3)))
    ax.plot(k, running, color=GREEN, lw=2)
    ax.set_xscale("log")
    ax.set_xlim(1, n)
    ax.set_ylim(0.9, 4.1)
    ax.set_xticks([1, 10, 100, 1000, 10000])
    ax.set_xticklabels(["1", "10", "100", "1,000", "10,000"])
    ax.set_xlabel("Number of simulated days n (log scale)")
    ax.set_ylabel("Average demand so far (units)")
    ax.text(9000, mu + 0.1, f"true mean {mu:.2f}", fontsize=11, color=GOLD_DARK, fontweight="bold", ha="right",
            va="bottom")
    ax.text(3.0, 3.75, "95% band: 2.49 ± 1.96 × 1.37 / √n", fontsize=11, color=GOLD_DARK, ha="left", va="center")
    for nn in (100, 10000):
        half = 1.96 * sigma / math.sqrt(nn)
        ax.annotate(f"n = {nn:,}\n± {half:.2f}" if nn == 100 else f"n = {nn:,}\n± {half:.3f}",
                    xy=(nn * (1 if nn == 100 else 0.97), mu - half), xytext=(nn * (1 if nn == 100 else 0.42), 1.45),
                    fontsize=10.5, ha="center", va="center", linespacing=1.05,
                    arrowprops=dict(arrowstyle="-", color=GRAY, lw=1))
    ax.text(1.25, 1.12, "running average of one simulation", fontsize=10.5, color=GREEN, ha="left", va="center")
    save(fig, "monte-carlo-convergence")


# --- Machine learning ------------------------------------------------------


def gradient_descent_path(steps, alpha=0.05):
    """Gradient descent on mean squared error for y = w x + b, x in tens of units."""
    x, y = ORDERS_X / 10, ORDERS_Y
    w = b = 0.0
    path = [(w, b, float(((w * x + b - y) ** 2).mean()))]
    for _ in range(steps):
        err = w * x + b - y
        w, b = w - alpha * 2 * (err * x).mean(), b - alpha * 2 * err.mean()
        path.append((w, b, float(((w * x + b - y) ** 2).mean())))
    return path


@figure
def gradient_descent():
    x, y = ORDERS_X / 10, ORDERS_Y
    path = gradient_descent_path(1000)
    fig, axes = plt.subplots(1, 2, figsize=(8, 4.0))
    fig.subplots_adjust(left=0.08, right=0.975, bottom=0.16, top=0.89, wspace=0.27)
    ax = axes[0]
    xs = np.array([0, 5.6])
    for step, color, lw in ((0, GRAY_MID, 1.6), (1, BLUE, 1.8), (2, GREEN_MID, 1.8), (1000, GREEN, 2.8)):
        w, b, _ = path[step]
        ax.plot(xs, w * xs + b, color=color, lw=lw, zorder=2)
    ax.plot(x, y, "o", ms=9, mfc=GOLD, mec=GREEN, mew=2, zorder=4)
    ax.text(5.5, 0.5, "start: a flat line at 0", fontsize=10.5, color=GRAY, ha="right", va="center")
    ax.text(3.75, 11.4, "step 1", fontsize=10.5, color=BLUE, ha="right", va="center")
    ax.text(5.5, 9.3, "step 2 and\nstep 1,000", fontsize=10.5, color=GREEN, fontweight="bold", ha="right",
            va="center", linespacing=1.05)
    ax.set_xlim(0, 5.6)
    ax.set_ylim(0, 12.5)
    ax.set_xlabel("Order size x (tens of units)")
    ax.set_ylabel("Total time y (hours)")
    ax.set_title("The line after each step", fontsize=12.5, fontweight="bold", pad=8)
    ax = axes[1]
    losses = [p[2] for p in path]
    it = np.arange(len(losses))
    ax.plot(it[:41], losses[:41], color=GREEN, lw=2.2)
    ax.plot(it[:3], losses[:3], "o", ms=7.5, mfc=GOLD, mec=GREEN, mew=1.8, zorder=4)
    ax.set_yscale("log")
    ax.set_xlim(-1, 40)
    ax.set_ylim(0.04, 110)
    ax.axhline(losses[-1], color=GOLD_DARK, lw=1.5, ls=(0, (4, 3)))
    ax.text(39, losses[-1] * 0.86, f"lowest possible loss {losses[-1]:.3f}", fontsize=10.5, color=GOLD_DARK,
            ha="right", va="top")
    ax.annotate(f"start: {losses[0]:.1f}", xy=(0.3, losses[0]), xytext=(6, 60), fontsize=10.5, va="center",
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=1))
    ax.annotate(f"step 1: {losses[1]:.2f}", xy=(1.3, losses[1]), xytext=(7, 6.5), fontsize=10.5, va="center",
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=1))
    ax.annotate(f"step 2: {losses[2]:.3f}", xy=(2.3, losses[2]), xytext=(8, 0.6), fontsize=10.5, va="center",
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=1))
    ax.set_xlabel("Step")
    ax.set_ylabel("Loss J (mean squared error, log scale)")
    ax.set_title("The loss after each step", fontsize=12.5, fontweight="bold", pad=8)
    save(fig, "gradient-descent")


def overfitting_experiment():
    """Fit polynomials of degree 1 to 9 to 15 noisy points; score on 500 fresh points."""
    rng = np.random.default_rng(7)
    truth = lambda t: 2.0 + 1.5 * np.sin(2.2 * t)  # noqa: E731
    noise = 0.35
    x_train = np.sort(rng.uniform(0, 3, 15))
    y_train = truth(x_train) + rng.normal(0, noise, 15)
    x_test = rng.uniform(0, 3, 500)
    y_test = truth(x_test) + rng.normal(0, noise, 500)
    rows = []
    fits = {}
    for d in range(1, 10):
        coef = np.polyfit(x_train, y_train, d)
        fits[d] = coef
        mse_train = float(((np.polyval(coef, x_train) - y_train) ** 2).mean())
        mse_test = float(((np.polyval(coef, x_test) - y_test) ** 2).mean())
        rows.append((d, mse_train, mse_test))
    return truth, noise, x_train, y_train, fits, rows


@figure
def overfitting():
    truth, noise, x_train, y_train, fits, rows = overfitting_experiment()
    fig, axes = plt.subplots(1, 2, figsize=(8, 4.0))
    fig.subplots_adjust(left=0.07, right=0.975, bottom=0.16, top=0.89, wspace=0.25)
    ax = axes[0]
    xs = np.linspace(0, 3, 400)
    ax.plot(xs, truth(xs), color=GRAY_MID, lw=1.6, ls=(0, (4, 3)), zorder=1)
    ax.plot(xs, np.polyval(fits[1], xs), color=BLUE, lw=2, zorder=2)
    ax.plot(xs, np.polyval(fits[9], xs), color=RED, lw=1.8, zorder=2)
    ax.plot(xs, np.polyval(fits[3], xs), color=GREEN, lw=2.8, zorder=3)
    ax.plot(x_train, y_train, "o", ms=7.5, mfc=GOLD, mec=GREEN, mew=1.7, zorder=4)
    ax.set_ylim(-0.4, 4.9)
    ax.set_xlim(0, 3)
    ax.text(0.4, 0.96, "degree 1: too simple", transform=ax.transAxes, fontsize=10.5, color=BLUE, va="top")
    ax.text(0.4, 0.88, "degree 3: about right", transform=ax.transAxes, fontsize=10.5, color=GREEN, va="top",
            fontweight="bold")
    ax.text(0.4, 0.80, "degree 9: chases the noise", transform=ax.transAxes, fontsize=10.5, color=RED, va="top")
    ax.text(0.22, 0.04, "dashed: the true relationship", transform=ax.transAxes, fontsize=10, color=GRAY,
            va="bottom")
    ax.set_xlabel("Input x")
    ax.set_ylabel("Output y")
    ax.set_title("Three models, the same 15 points", fontsize=12.5, fontweight="bold", pad=8)
    ax = axes[1]
    d = [r[0] for r in rows]
    ax.plot(d, [r[1] for r in rows], "-o", color=BLUE, lw=2, ms=6, mfc=WHITE, mew=1.6)
    ax.plot(d, [r[2] for r in rows], "-o", color=GREEN, lw=2.6, ms=6.5, mfc=WHITE, mew=1.8)
    best = min(rows, key=lambda r: r[2])
    ax.plot(best[0], best[2], "o", ms=11, mfc=GOLD, mec=GREEN, mew=2, zorder=5)
    ax.set_yscale("log")
    ax.axhline(noise**2, color=GRAY_MID, lw=1.3, ls=(0, (4, 3)))
    ax.text(9, noise**2 * 0.93, "noise level", fontsize=10, color=GRAY, ha="right", va="top")
    ax.text(6.0, rows[4][1] * 0.72, "training error keeps falling", fontsize=10.5, color=BLUE, ha="center",
            va="top")
    ax.text(5.6, 3.2, "test error\nturns back up", fontsize=10.5, color=GREEN, fontweight="bold",
            ha="center", va="center", linespacing=1.05)
    ax.set_ylim(0.015, 90)
    ax.set_xticks(d)
    ax.set_xlabel("Model complexity (polynomial degree)")
    ax.set_ylabel("Mean squared error (log scale)")
    ax.set_title("Error on old and new data", fontsize=12.5, fontweight="bold", pad=8)
    save(fig, "overfitting")


def main(argv):
    family = setup()
    words = [a for a in argv if not a.startswith("-")]
    for name, fn in FIGURES.items():
        if words and not any(w in name for w in words):
            continue
        fn()
        print(f"drew images/core/{name}.png")
    print(f"font: {family}")


if __name__ == "__main__":
    main(sys.argv[1:])
