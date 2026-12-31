#!/usr/bin/env python3
"""Recompute the worked numbers of the Quantitative Core. Standard library only.

Run from the repository root:

    python3 core/check_numbers.py

Each check names a chapter, a piece of text that must appear in it, and the
number that text quotes. The script recomputes the number from first
principles and fails if

  - the recomputed value does not round to the quoted value, or
  - the quoted text is no longer in the chapter (someone edited the example
    without updating this script, or the other way round).

So an example in these chapters cannot drift away from its own arithmetic.
"""

from __future__ import annotations

import itertools
import math
import sys
from pathlib import Path
from statistics import NormalDist, mean, median, stdev, variance

HERE = Path(__file__).resolve().parent
Z = NormalDist()
TEXT: dict[str, str] = {}
FAILURES: list[str] = []
COUNT = 0


def text_of(chapter: str) -> str:
    if chapter not in TEXT:
        TEXT[chapter] = (HERE / f"{chapter}.qmd").read_text(encoding="utf-8")
    return TEXT[chapter]


def check(chapter: str, snippet: str, quoted: str, computed: float) -> None:
    """`quoted` is the number as printed; `snippet` is text around it in the chapter."""
    global COUNT
    COUNT += 1
    if snippet not in text_of(chapter):
        FAILURES.append(f"{chapter}: text not found: {snippet!r}")
        return
    if quoted not in snippet:
        FAILURES.append(f"{chapter}: {quoted!r} is not part of {snippet!r}")
        return
    plain = quoted.replace(",", "").replace("{", "").replace("}", "")
    decimals = len(plain.split(".")[1]) if "." in plain else 0
    if abs(computed - float(plain)) > 0.5000001 * 10 ** (-decimals):
        FAILURES.append(f"{chapter}: {snippet!r} quotes {quoted}, recomputed {computed:.6g}")


# ---------- helpers ----------------------------------------------------------


def t_pdf(x: float, df: int) -> float:
    c = math.gamma((df + 1) / 2) / (math.sqrt(df * math.pi) * math.gamma(df / 2))
    return c * (1 + x * x / df) ** (-(df + 1) / 2)


def t_upper_quantile(p: float, df: int) -> float:
    """Value that a Student's t variable exceeds with probability p (Simpson + bisection)."""

    def cdf(x: float) -> float:
        n = 4000
        h = x / n
        s = t_pdf(0, df) + t_pdf(x, df)
        s += sum((4 if i % 2 else 2) * t_pdf(i * h, df) for i in range(1, n))
        return 0.5 + s * h / 3

    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cdf(mid) < 1 - p else (lo, mid)
    return (lo + hi) / 2


def poisson(k: int, lam: float) -> float:
    return math.exp(-lam) * lam**k / math.factorial(k)


def pa(i: float, n: int) -> float:
    return ((1 + i) ** n - 1) / (i * (1 + i) ** n)


# ---------- mathematical modeling ------------------------------------------


def math_models() -> None:
    c = "math-models"
    check(c, "x = \\frac{12{,}000}{25 - 10} = 800", "800", 12000 / (25 - 10))
    b = math.log2(0.80)
    check(c, "b = \\log_2 0.80 = -0.322", "0.322", -b)
    check(c, "take 80, 64, and 51.2 minutes", "51.2", 100 * 8**b)
    check(c, "take 80, 64, and 51.2 minutes", "64", 100 * 4**b)
    check(c, "N = 0.6931 / 0.07696 = 9.006", "9.006", math.log(2) / math.log(1.08))
    check(c, "0.6931 / 0.07696", "0.07696", math.log(1.08))
    for rate, quoted in ((0.03, "23.45"), (0.06, "11.90"), (0.08, "9.01"), (0.12, "6.12")):
        check(c, f"| {quoted} years |", quoted, math.log(2) / math.log(1 + rate))
    check(c, "= 5.3349$", "5.3349", pa(0.10, 8))
    check(c, "worth \\$5,334.93 today", "5,334.93", 1000 * pa(0.10, 8))
    for h, quoted in ((1, "7"), (0.1, "6.1"), (0.01, "6.01"), (0.001, "6.001")):
        check(c, f"| {h:g} | {quoted} |", quoted, ((3 + h) ** 2 - 9) / h)
    cost = lambda x: 2 * x + 200 / x  # noqa: E731
    check(c, "C(10) = 20 + 20 = \\$40", "40", cost(10))
    check(c, "C(8) = 16 + 25 = \\$41", "41", cost(8))
    check(c, "C(12.5) = 25 + 16 = \\$41", "41", cost(12.5))
    # check-your-understanding answers
    check(c, "45{,}000 / (60 - 35) = 1{,}800", "1{,}800", 45000 / 25)
    check(c, "50 \\times 4^{\\log_2 0.9} = 40.5", "40.5", 50 * 4 ** math.log2(0.9))
    check(c, "(1 - 2^{10})/(1 - 2) = 1{,}023", "1{,}023", sum(2**k for k in range(10)))
    check(c, "= 3.9927$, so $P = 2{,}000 \\times 3.9927 = \\$7{,}985.42", "3.9927", pa(0.08, 5))
    check(c, "= \\$7{,}985.42", "7{,}985.42", 2000 * pa(0.08, 5))
    check(c, "gives $x^* = 4$", "4", math.sqrt(80 / 5))


