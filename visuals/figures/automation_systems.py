"""Figures about automation and systems engineering."""

from matplotlib.patches import Circle, Ellipse

from .style import (BLUE, BLUE_LIGHT, GOLD, GOLD_DARK, GOLD_LIGHT, GRAY, GRAY_LIGHT, GRAY_MID, GREEN,
                    GREEN_LIGHT, GREEN_MID, INK, WHITE, arrow, box, canvas, elbow, figure, label, save)


@figure("automation-types")
def automation_types():
    fig, ax = canvas(8, 4.8)
    ox, oy = 11, 8
    arrow(ax, ox, oy, 98.5, oy, color=INK, lw=1.6)
    arrow(ax, ox, oy, ox, 58.5, color=INK, lw=1.6)
    label(ax, 55, 3.3, "Production quantity", fs=12, weight="semibold")
    label(ax, ox + 1, 4.6, "low", fs=10, color=GRAY, ha="left")
    label(ax, 97, 4.6, "high", fs=10, color=GRAY, ha="right")
    label(ax, 4.3, 33, "Product variety", fs=12, weight="semibold", rotation=90)
    label(ax, 7.6, oy + 1.5, "low", fs=10, color=GRAY, rotation=90, va="bottom")
    label(ax, 7.6, 57, "high", fs=10, color=GRAY, rotation=90, va="top")
    spots = [
        (33, 46.5, GREEN_LIGHT, GREEN, "Programmable automation", "reprogram between batches:\nCNC machines, robots"),
        (55.5, 31.5, GOLD_LIGHT, GOLD, "Flexible automation", "switches products with almost\nno lost time: flexible cells"),
        (78, 16.5, BLUE_LIGHT, BLUE, "Fixed automation", "built for one product:\nbottling lines"),
    ]
    for x, y, fc, ec, name, ex in spots:
        ax.add_patch(Ellipse((x, y), 41, 16.5, fc=fc, ec=ec, lw=2, zorder=2))
        label(ax, x, y + 3.3, name, fs=12, weight="bold")
        label(ax, x, y - 2.3, ex, fs=9.8, color=GRAY)
    box(ax, 26.5, 17, 24, 9, fc=WHITE, ec=GRAY_MID, ls=(0, (3, 2)), lw=1.3)
    label(ax, 26.5, 18.6, "Manual work", fs=11.5, weight="bold", color=GRAY)
    label(ax, 26.5, 15.1, "very small quantities", fs=9.8, color=GRAY)
    save(fig, "automation-types")


@figure("feedback-control-loop")
def feedback_control_loop():
    fig, ax = canvas(8, 4.5)
    w, h = 15.5, 7.4

    # (a) open loop
    label(ax, 3, 53, "Open loop", ha="left", fs=13.5, weight="bold", color=GREEN)
    label(ax, 21, 52.85, "act without checking the result. A toaster runs its timer, burnt or not.", ha="left",
          fs=10.5, color=GRAY)
    y = 43
    xs = [33, 54, 75]
    for x, name in zip(xs, ["Controller", "Actuator", "Process"]):
        box(ax, x, y, w, h, name, fs=11.5, weight="semibold")
    arrow(ax, 10, y, xs[0] - 8, y, color=GREEN, lw=2)
    arrow(ax, xs[0] + 8, y, xs[1] - 8, y, color=GREEN, lw=2)
    arrow(ax, xs[1] + 8, y, xs[2] - 8, y, color=GREEN, lw=2)
    arrow(ax, xs[2] + 8, y, 97, y, color=GREEN, lw=2)
    label(ax, 14, y + 2.6, "desired value", fs=10)
    label(ax, 90, y + 2.6, "output", fs=10)

    ax.plot([3, 97], [34.2, 34.2], color=GRAY_MID, lw=1)

    # (b) closed loop
    label(ax, 3, 30, "Closed loop", ha="left", fs=13.5, weight="bold", color=GREEN)
    label(ax, 23.5, 29.85, "measure, compare, correct. A thermostat checks the room temperature.", ha="left",
          fs=10.5, color=GRAY)
    y = 19.5
    cx = 21
    ax.add_patch(Circle((cx, y), 2.6, fc=WHITE, ec=GREEN, lw=1.8, zorder=3))
    label(ax, cx, y, "±", fs=12, weight="bold")
    xs = [38, 57, 76]
    for x, name in zip(xs, ["Controller", "Actuator", "Process"]):
        box(ax, x, y, w, h, name, fs=11.5, weight="semibold")
    arrow(ax, 4, y, cx - 2.8, y, color=GREEN, lw=2)
    arrow(ax, cx + 2.8, y, xs[0] - 8, y, color=GREEN, lw=2)
    arrow(ax, xs[0] + 8, y, xs[1] - 8, y, color=GREEN, lw=2)
    arrow(ax, xs[1] + 8, y, xs[2] - 8, y, color=GREEN, lw=2)
    arrow(ax, xs[2] + 8, y, 97, y, color=GREEN, lw=2)
    label(ax, 10.3, y + 2.6, "desired value", fs=10)
    label(ax, 26.8, y + 2.6, "error", fs=10)
    label(ax, 92.5, y + 2.6, "output", fs=10)
    box(ax, 57, 6.5, w, h, "Sensor", fc=GOLD_LIGHT, ec=GOLD, lw=2.2, fs=11.5, weight="bold")
    ax.plot(89, y, "o", ms=6, color=GOLD_DARK, zorder=5)
    elbow(ax, [(89, y), (89, 6.5), (57 + 8, 6.5)], color=GOLD_DARK, lw=2, z=3)
    elbow(ax, [(57 - 8, 6.5), (cx, 6.5), (cx, y - 2.9)], color=GOLD_DARK, lw=2, z=3)
    label(ax, 35, 8.9, "feedback: the measured value", fs=10, color=GOLD_DARK, weight="semibold")
    save(fig, "feedback-control-loop")


