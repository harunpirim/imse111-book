"""Draws the chapter-to-course map on the "Your IMSE Road Map" page.

Run from the repository root:

    python images/roadmap/make_curriculum_map.py

Needs matplotlib. The PNG and SVG files it writes are committed, so the
book renders without running this script.

The chapter numbers, the course list, and the links between them are in
the three tables below. They must say the same thing as the tables in
curriculum-map.qmd, so change both together. Course facts come from the
NDSU 2026-27 catalog. Check them against the catalog each year.

Figures use Source Sans 3 when its .ttf files are in visuals/fonts/ or
installed on the computer. Without it the script falls back to DejaVu Sans.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

GREEN, GOLD = "#0A5640", "#FFC82E"
ANGLE = 52  # slant of the course names, in degrees
INK, MUTED, PAPER = "#1F2A27", "#5B6764", "#FFFFFF"
PALE_GOLD, PALE_GREEN, RULE = "#FFF3C9", "#E3EFEA", "#D5DEDB"

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent

for folder in (REPO / "visuals" / "fonts", Path("/tmp/fonts")):
    if folder.is_dir():
        for ttf in folder.glob("*.ttf"):
            font_manager.fontManager.addfont(str(ttf))
names = {f.name for f in font_manager.fontManager.ttflist}
FONT = "Source Sans 3" if "Source Sans 3" in names else "DejaVu Sans"
plt.rcParams.update({"font.family": FONT, "svg.fonttype": "path"})

# (chapter number, short title, part)
CHAPTERS = [
    (1, "What is IMSE?", "I"),
    (2, "History: Taylor to smart factories", "I"),
    (3, "Careers and work environments", "I"),
    (4, "Problem solving and systems thinking", "I"),
    (5, "Systems engineering", "II"),
    (6, "Manufacturing processes and production", "II"),
    (7, "Automation, robots, and control", "II"),
    (8, "Work design and human factors", "II"),
    (9, "Quality and statistical thinking", "II"),
    (10, "Lean and continuous improvement", "II"),
    (11, "Supply chains, logistics, facilities", "II"),
    (12, "Modeling, optimization, simulation", "II"),
    (13, "Engineering economics", "II"),
    (14, "Data: spreadsheets and Python", "III"),
    (15, "Visualizing data", "III"),
    (16, "Project planning and management", "III"),
    (17, "Reports and presentations", "III"),
    (18, "Ethics, sustainability, the future", "III"),
]

# (key, code, short title, group, quantitative?, IE&M role, MfgE role)
# role: "R" required, "E" elective, "" not listed
COURSES = [
    ("330", "IMSE 330", "Manufacturing Processes", "Year 2", False, "R", "R"),
    ("311", "IMSE 311", "Work/Station Design", "Year 2", False, "R", "R"),
    ("440", "IMSE 440", "Engineering Economy", "Year 3", False, "R", "R"),
    ("456", "IMSE 456", "Project Management", "Year 3", False, "R", "R"),
    ("460", "IMSE 460", "Engineering Data (statistics)", "Year 3", True, "R", "R"),
    ("461", "IMSE 461", "Quality Assurance", "Year 3", True, "R", "R"),
    ("470", "IMSE 470", "Operations Research I", "Year 3", True, "R", "E"),
    ("472", "IMSE 472", "Simulation", "Year 3", True, "R", "E"),
    ("480", "IMSE 480", "Production and Inventory", "Year 4", False, "R", "R"),
    ("482", "IMSE 482", "Automated Manufacturing", "Year 4", False, "R", "R"),
    ("485", "IMSE 485", "Facility Design", "Year 4", False, "R", "E"),
    ("450", "IMSE 450", "Systems Engineering", "Year 4", False, "R", "E"),
    ("489", "IMSE 489", "Capstone", "Year 4", False, "R", "R"),
    ("380", "IMSE 380", "CAD/CAM", "Electives and Manufacturing Engineering core", False, "E", "R"),
    ("430", "IMSE 430", "Process Engineering", "Electives and Manufacturing Engineering core", False, "E", "R"),
    ("431", "IMSE 431", "Production Engineering", "Electives and Manufacturing Engineering core", False, "E", "R"),
    ("43x", "IMSE 335, 432, 433", "Welding, Composites, Additive", "Electives and Manufacturing Engineering core", False, "E", "E"),
    ("411", "IMSE 411", "Human Factors", "Electives and Manufacturing Engineering core", False, "E", "E"),
    ("451", "IMSE 451", "Logistics", "Electives and Manufacturing Engineering core", False, "E", "E"),
    ("453", "IMSE 453", "Hospital Management Eng.", "Electives and Manufacturing Engineering core", False, "E", "E"),
    ("462", "IMSE 462", "Total Quality", "Electives and Manufacturing Engineering core", False, "E", "E"),
    ("465", "IMSE 465", "Machine Learning", "Electives and Manufacturing Engineering core", True, "E", "E"),
    ("484", "IMSE 484", "Scheduling Methods", "Electives and Manufacturing Engineering core", True, "E", "E"),
    ("397", "IMSE 397", "Co-op and internship", "Electives and Manufacturing Engineering core", False, "E", "E"),
    ("cs", "CSCI or ECE", "Programming course", "Other", False, "R", "R"),
    ("engl", "ENGL 321", "Technical Writing", "Other", False, "R", "R"),
    ("engr", "ENGR 327", "Ethics and Technology", "Other", False, "R", "R"),
]

# chapter -> (courses that take the topic further, courses that touch it)
LINKS = {
    1: ([], ["431", "480", "450", "489"]),
    2: (["311"], ["330", "480", "482", "462"]),
    3: (["397"], ["453", "489"]),
    4: (["450"], ["461", "470", "472", "489"]),
    5: (["450"], ["440", "456", "461", "489"]),
    6: (["330", "431"], ["380", "430", "43x", "480", "482"]),
    7: (["482"], ["380", "431", "440"]),
    8: (["311", "411"], ["460"]),
    9: (["460", "461"], ["462", "465", "453"]),
    10: (["480", "462"], ["311", "431", "461", "453"]),
    11: (["485", "451", "480"], ["470"]),
    12: (["470", "472"], ["460", "465", "484", "451"]),
    13: (["440"], ["456", "482", "489"]),
    14: (["cs", "460"], ["465", "472"]),
    15: (["460"], ["461", "465", "engl"]),
    16: (["456", "489"], ["450", "470", "484"]),
    17: (["engl", "489"], []),
    18: (["engr", "465"], ["440", "450", "482"]),
}


def draw():
    n_rows, n_cols = len(CHAPTERS), len(COURSES)
    cell = 0.47                   # column width
    row = 0.52                    # row height
    left, top = 6.15, 5.9         # room for chapter names and slanted course names
    strip = 1.55                  # room for the two "required or elective" rows
    width = left + n_cols * cell + 0.5
    height = top + n_rows * row + strip + 1.45

    fig, ax = plt.subplots(figsize=(width, height))
    ax.set_xlim(0, width)
    ax.set_ylim(height, 0)        # y grows downward, like a table
    ax.axis("off")

    def cx(j):
        return left + (j + 0.5) * cell

    def cy(i):
        return top + (i + 0.5) * row

    grid_bottom = top + n_rows * row
    keys = [c[0] for c in COURSES]

    # Gold bands behind the statistics, optimization, simulation and ML classes
    for j, course in enumerate(COURSES):
        if course[4]:
            ax.add_patch(Rectangle((left + j * cell, top - 0.12), cell, n_rows * row + strip + 0.12,
                                   facecolor=PALE_GOLD, edgecolor="none", zorder=0))

    # Row stripes, row labels, part labels
    for i, (num, title, part) in enumerate(CHAPTERS):
        if i % 2 == 0:
            ax.add_patch(Rectangle((0.55, top + i * row), width - 0.8, row,
                                   facecolor="#000000", alpha=0.028, edgecolor="none", zorder=0.5))
        ax.text(1.15, cy(i), f"{num}", ha="right", va="center", fontsize=15,
                fontweight="bold", color=GREEN)
        ax.text(1.32, cy(i), title, ha="left", va="center", fontsize=15, color=INK)

    part_names = {"I": "Part I", "II": "Part II", "III": "Part III"}
    start = 0
    for i in range(1, n_rows + 1):
        if i == n_rows or CHAPTERS[i][2] != CHAPTERS[start][2]:
            y0, y1 = top + start * row, top + i * row
            ax.plot([0.42, 0.42], [y0 + 0.08, y1 - 0.08], color=GREEN, lw=3, solid_capstyle="round")
            ax.text(0.26, (y0 + y1) / 2, part_names[CHAPTERS[start][2]], rotation=90,
                    ha="center", va="center", fontsize=13, color=GREEN, fontweight="bold")
            if i < n_rows:
                ax.plot([0.55, width - 0.25], [y1, y1], color=RULE, lw=1.2, zorder=1)
            start = i

    # Column groups
    groups, g0 = [], 0
    for j in range(1, n_cols + 1):
        if j == n_cols or COURSES[j][3] != COURSES[g0][3]:
            groups.append((COURSES[g0][3], g0, j))
            g0 = j
    for name, a, b in groups:
        x0, x1 = left + a * cell, left + b * cell
        ax.add_patch(FancyBboxPatch((x0 + 0.06, 0.28), x1 - x0 - 0.12, 0.5,
                                    boxstyle="round,pad=0,rounding_size=0.12",
                                    facecolor=GREEN, edgecolor="none"))
        label = name
        if name == "Year 2" or name == "Year 3" or name == "Year 4":
            label = "Usually " + name.lower() if (b - a) > 3 else name
        ax.text((x0 + x1) / 2, 0.53, label, ha="center", va="center", fontsize=13.5,
                color="white", fontweight="bold")
        if a > 0:
            ax.plot([x0, x0], [0.95, grid_bottom + strip], color=RULE, lw=1.2, zorder=1)

    # Slanted course names: bold code, then the title on the same slanted line
    import math
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    to_data = ax.transData.inverted()
    ang = math.radians(ANGLE)
    for j, (key, code, title, _, quant, _, _) in enumerate(COURSES):
        x0, y0 = cx(j) - 0.08, top - 0.2
        t = ax.text(x0, y0, code, rotation=ANGLE, rotation_mode="anchor", ha="left", va="bottom",
                    fontsize=14, fontweight="bold", color=GREEN)
        t.set_rotation(0)
        box = t.get_window_extent(renderer)
        t.set_rotation(ANGLE)
        (xa, _), (xb, _) = to_data.transform([(box.x0, 0), (box.x1, 0)])
        d = (xb - xa) + 0.14
        ax.text(x0 + d * math.cos(ang), y0 - d * math.sin(ang), title, rotation=ANGLE,
                rotation_mode="anchor", ha="left", va="bottom", fontsize=13.5, color=INK)

    # Dots
    for i, (num, _, _) in enumerate(CHAPTERS):
        strong, light = LINKS[num]
        for k in strong:
            ax.add_patch(Circle((cx(keys.index(k)), cy(i)), 0.17, facecolor=GREEN, edgecolor=GREEN, lw=1.5, zorder=3))
        for k in light:
            ax.add_patch(Circle((cx(keys.index(k)), cy(i)), 0.1, facecolor=PAPER, edgecolor=GREEN, lw=1.8, zorder=3))

    # Required or elective strip
    ax.plot([0.55, width - 0.25], [grid_bottom, grid_bottom], color=GREEN, lw=1.6, zorder=1)
    for r, (label, col) in enumerate([("Industrial Engineering and Management", 5),
                                      ("Manufacturing Engineering", 6)]):
        y = grid_bottom + 0.5 + r * 0.56
        ax.text(left - 0.25, y, label, ha="right", va="center", fontsize=14, color=INK, fontweight="bold")
        for j, course in enumerate(COURSES):
            role = course[col]
            if role == "R":
                ax.add_patch(Rectangle((cx(j) - 0.13, y - 0.13), 0.26, 0.26, facecolor=INK, edgecolor=INK, lw=1.4, zorder=3))
            elif role == "E":
                ax.add_patch(Rectangle((cx(j) - 0.13, y - 0.13), 0.26, 0.26, facecolor=PAPER, edgecolor=INK, lw=1.4, zorder=3))

    # Legend, on two lines
    ly = grid_bottom + strip + 0.45
    x = 0.75
    ax.add_patch(Circle((x, ly), 0.17, facecolor=GREEN, edgecolor=GREEN, zorder=3))
    ax.text(x + 0.32, ly, "this class takes the chapter further", va="center", fontsize=14, color=INK)
    x += 6.0
    ax.add_patch(Circle((x, ly), 0.1, facecolor=PAPER, edgecolor=GREEN, lw=1.8, zorder=3))
    ax.text(x + 0.28, ly, "this class uses the chapter's ideas", va="center", fontsize=14, color=INK)
    x += 5.7
    ax.add_patch(Rectangle((x - 0.13, ly - 0.13), 0.26, 0.26, facecolor=INK, edgecolor=INK))
    ax.text(x + 0.3, ly, "required in the major", va="center", fontsize=14, color=INK)
    x += 3.6
    ax.add_patch(Rectangle((x - 0.13, ly - 0.13), 0.26, 0.26, facecolor=PAPER, edgecolor=INK, lw=1.4))
    ax.text(x + 0.3, ly, "elective", va="center", fontsize=14, color=INK)
    ly += 0.55
    x = 0.75
    ax.add_patch(Rectangle((x - 0.18, ly - 0.18), 0.36, 0.36, facecolor=PALE_GOLD, edgecolor=GOLD, lw=1.4))
    ax.text(x + 0.32, ly, "the quantitative core: statistics, optimization, simulation, machine learning",
            va="center", fontsize=14, color=INK)

    for ext, dpi in (("png", 110), ("svg", None)):
        out = HERE / f"curriculum-map.{ext}"
        fig.savefig(out, dpi=dpi, facecolor=PAPER, bbox_inches="tight", pad_inches=0.2)
        print("wrote", out.relative_to(REPO), "font:", FONT)
    plt.close(fig)


if __name__ == "__main__":
    draw()