# ---------- probability ----------------------------------------------------

DEMAND = dict(zip(range(6), (0.10, 0.16, 0.19, 0.30, 0.20, 0.05)))


def probability() -> None:
    c = "probability"
    check(c, "is about 110,000 flights", "110,000", round(300 * 365.25, -4))
    check(c, "give $0.95^3 = 0.857$", "0.857", 0.95**3)
    check(c, "give $1 - 0.05^2 = 0.9975$", "0.9975", 1 - 0.05**2)
    post = 0.95 * 0.02 / (0.95 * 0.02 + 0.03 * 0.98)
    check(c, "\\frac{0.0190}{0.0190 + 0.0294} = 0.393", "0.393", post)
    check(c, "0.0190 + 0.0294", "0.0294", 0.03 * 0.98)
    check(c, "| Defective | 190 | 10 | 200 |", "190", 10000 * 0.02 * 0.95)
    check(c, "| Good | 294 | 9,506 | 9,800 |", "294", 10000 * 0.98 * 0.03)
    check(c, "$190/484 = 39.3\\%$", "39.3", 100 * 190 / 484)
    assert abs(sum(DEMAND.values()) - 1) < 1e-12
    ex = sum(x * p for x, p in DEMAND.items())
    ex2 = sum(x * x * p for x, p in DEMAND.items())
    check(c, "&= 2.49 \\text{ units} \\\\", "2.49", ex)
    check(c, "&= 8.07 \\\\", "8.07", ex2)
    check(c, "8.07 - 2.49^2 = 1.87", "1.87", ex2 - ex**2)
    check(c, "\\sqrt{1.87} = 1.37", "1.37", math.sqrt(ex2 - ex**2))
    check(c, "is $0.98^{20} = 0.668$", "0.668", 0.98**20)
    check(c, "$1 - 0.668 = 0.332$", "0.332", 1 - 0.98**20)
    check(c, "is $e^{-3} = 0.050$", "0.050", poisson(0, 3))
    check(c, "3^k/k! = 0.084$", "0.084", 1 - sum(poisson(k, 3) for k in range(6)))
    check(c, "is $e^{-120/75} = 0.202$", "0.202", math.exp(-120 / 75))
    check(c, "$P(|Z| \\le 1) = 0.6827$", "0.6827", Z.cdf(1) - Z.cdf(-1))
    check(c, "$P(|Z| \\le 2) = 0.9545$", "0.9545", Z.cdf(2) - Z.cdf(-2))
    check(c, "$P(|Z| \\le 3) = 0.9973$", "0.9973", Z.cdf(3) - Z.cdf(-3))
    check(c, "\\Phi(-1.5) = 0.0668", "0.0668", Z.cdf(-1.5))
    check(c, "$75/\\sqrt{30} = 13.7$ seconds", "13.7", 75 / math.sqrt(30))
    # check-your-understanding answers
    check(c, "*$0.98^4 = 0.922$", "0.922", 0.98**4)
    check(c, "$0.98^3 \\times 0.9996 = 0.941$", "0.941", 0.98**3 * (1 - 0.02**2))
    check(c, "\\dfrac{0.0090}{0.0585} = 0.154", "0.154", 0.9 * 0.01 / (0.9 * 0.01 + 0.05 * 0.99))
    cost = {0: 0.7, 200: 0.2, 1000: 0.1}
    m = sum(x * p for x, p in cost.items())
    v = sum(x * x * p for x, p in cost.items()) - m**2
    check(c, "0 + 40 + 100 = \\$140", "140", m)
    check(c, "108{,}000 - 140^2 = 88{,}400", "88{,}400", v)
    check(c, "$\\sigma = \\$297$", "297", math.sqrt(v))
    check(c, "10(0.05)(0.95)^9 = 0.315", "0.315", 10 * 0.05 * 0.95**9)
    check(c, "0.95^{10} = 0.599", "0.599", 0.95**10)
    check(c, "1 - 0.599 - 0.315 = 0.086", "0.086", 1 - 0.95**10 - 10 * 0.05 * 0.95**9)
    check(c, "$P(0) = e^{-2} = 0.135$", "0.135", poisson(0, 2))
    check(c, "1 - e^{-2}(1 + 2 + 2) = 0.323", "0.323", 1 - sum(poisson(k, 2) for k in range(3)))
    check(c, "2(0.0062) = 0.0124", "0.0124", 2 * (1 - Z.cdf(2.5)))