@figure("automation-pyramid")
def automation_pyramid():
    fig, ax = canvas(8, 4.7)
    cx, base, top, apex, half = 31, 4.5, 55.5, 68.0, 28.0
    levels = [
        ("1  Device", "Sensors and actuators", "a motor, a valve, a temperature probe", GREEN, WHITE),
        ("2  Machine", "One machine and its controller", "a CNC mill, a robot, a conveyor", GREEN_MID, WHITE),
        ("3  Cell or system", "A group of machines working together", "a production line, a robotic welding cell", GREEN_LIGHT, INK),
        ("4  Plant", "The whole factory", "scheduling, inventory, and quality data", GOLD_LIGHT, INK),
        ("5  Enterprise", "The whole company", "orders, design, purchasing, finance", GOLD, INK),
    ]
    step = (top - base) / len(levels)

    def hw(y):
        return half * (apex - y) / (apex - base)

    for i, (name, what, example, fc, tc) in enumerate(levels):
        y0, y1 = base + i * step, base + (i + 1) * step
        ax.fill([cx - hw(y0), cx + hw(y0), cx + hw(y1), cx - hw(y1)], [y0, y0, y1, y1], fc=fc, ec=WHITE,
                lw=2.2, zorder=2)
        ym = (y0 + y1) / 2
        label(ax, cx, ym, name, fs=12, weight="bold", color=tc)
        ax.plot([cx + hw(ym) + 1, 63], [ym, ym], color=GRAY_MID, lw=1, zorder=1)
        label(ax, 64.5, ym + 1.75, what, ha="left", fs=10.8, weight="semibold")
        label(ax, 64.5, ym - 1.85, example, ha="left", fs=9.8, color=GRAY, style="italic")
    save(fig, "automation-pyramid")


@figure("vee-model")
def vee_model():
    fig, ax = canvas(8, 4.8)
    w, h = 22, 7.6
    ys = [52, 40.5, 29, 17.5]
    lx = [13, 19.5, 26, 32.5]
    rx = [100 - x for x in lx]
    left = ["Customer needs", "System requirements", "System design", "Detailed design"]
    right = ["Try it with users", "System tests", "Integration tests", "Unit tests"]
    asks = ["Did we build the right system?", "Does it meet the requirements?", "Do the parts work together?",
            "Does each\npart work?"]
    for i in range(4):
        box(ax, lx[i], ys[i], w, h, left[i], fs=10.8, weight="semibold")
        box(ax, rx[i], ys[i], w, h, right[i], fc=WHITE, fs=10.8, weight="semibold")
        arrow(ax, rx[i] - w / 2 - 0.6, ys[i], lx[i] + w / 2 + 0.6, ys[i], color=GOLD_DARK, lw=1.4,
              ls=(0, (4, 3)), scale=12)
        if i < 3:
            label(ax, 50, ys[i] + 2.1, asks[i], fs=10, color=GOLD_DARK, weight="semibold")
        else:
            label(ax, 50, ys[i] + 3.6, asks[i], fs=10, color=GOLD_DARK, weight="semibold")
    for i in range(3):
        arrow(ax, lx[i] + 2.2, ys[i] - h / 2 - 0.3, lx[i + 1] - 2.2, ys[i + 1] + h / 2 + 0.3, color=GREEN, lw=2)
        arrow(ax, rx[i + 1] + 2.2, ys[i + 1] + h / 2 + 0.3, rx[i] - 2.2, ys[i] - h / 2 - 0.3, color=GREEN, lw=2)
    box(ax, 50, 5.6, w, h, "Build the parts", fc=GOLD_LIGHT, ec=GOLD, lw=2.2, fs=11.5, weight="bold")
    arrow(ax, lx[3] + 2.5, ys[3] - h / 2 - 0.3, 50 - w / 2 - 0.4, 7.4, color=GREEN, lw=2)
    arrow(ax, 50 + w / 2 + 0.4, 7.4, rx[3] - 2.5, ys[3] - h / 2 - 0.3, color=GREEN, lw=2)
    label(ax, 12, 9.5, "Define and design\nfrom the top down", fs=10.3, color=GRAY, style="italic")
    label(ax, 88, 9.5, "Assemble and test\nfrom the bottom up", fs=10.3, color=GRAY, style="italic")
    save(fig, "vee-model")
