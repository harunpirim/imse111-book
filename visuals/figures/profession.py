"""Figures about the profession and its history."""

from .style import (GOLD, GOLD_LIGHT, GRAY, GREEN, GREEN_LIGHT, INK, WHITE, arrow, box, canvas,
                    elbow, figure, heading, label, save)


@figure("ie-system-model")
def ie_system_model():
    fig, ax = canvas(8, 4.2)
    heading(ax, 13, 49.3, "Inputs")
    heading(ax, 50, 49.3, "System")
    heading(ax, 87, 49.3, "Outputs")

    inputs = ["People", "Materials", "Information", "Equipment", "Energy"]
    ys = [43, 35.5, 28, 20.5, 13]
    for name, y in zip(inputs, ys):
        box(ax, 13, y, 20, 5.6, name)
        arrow(ax, 23.6, y, 34.2, 28 + (y - 28) * 0.45, color=GREEN, lw=1.5)

    box(ax, 50, 28, 30, 27, fc=GOLD_LIGHT, ec=GOLD, lw=2.4)
    label(ax, 50, 34.5, "A process that\nadds value", fs=14, weight="bold")
    label(ax, 50, 23.5, "a factory, a hospital,\na warehouse, a coffee cart", fs=10.5, color=GRAY)

    for name, y in (("Products", 35.5), ("Services", 20.5)):
        box(ax, 87, y, 20, 5.6, name, fc=WHITE)
        arrow(ax, 65.8, 28 + (y - 28) * 0.45, 76.4, y, color=GREEN, lw=1.5)

    elbow(ax, [(87, 17.2), (87, 5.5), (50, 5.5), (50, 13.9)], color=INK, lw=1.6, ls=(0, (4, 3)), z=3)
    label(ax, 68.5, 8.3, "Feedback: measure, model, improve", fs=10.5, weight="semibold")
    save(fig, "ie-system-model")


@figure("ie-history-timeline")
def ie_history_timeline():
    fig, ax = canvas(8, 4.3)
    events = [
        ("1776", "Adam Smith\nexplains the\ndivision of labor"),
        ("1832", "Charles Babbage\nstudies how\nfactories work"),
        ("1911", "Taylor publishes\nscientific\nmanagement"),
        ("1913", "Ford starts the\nmoving\nassembly line"),
        ("1924", "Shewhart draws\nthe first\ncontrol chart"),
        ("1947", "Dantzig invents\nthe simplex method\nfor optimization"),
        ("1950s", "Toyota builds\nits production\nsystem"),
        ("1980s", "Motorola\nlaunches\nSix Sigma"),
        ("2011", "Industry 4.0\ngets its name"),
    ]
    y0 = 27
    ax.plot([3, 95], [y0, y0], color=GREEN, lw=3, zorder=1, solid_capstyle="round")
    arrow(ax, 94, y0, 98.5, y0, color=GREEN, lw=3, scale=18)
    for i, (year, text) in enumerate(events):
        x = 8 + i * 10.4
        up = i % 2 == 0
        d = 1 if up else -1
        ax.plot([x, x], [y0, y0 + d * 7.2], color=GREEN, lw=1.3, zorder=1)
        ax.plot(x, y0, "o", ms=11, mfc=GOLD, mec=GREEN, mew=2, zorder=3)
        label(ax, x, y0 + d * 9.6, year, fs=14, weight="bold", color=GREEN)
        label(ax, x, y0 + d * 12.6, text, fs=10.2, va="bottom" if up else "top")
    label(ax, 97, y0 - 3.6, "today", fs=9.5, color=GRAY, style="italic", ha="right")
    save(fig, "ie-history-timeline")