# ---------- statistics -----------------------------------------------------

TIMES = [4.2, 3.9, 4.5, 4.1, 4.4, 3.8, 4.6, 4.0, 4.3, 4.2]
ORDERS_X = [10, 20, 30, 40, 50]
ORDERS_Y = [3.4, 4.6, 7.5, 8.4, 11.1]


def least_squares(x, y):
    xb, yb = mean(x), mean(y)
    sxx = sum((a - xb) ** 2 for a in x)
    syy = sum((b - yb) ** 2 for b in y)
    sxy = sum((a - xb) * (b - yb) for a, b in zip(x, y))
    return sxx, syy, sxy, sxy / sxx, yb - sxy / sxx * xb


def statistics() -> None:
    c = "statistics"
    xb, s = mean(TIMES), stdev(TIMES)
    check(c, "so $\\bar{x} = 4.20$ minutes", "4.20", xb)
    check(c, "add to 0.60, so", "0.60", sum((v - xb) ** 2 for v in TIMES))
    check(c, "$s^2 = 0.60/9 = 0.0667$", "0.0667", variance(TIMES))
    check(c, "$s = 0.258$ minutes", "0.258", s)
    check(c, "Here it is 4.2 minutes", "4.2", median(TIMES))
    check(c, "$0.258/\\sqrt{10} = 0.082$", "0.082", s / math.sqrt(10))
    for n, quoted in ((3, "4.303"), (5, "2.776"), (10, "2.262"), (20, "2.093"), (30, "2.045"), (100, "1.984")):
        check(c, f"{quoted} |", quoted, t_upper_quantile(0.025, n - 1))
    check(c, "| 1.960 |", "1.960", Z.inv_cdf(0.975))
    half = t_upper_quantile(0.025, 9) * s / math.sqrt(10)
    check(c, "4.20 \\pm 0.18", "0.18", half)
    check(c, "(4.02,\\; 4.38)", "4.02", xb - half)
    check(c, "(4.02,\\; 4.38)", "4.38", xb + half)
    check(c, "\\right)^2 = 25.6", "25.6", (1.960 * 0.258 / 0.1) ** 2)
    check(c, "= \\frac{16.8 - 16.0}{1.0/\\sqrt{9}} = 2.40", "2.40", (16.8 - 16.0) / (1 / 3))
    check(c, "$2\\,(1 - \\Phi(2.40)) = 0.016$", "0.016", 2 * (1 - Z.cdf(2.4)))
    alpha = 2 * (1 - Z.cdf(3))
    check(c, "$P(|Z| > 3) = 0.0027$", "0.0027", alpha)
    check(c, "$1/0.0027 = 370$ samples", "370", 1 / alpha)
    check(c, "would be 4.6%, one in every 22 samples", "4.6", 100 * 2 * (1 - Z.cdf(2)))
    check(c, "would be 4.6%, one in every 22 samples", "22", 1 / (2 * (1 - Z.cdf(2))))
    se = 1 / math.sqrt(9)
    shifted = NormalDist(17, se)
    check(c, "with probability 0.50. The", "0.50", 1 - shifted.cdf(17) + shifted.cdf(15))
    small = NormalDist(16.5, se)
    p_small = 1 - small.cdf(17) + small.cdf(15)
    check(c, "P(Z > 1.5) = 0.067", "0.067", p_small)
    check(c, "needs about 15 samples", "15", 1 / p_small)
    # d2 = expected range of n standard normal values, to six decimals (the chapter prints three)
    d2 = {2: 1.128379, 3: 1.692569, 4: 2.058751, 5: 2.325929}
    for n, quoted in ((2, "1.880"), (3, "1.023"), (4, "0.729"), (5, "0.577")):
        row = f"| {n} | {d2[n]:.3f} | {quoted} |"
        check(c, row, f"{d2[n]:.3f}", d2[n])
        check(c, row, quoted, 3 / (d2[n] * math.sqrt(n)))
    xbb, rbar = 25.002, 0.046
    check(c, "$\\text{LCL} = 24.975$ mm", "24.975", xbb - 0.577 * rbar)
    check(c, "$\\text{UCL} = 25.029$ mm", "25.029", xbb + 0.577 * rbar)
    check(c, "2.114(0.046) = 0.097", "0.097", 2.114 * rbar)
    sigma = rbar / 2.326
    check(c, "0.046/2.326 = 0.0198", "0.0198", sigma)
    check(c, "\\frac{0.10}{6(0.0198)} = 0.84", "0.84", 0.10 / (6 * sigma))
    check(c, "\\min(0.81,\\; 0.88) = 0.81", "0.81", (25.05 - xbb) / (3 * sigma))
    check(c, "\\min(0.81,\\; 0.88) = 0.81", "0.88", (xbb - 24.95) / (3 * sigma))
    out = Z.cdf((24.95 - xbb) / sigma) + 1 - Z.cdf((25.05 - xbb) / sigma)
    check(c, "about 1.2% of shafts", "1.2", 100 * out)
    sxx, syy, sxy, b1, b0 = least_squares(ORDERS_X, ORDERS_Y)
    check(c, "$S_{xx} = 1{,}000$", "1{,}000", sxx)
    check(c, "$S_{xy} = 192$", "192", sxy)
    check(c, "$S_{yy} = 37.74$", "37.74", syy)
    check(c, "= 0.192 \\text{ hours per unit}", "0.192", b1)
    check(c, "= 1.24 \\text{ hours}", "1.24", b0)
    check(c, "or 11.5 minutes", "11.5", 60 * b1)
    check(c, "37.74} = 0.988$", "0.988", sxy / math.sqrt(sxx * syy))
    check(c, "$R^2 = 0.977$", "0.977", sxy**2 / (sxx * syy))
    check(c, "1.24 + 0.192(35) = 7.96", "7.96", b0 + b1 * 35)
    # check-your-understanding answers
    data = [12, 15, 11, 14, 18]
    check(c, "$s^2 = 30/4 = 7.5$", "7.5", variance(data))
    check(c, "and $s = 2.74$", "2.74", stdev(data))
    check(c, "(48.43,\\; 51.57)", "48.43", 50 - 1.960 * 0.8)
    check(c, "(48.43,\\; 51.57)", "51.57", 50 + 1.960 * 0.8)
    check(c, "(1.960 \\times 0.5/0.1)^2 = 96.04", "96.04", (1.960 * 0.5 / 0.1) ** 2)
    p = 1 - NormalDist(52, 1).cdf(53) + NormalDist(52, 1).cdf(47)
    check(c, "P(Z > 1) = 0.159", "0.159", p)
    check(c, "$= 1/0.159 = 6.3$ samples", "6.3", 1 / p)
    check(c, "$C_p = 1.2/0.9 = 1.33$", "1.33", 1.2 / (6 * 0.15))
    check(c, "0.7/0.45) = 1.11$", "1.11", min(10.6 - 10.1, 10.1 - 9.4) / (3 * 0.15))
    check(c, "1.24 + 0.192(25) = 6.04", "6.04", b0 + b1 * 25)


