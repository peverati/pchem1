"""Shared drawing of a "machine with knobs" (used in chapters 1 and 8).

Each knob carries its variable written on it, and each variable always has the same color.
Sizes are in points at scale s = 1 on a panel 10 units wide drawn 2.0 in wide; f rescales text and lines.
"""
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch
from figstyle import *

VAR_COLORS = {"a": BLACK, "b": CYAN, "c": WINE, "S": BLACK, "V": CYAN, "n": WINE, "T": ORANGE, "P": GREEN}


def draw_machine_ax(ax, x0, y0, s, display, knobs, title, f=1.0):
    """Draw a machine on an existing axis, with lower-left corner (x0, y0) and scale s.
    knobs: list of 3 tuples (variable key, math label, differential label)."""
    X = lambda x: x0 + s * x
    Y = lambda y: y0 + s * y
    ax.add_patch(FancyBboxPatch((X(1), Y(0.6)), 8 * s, 4.6 * s, boxstyle=f"round,pad={0.1*s},rounding_size={0.3*s}",
                                fc="#F2F2F2", ec=INK, lw=0.9 * f))
    ax.text(X(5), Y(5.6), title, ha="center", fontsize=8, color=INK)
    ax.add_patch(FancyBboxPatch((X(3), Y(3.55)), 4 * s, 1.3 * s, boxstyle=f"round,pad={0.05*s},rounding_size={0.15*s}",
                                fc="#17171A", ec=INK, lw=0.7 * f))
    ax.text(X(5), Y(4.17), display, ha="center", va="center", fontsize=10.5 * f, color="#E6E4DF")
    for x, (key, label, diff) in zip([2.6, 5, 7.4], knobs):
        c = VAR_COLORS[key]
        ax.add_patch(Circle((X(x), Y(1.65)), 0.75 * s, fc=c, ec=INK, lw=0.7 * f))
        ax.plot([X(x + 0.43), X(x + 0.6)], [Y(2.08), Y(2.28)], "-", color="white", lw=1.2 * f, solid_capstyle="round")
        ax.text(X(x), Y(1.6), label, ha="center", va="center", fontsize=10 * f, color="white")
        ax.add_patch(FancyArrowPatch((X(x - 0.85), Y(2.5)), (X(x + 0.85), Y(2.5)), connectionstyle="arc3,rad=-0.45",
                                     arrowstyle="-|>", mutation_scale=6 * f, lw=0.8 * f, color=c, shrinkA=0, shrinkB=0))
        ax.text(X(x + 0.8), Y(2.68), diff, fontsize=8 * f ** 0.5, color=c, va="bottom")


def draw_machine(path, display, knobs, width):
    fig, ax = new(width, width * TEXTWIDTH * 5.0 / 8.5)
    ax.set_xlim(0.75, 9.25); ax.set_ylim(0.4, 5.4); ax.set_aspect("equal"); ax.axis("off")
    draw_machine_ax(ax, 0, 0, 1.0, display, knobs, "", f=width / 0.45)
    save(fig, path)