# ---------- optimization ---------------------------------------------------


def corners(constraints):
    """Feasible corner points of {a x + b y <= r for (a, b, r) in constraints}."""
    pts = set()
    for (a1, b1, r1), (a2, b2, r2) in itertools.combinations(constraints, 2):
        det = a1 * b2 - a2 * b1
        if abs(det) < 1e-12:
            continue
        x, y = (r1 * b2 - r2 * b1) / det, (a1 * r2 - a2 * r1) / det
        if all(a * x + b * y <= r + 1e-9 for a, b, r in constraints):
            pts.add((round(x, 9) + 0.0, round(y, 9) + 0.0))
    return sorted(pts)


def lp_max(profit, constraints):
    cons = constraints + [(-1, 0, 0), (0, -1, 0)]
    return max((profit[0] * x + profit[1] * y, x, y) for x, y in corners(cons))


SHOP = [(2, 1, 20), (1, 1, 12), (1, 2, 20)]  # finishing, assembly, cutting


def optimization() -> None:
    c = "optimization"
    check(c, "about $4.7 \\times 10^{284}$", "4.7", math.factorial(160) / 10**284)
    d, s, h = 1200, 5, 1.20
    q = math.sqrt(2 * d * s / h)
    tc = lambda x: d / x * s + x / 2 * h  # noqa: E731
    check(c, "= \\sqrt{10{,}000} = 100 \\text{ notebooks}", "100", q)
    check(c, "= \\$120 \\text{ per year}", "120", math.sqrt(2 * d * s * h))
    check(c, "= \\$120 \\text{ per year}", "120", tc(q))
    check(c, "$12 \\times 5 = \\$60$", "60", d / q * s)
    check(c, "$50 \\times 1.20 = \\$60$", "60", q / 2 * h)
    check(c, "\\tfrac{1}{2}(0.8 + 1.25) = 1.025", "1.025", tc(80) / tc(q))
    check(c, "\\$123 instead of \\$120", "123", tc(80))
    check(c, "costs 1.7% more", "1.7", 100 * (tc(120) / tc(q) - 1))
    check(c, "costs just 25% more", "25", 100 * (tc(200) / tc(q) - 1))
    best = lp_max((30, 40), SHOP)
    all_corners = corners(SHOP + [(-1, 0, 0), (0, -1, 0)])
    assert all_corners == [(0, 0), (0, 10), (4, 8), (8, 4), (10, 0)], all_corners
    check(c, "| $(4, 8)$ | assembly, cutting | **\\$440** |", "440", best[0])
    assert best[1:] == (4, 8)
    check(c, "| $(8, 4)$ | finishing, assembly | \\$400 |", "400", 30 * 8 + 40 * 4)
    check(c, "$2(4) + 8 = 16 \\le 20$", "16", 2 * 4 + 8)
    more_assembly = lp_max((30, 40), [(2, 1, 20), (1, 1, 13), (1, 2, 20)])
    check(c, "Z = 30(6) + 40(7) = \\$460", "460", more_assembly[0])
    assert more_assembly[1:] == (6, 7)
    check(c, "shadow price]{.term} of assembly time is \\$20 per hour", "20", more_assembly[0] - best[0])
    more_cutting = lp_max((30, 40), [(2, 1, 20), (1, 1, 12), (1, 2, 21)])
    assert more_cutting[1:] == (3, 9)
    check(c, "a profit of \\$450", "450", more_cutting[0])
    check(c, "shadow price of cutting is \\$10 per hour", "10", more_cutting[0] - best[0])
    more_finishing = lp_max((30, 40), [(2, 1, 21), (1, 1, 12), (1, 2, 20)])
    check(c, "An extra finishing hour is worth \\$0", "0", more_finishing[0] - best[0])
    # the assembly shadow price stops at 13 1/3 hours
    at_limit = lp_max((30, 40), [(2, 1, 20), (1, 1, 40 / 3), (1, 2, 20)])
    beyond = lp_max((30, 40), [(2, 1, 20), (1, 1, 14), (1, 2, 20)])
    assert abs(at_limit[0] - beyond[0]) < 1e-6 and abs(at_limit[0] - (440 + 20 * 4 / 3)) < 1e-6
    check(c, "20(0) + 12(20) + 20(10) = \\$440", "440", 20 * 0 + 12 * 20 + 20 * 10)
    relaxed = lp_max((5, 4), [(6, 4, 24), (1, 2, 6)])
    assert relaxed[1:] == (3, 1.5)
    check(c, "the corner $(3, 1.5)$ with a value of 21", "21", relaxed[0])
    whole = max((5 * x + 4 * y, x, y) for x in range(7) for y in range(7) if 6 * x + 4 * y <= 24 and x + 2 * y <= 6)
    assert whole[1:] == (4, 0)
    check(c, "is $(4, 0)$, with value 20", "20", whole[0])
    for n, quoted in ((5, "12"), (10, "181,440"), (15, "43,589,145,600")):
        check(c, f"| {n} | {quoted} |", quoted, math.factorial(n - 1) / 2)
    check(c, "about $6.1 \\times 10^{16}$", "6.1", math.factorial(19) / 2 / 1e16)
    years = math.factorial(19) / 2 / 1e6 / (3600 * 24 * 365.25)
    check(c, "about 1,900 years", "1,900", round(years, -2))
    # check-your-understanding answers
    q2 = math.sqrt(2 * 3600 * 20 / 4)
    check(c, "\\sqrt{36{,}000} = 190$ units", "190", q2)
    check(c, "= \\$759$ per year", "759", math.sqrt(2 * 3600 * 20 * 4))
    check(c, "3{,}600/190 = 19$", "19", 3600 / q2)
    ex = [(1, 2, 16), (1, 1, 10), (1, 0, 8)]
    best2 = lp_max((20, 30), ex)
    assert best2[1:] == (4, 6)
    check(c, "The optimum is $(4, 6)$ with a value of 260", "260", best2[0])
    best3 = lp_max((20, 30), [(1, 2, 16), (1, 1, 11), (1, 0, 8)])
    assert best3[1:] == (6, 5)
    check(c, "$270 - 260 = 10$ per unit", "10", best3[0] - best2[0])
    check(c, "$(6-1)!/2 = 60$", "60", math.factorial(5) / 2)


# ---------- operations research models -------------------------------------

CPM = {"A": (2, ""), "B": (3, "A"), "C": (4, "A"), "D": (2, "A"), "E": (2, "BC"), "F": (1, "DE"), "G": (1, "F")}


def cpm(activities):
    es, ef = {}, {}
    for a, (t, pred) in activities.items():  # listed in precedence order
        es[a] = max((ef[p] for p in pred), default=0)
        ef[a] = es[a] + t
    length = max(ef.values())
    ls, lf = {}, {}
    for a in reversed(list(activities)):
        succ = [b for b, (_, pred) in activities.items() if a in pred]
        lf[a] = min((ls[b] for b in succ), default=length)
        ls[a] = lf[a] - activities[a][0]
    return length, es, ef, ls, lf


def or_models() -> None:
    c = "or-models"
    check(c, "$W = L/\\lambda = 12/4 = 3$ days", "3", 12 / 4)
    lam, mu = 40, 48
    rho = lam / mu
    check(c, "\\rho = \\frac{40}{48} = 0.833", "0.833", rho)
    check(c, "= 5 \\text{ customers}", "5", rho / (1 - rho))
    check(c, "= 0.125 \\text{ h} = 7.5 \\text{ min}", "7.5", 60 / (mu - lam))
    check(c, "$W_q = 7.5 - 1.25 = 6.25$ minutes", "6.25", 60 * rho / (mu - lam))
    check(c, "$L_q = 4.2$ customers", "4.2", rho**2 / (1 - rho))
    check(c, "$1 - \\rho = 17\\%$", "17", 100 * (1 - rho))
    # the stationary probabilities sum to 1 and give L
    probs = [(1 - rho) * rho**n for n in range(2000)]
    assert abs(sum(probs) - 1) < 1e-9 and abs(sum(n * p for n, p in enumerate(probs)) - rho / (1 - rho)) < 1e-6
    for lam_k, u, wq, n_sys in ((24, "50", "1.25", "1"), (36, "75", "3.75", "3"), (40, "83", "6.25", "5"),
                                (43.2, "90", "11.25", "9"), (45.6, "95", "23.75", "19")):
        r = lam_k / mu
        row = f"| {lam_k:g} | {u}% | {wq} min | {n_sys} |"
        check(c, row, wq, 60 * r / (mu - lam_k))
        check(c, row, n_sys, r / (1 - r))
        check(c, row, u, 100 * r)
    r2 = lam / (2 * mu)
    lq2 = 2 * r2**3 / (1 - r2**2)
    check(c, "= \\lambda/(2\\mu) = 0.417$", "0.417", r2)
    check(c, "$L_q = 0.175$ customers", "0.175", lq2)
    check(c, "an average wait of about 16 seconds", "16", 3600 * lq2 / lam)
    # M/M/2 from its own balance equations, as a cross-check of the closed form
    a = lam / mu
    p0 = 1 / (1 + a + a**2 / 2 / (1 - r2))
    assert abs(p0 * a**2 / 2 * r2 / (1 - r2) ** 2 - lq2) < 1e-12
    cum, table = 0.0, []
    for x, p in DEMAND.items():
        table.append((round(100 * cum), round(100 * (cum + p)) - 1, x))
        cum += p
    assert [next(x for lo, hi, x in table if lo <= u <= hi) for u in (34, 81, 7, 62, 45)] == [2, 4, 0, 3, 3]
    ex = sum(x * p for x, p in DEMAND.items())
    sd = math.sqrt(sum(x * x * p for x, p in DEMAND.items()) - ex**2)
    check(c, "$1.37/\\sqrt{100} = 0.137$", "0.137", round(sd, 2) / 10)
    mu_l, sigma_l = ex * 4, sd * 2
    check(c, "\\mu_L = 2.49 \\times 4 = 9.96", "9.96", mu_l)
    check(c, "\\sigma_L = 1.37\\sqrt{4} = 2.73", "2.73", sigma_l)
    check(c, "so $z_{0.95} = 1.645$", "1.645", Z.inv_cdf(0.95))
    check(c, "R = 9.96 + 1.645(2.73) = 14.5", "14.5", mu_l + Z.inv_cdf(0.95) * sigma_l)
    check(c, "($z = 2.326$) lifts the safety stock to 6.4 units", "2.326", Z.inv_cdf(0.99))
    check(c, "($z = 2.326$) lifts the safety stock to 6.4 units", "6.4", Z.inv_cdf(0.99) * sigma_l)
    kiosk = dict(zip((10, 20, 30, 40, 50), (0.10, 0.20, 0.35, 0.25, 0.10)))
    profit = {q: sum(p * (7 * min(d, q) - 3 * q) for d, p in kiosk.items()) for q in kiosk}
    check(c, "| \\$40 | \\$73 | **\\$92** | \\$86.50 | \\$63.50 |", "92", profit[30])
    check(c, "| \\$40 | \\$73 | **\\$92** | \\$86.50 | \\$63.50 |", "86.50", profit[40])
    check(c, "| \\$40 | \\$73 | **\\$92** | \\$86.50 | \\$63.50 |", "63.50", profit[50])
    check(c, "| \\$40 | \\$73 | **\\$92** | \\$86.50 | \\$63.50 |", "73", profit[20])
    assert max(profit, key=profit.get) == 30
    check(c, "the critical ratio is $4/7 = 0.571$", "0.571", 4 / 7)
    cdf = list(itertools.accumulate(kiosk.values()))
    assert next(q for q, f in zip(kiosk, cdf) if f >= 4 / 7 - 1e-12) == 30
    assert next(q for q, f in zip(kiosk, cdf) if f >= 12 / 15 - 1e-12) == 40
    profit15 = {q: sum(p * (15 * min(d, q) - 3 * q) for d, p in kiosk.items()) for q in kiosk}
    assert max(profit15, key=profit15.get) == 40
    length, es, ef, ls, lf = cpm(CPM)
    check(c, "The project takes 10 weeks", "10", length)
    rows = {"A": "0 | 2 | 0 | 2 | **0**", "B": "2 | 5 | 3 | 6 | 1", "C": "2 | 6 | 2 | 6 | **0**",
            "D": "2 | 4 | 6 | 8 | 4", "E": "6 | 8 | 6 | 8 | **0**", "F": "8 | 9 | 8 | 9 | **0**",
            "G": "9 | 10 | 9 | 10 | **0**"}
    for a, row in rows.items():
        slack = ls[a] - es[a]
        built = f"{es[a]} | {ef[a]} | {ls[a]} | {lf[a]} | " + (f"**{slack}**" if slack == 0 else str(slack))
        assert built == row, (a, built)
        check(c, f"| {row} |", str(lf[a]), lf[a])
    three_point = [(1, 2, 3), (2, 4, 6), (1, 2, 3), (0.5, 1, 1.5), (0.5, 1, 1.5)]
    var = sum(((b - a) / 6) ** 2 for a, _, b in three_point)
    assert sum((a + 4 * m + b) / 6 for a, m, b in three_point) == 10
    check(c, "a total of 0.722", "0.722", var)
    check(c, "standard deviation of the path is 0.85 weeks", "0.85", math.sqrt(var))
    check(c, "= \\Phi(1.18) = 0.88", "0.88", Z.cdf(1 / math.sqrt(var)))
    check(c, "= \\Phi(1.18) = 0.88", "1.18", 1 / math.sqrt(var))
    check(c, "$0.4(50) + 0.6(70) = 62$", "62", 0.4 * 50 + 0.6 * 70)
    check(c, "$0.4(-20) + 0.6(150) = 82$", "82", 0.4 * -20 + 0.6 * 150)
    check(c, "$\\text{EVPI} = 110 - 82 = 28$", "28", 0.4 * 50 + 0.6 * 150 - 82)
    # check-your-understanding answers
    check(c, "$L = 0.833/0.167 = 5$ workers", "5", (10 / 12) / (1 - 10 / 12))
    check(c, "$W_q = 30 - 5 = 25$ min", "25", 60 * (10 / 12) / (12 - 10))
    check(c, "so $W_q = 12 - 4 = 8$ min", "8", 60 * (10 / 15) / (15 - 10))
    check(c, "$R = 180 + 2(15) = 210$ units", "210", 20 * 9 + 2 * 5 * math.sqrt(9))
    check(c, "at $z = 0.674$", "0.674", Z.inv_cdf(0.75))
    check(c, "$100 + 0.674(20) = 113.5$", "113.5", 100 + Z.inv_cdf(0.75) * 20)
    late = dict(CPM, B=(5, "A"))
    check(c, "delays the project by 1 week, to 11 weeks", "11", cpm(late)[0])
    check(c, "so about 6,400", "6,400", 400 * (2.0 / 0.5) ** 2)


# ---------- machine learning -----------------------------------------------


def machine_learning() -> None:
    c = "machine-learning"
    x = [v / 10 for v in ORDERS_X]
    y = ORDERS_Y
    n = len(x)

    def loss(w, b):
        return sum((w * a + b - t) ** 2 for a, t in zip(x, y)) / n

    def grad(w, b):
        err = [w * a + b - t for a, t in zip(x, y)]
        return 2 / n * sum(e * a for e, a in zip(err, x)), 2 / n * sum(err)

    def descend(steps, alpha):
        w = b = 0.0
        history = [(w, b, loss(w, b))]
        for _ in range(steps):
            gw, gb = grad(w, b)
            w, b = w - alpha * gw, b - alpha * gb
            history.append((w, b, loss(w, b)))
        return history

    hist = descend(1000, 0.05)
    check(c, "the loss is $J = 56.5$", "56.5", hist[0][2])
    g0 = grad(0, 0)
    check(c, "\\frac{2}{5}(-124.2) = -49.68", "124.2", -g0[0] * 5 / 2)
    check(c, "(-124.2) = -49.68 \\\\", "49.68", -g0[0])
    check(c, "\\frac{2}{5}(-35.0) = -14.0", "14.0", -g0[1])
    check(c, "w = 0 - 0.05(-49.68) = 2.484", "2.484", hist[1][0])
    check(c, "b = 0 - 0.05(-14.0) = 0.700", "0.700", hist[1][1])
    check(c, "\nJ = 2.14\n", "2.14", hist[1][2])
    g1 = grad(hist[1][0], hist[1][1])
    check(c, "is $(9.17,\\; 2.30)$", "9.17", g1[0])
    check(c, "is $(9.17,\\; 2.30)$", "2.30", g1[1])
    check(c, "2.484 - 0.05(9.17) = 2.026", "2.026", hist[2][0])
    check(c, "0.700 - 0.05(2.30) = 0.585", "0.585", hist[2][1])
    check(c, "with $J = 0.312$", "0.312", hist[2][2])
    check(c, "settle at $w = 1.920$", "1.920", hist[-1][0])
    check(c, "and $b = 1.240$", "1.240", hist[-1][1])
    check(c, "with $J = 0.175$", "0.175", hist[-1][2])
    _, _, _, b1, b0 = least_squares(ORDERS_X, ORDERS_Y)
    assert abs(hist[-1][0] / 10 - b1) < 1e-6 and abs(hist[-1][1] - b0) < 1e-5
    too_big = [h[2] for h in descend(20, 0.1)]
    assert all(b > a for a, b in zip(too_big, too_big[1:])), "with alpha = 0.1 the loss should rise at every step"
    check(c, "variance $0.35^2 = 0.12$", "0.12", 0.35**2)
    new = (0.4, 0.3)
    machines = {"A": (0.5, 0.2, 1), "B": (-0.4, 0.1, 0), "C": (0.9, 1.0, 1), "D": (-1.0, -0.8, 0), "E": (0.1, -0.3, 0)}
    dist = {k: math.hypot(v[0] - new[0], v[1] - new[1]) for k, v in machines.items()}
    for k, quoted in (("A", "0.14"), ("B", "0.82"), ("C", "0.86"), ("D", "1.78"), ("E", "0.67")):
        row = next(line for line in text_of(c).splitlines() if line.startswith(f"| {k} |"))
        check(c, row, quoted, dist[k])
    order = sorted(dist, key=dist.get)
    assert order[:3] == ["A", "E", "B"] and sum(machines[k][2] for k in order[:3]) == 1
    sig = lambda z: 1 / (1 + math.exp(-z))  # noqa: E731
    check(c, "\\hat{p} = 1/(1 + e^{2}) = 0.12", "0.12", sig(-6 + 0.8 * 5))
    check(c, "\\hat{p} = 1/(1 + e^{-2}) = 0.88", "0.88", sig(-6 + 0.8 * 10))
    check(c, "at $v = 7.5$ mm/s", "7.5", 6 / 0.8)
    check(c, "$-\\ln 0.88 = 0.13$", "0.13", -math.log(sig(2)))
    check(c, "$-\\ln 0.12 = 2.13$", "2.13", -math.log(1 - sig(2)))
    check(c, "costs 17 times as much", "17", math.log(1 - sig(2)) / math.log(sig(2)))
    tp, fp, fn, tn = 40, 40, 10, 910
    assert tp + fp + fn + tn == 1000 and tp + fn == 50 and tp + fp == 80
    check(c, "\\frac{40 + 910}{1{,}000} = 95\\%", "95", 100 * (tp + tn) / 1000)
    check(c, "\\frac{40}{80} = 50\\%", "50", 100 * tp / (tp + fp))
    check(c, "\\frac{40}{50} = 80\\%", "80", 100 * tp / (tp + fn))
    # check-your-understanding answers
    w = 0.0
    w -= 0.1 * 4 * (2 * w - 10)
    check(c, "so $w = 0 + 0.1(40) = 4$", "4", w)
    w -= 0.1 * 4 * (2 * w - 10)
    check(c, "so $w = 4 + 0.8 = 4.8$", "4.8", w)
    w = 0.0 - 0.3 * 4 * (2 * 0.0 - 10)
    check(c, "$w = 12 - 0.3(56) = -4.8$", "4.8", -(w - 0.3 * 4 * (2 * w - 10)))
    check(c, "\\hat{p} = 1/(1 + e^{-1}) = 0.73", "0.73", sig(-4 + 0.5 * 10))
    check(c, "Accuracy $= 485/500 = 97\\%$", "97", 100 * (20 + 465) / 500)
    check(c, "precision $= 20/30 = 67\\%$", "67", 100 * 20 / 30)
    check(c, "recall $= 20/25 = 80\\%$", "80", 100 * 20 / 25)


def main() -> int:
    for part in (math_models, probability, statistics, optimization, or_models, machine_learning):
        part()
    for line in FAILURES:
        print("ERROR:", line)
    print(f"{COUNT} worked numbers recomputed, {len(FAILURES)} problems")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
