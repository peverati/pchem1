"""Drawings of chapters 2-5, 11, and 13 (pistons, Joule expansion, Carnot machines, Joule-Thomson, osmosis).
They replace the Keynote drawings img/OEP_Figures.0xx.jpeg, which are still in img/: to go back to one of them, put its
name back in the .qmd (the list is in README.md). Usage: python3 scripts/make_figures_drawings.py img"""
import sys
import numpy as np
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, PathPatch, Polygon, Rectangle
from matplotlib.path import Path
from figstyle import *

out = sys.argv[1] if len(sys.argv) > 1 else "img"
WALL = 1.4                                   # line width of vessels, pt
BATH = tint(COLD, 0.3)
GHOST = "#E3E3E3"                            # earlier position of a piston
EXPAND, COMPRESS = tint(CYAN, 0.35), tint(WINE, 0.25)


def canvas(width, xlim, ylim):
    """Axes without frame, with equal scales; the height follows from the limits."""
    fig, ax = new(width, width * TEXTWIDTH * (ylim[1] - ylim[0]) / (xlim[1] - xlim[0]))
    fig.set_layout_engine("none"); ax.set_position([0, 0, 1, 1])
    ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect("equal"); ax.axis("off")
    return fig, ax


def line(ax, x, y, color=INK, lw=WALL, ls="-", **kw):
    ax.plot(x, y, color=color, lw=lw, linestyle=ls, **{"solid_capstyle": "round", "solid_joinstyle": "round", **kw})


def arr(ax, a, b, color=INK, lw=1.1, size=8, style="-|>", z=4):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=size, lw=lw, color=color, shrinkA=0, shrinkB=0, zorder=z))


def text(ax, x, y, s, size=8.5, color=BLACK, ha="center", va="center", **kw):
    ax.text(x, y, s, fontsize=size, color=color, ha=ha, va=va, zorder=kw.pop("zorder", 6), **kw)


def beaker(ax, x, y, w, h, lw=WALL):
    """Beaker with a spout on the left; (x, y) is the inner lower-left corner."""
    r = 0.13 * w
    M, L, Q = Path.MOVETO, Path.LINETO, Path.CURVE3
    verts = [(x - 0.13 * w, y + h), (x, y + h - 0.16 * w), (x, y + r), (x, y), (x + r, y), (x + w - r, y), (x + w, y), (x + w, y + r), (x + w, y + h),
             (x - 0.13 * w, y + h)]
    ax.add_patch(PathPatch(Path(verts, [M, L, L, Q, Q, L, Q, Q, L, L]), fc="none", ec=INK, lw=lw, capstyle="round", joinstyle="round", zorder=3))


def piston(ax, x, y, w, rod, thick=0.12, color=STEEL, ec=INK, z=2):
    """Piston whose lower face is at y, with a rod of length rod."""
    ax.add_patch(Rectangle((x + 0.41 * w, y + thick * w), 0.18 * w, rod, fc=color, ec=ec, lw=0.6, zorder=z))
    ax.add_patch(Rectangle((x + 0.015 * w, y), 0.97 * w, thick * w, fc=color, ec=ec, lw=0.6, zorder=z))


def fat_arrow(ax, a, b, width, head, color):
    """Filled straight arrow from a to b."""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.linalg.norm(b - a); n = np.array([-u[1], u[0]])
    c = b - head * u
    ax.add_patch(Polygon([a + n * width / 2, c + n * width / 2, c + n * width, b, c - n * width, c - n * width / 2, a - n * width / 2], fc=color, ec="none", zorder=2))


def ring_arrow(ax, c, r, width, a0, a1, color, label=None):
    """Curved arrow around c from angle a0 to a1 (degrees, clockwise if a1 < a0), with a label that follows it."""
    s = np.sign(a1 - a0); tip = a1; neck = a1 - s * 17
    th = np.radians(np.linspace(a0, neck, 90)); P = lambda rad, t: np.column_stack([c[0] + rad * np.cos(t), c[1] + rad * np.sin(t)])
    ro, ri = r + width / 2, r - width / 2
    head = [P(r + width * 0.95, th[-1:])[0], P(r, np.radians([tip]))[0], P(r - width * 0.95, th[-1:])[0]]
    ax.add_patch(Polygon(np.vstack([P(ro, th), head, P(ri, th[::-1])]), fc=color, ec=tint(INK, 0.6), lw=0.6, zorder=0))
    if label:
        arc_text(ax, c, r, 90 if a0 + a1 > 0 else 270, label)


def arc_text(ax, c, r, mid, s, size=9.5):
    """Letters along a circle, centered at angle mid (90 = top, 270 = bottom)."""
    fig = ax.figure; rend = fig.canvas.get_renderer(); scale = ax.transData.inverted()
    widths = []
    for ch in s:
        t = ax.text(0, 0, "n" if ch == " " else ch, fontsize=size); b = t.get_window_extent(rend); t.remove()
        widths.append((scale.transform((b.width, 0)) - scale.transform((0, 0)))[0] * 1.08)
    total = sum(widths); pos = -total / 2; top = mid == 90
    for ch, w in zip(s, widths):
        a = np.radians(mid) + (-1 if top else 1) * (pos + w / 2) / r
        ax.text(c[0] + r * np.cos(a), c[1] + r * np.sin(a), ch, fontsize=size, ha="center", va="center", rotation=np.degrees(a) + (-90 if top else 90), zorder=6)
        pos += w


def thermometer(ax, x, y, h, color, level=0.6):
    """Bulb at (x, y), stem of length h, mercury up to the fraction level of the stem."""
    ax.plot([x, x], [y, y + h], "-", color=INK, lw=3.2, solid_capstyle="round", zorder=5)
    ax.plot([x, x], [y, y + h], "-", color="white", lw=2.1, solid_capstyle="round", zorder=5)
    ax.plot([x, x], [y, y + level * h], "-", color=color, lw=1.1, solid_capstyle="butt", zorder=5)
    ax.plot(x, y, "o", ms=5.2, mfc=color, mec=INK, mew=0.6, zorder=5)


def inside_flasks(rng, n, both, R, d, x, y):
    """n random points in the left flask, or in both flasks (radius R, centers at x and x + d)."""
    pts = []
    while len(pts) < n:
        k = len(pts) % 2 if both else 0
        p = rng.uniform(-R, R, 2)
        if np.hypot(*p) < 0.80 * R and all(np.hypot(p[0] + x + k * d - q[0], p[1] + y - q[1]) > 0.27 * R for q in pts):
            pts.append((p[0] + x + k * d, p[1] + y))
    return pts


def joule(ax, x, y, opened, s=1.0, label=True, temp=r"$T_i$", f=1.0):
    """Two flasks in a water bath, 4.4 s wide and 2.7 s high, lower-left corner at (x, y)."""
    X, Y = (lambda v: x + s * v), (lambda v: y + s * v)
    R, d, yc = 0.72, 2.3, 1.33
    ax.add_patch(FancyBboxPatch((X(0.1), Y(0.1)), 4.2 * s, 2.5 * s, boxstyle=f"round,pad=0,rounding_size={0.2*s}", fc=BATH, ec=INK, lw=0.7, zorder=1))
    a = np.arcsin(0.14 / R)                                                    # outline: two circles joined by a tube
    left = np.linspace(a, 2 * np.pi - a, 80); right = np.linspace(-np.pi + a, np.pi - a, 80)
    pts = [(1.05 + R * np.cos(t), yc + R * np.sin(t)) for t in left] + [(1.05 + d + R * np.cos(t), yc + R * np.sin(t)) for t in right]
    ax.add_patch(Polygon([(X(p), Y(q)) for p, q in pts], fc="white", ec=INK, lw=WALL * f, zorder=2))
    rng = np.random.default_rng(5)
    for p, q in inside_flasks(rng, 14, opened, R, d, 1.05, yc):
        ax.add_patch(Circle((X(p), Y(q)), 0.065 * s, fc=BLACK, ec="none", zorder=4))
    xv = 1.05 + d / 2                                                         # valve
    if opened:
        line(ax, [X(xv)] * 2, [Y(yc + 0.14), Y(yc + 0.42)], lw=2.2 * f, zorder=5)
    else:
        line(ax, [X(xv)] * 2, [Y(yc - 0.14), Y(yc + 0.42)], lw=2.2 * f, zorder=5)
    line(ax, [X(xv - 0.17), X(xv + 0.17)], [Y(yc + 0.42)] * 2, lw=1.6 * f, zorder=5)
    thermometer(ax, X(0.31), Y(2.12), 0.32 * s, HOT)                          # clear of the flask
    text(ax, X(0.43), Y(2.36), temp, ha="left", size=8.5)
    if label:
        text(ax, X(1.05), Y(0.35), "ideal gas", size=8); text(ax, X(1.05 + d), Y(0.35), "ideal gas" if opened else "vacuum", size=8)


# ---------- ch. 2: gas that lifts a piston ----------
fig, ax = canvas(0.6, (-1.9, 5.1), (-0.15, 6.0))
yi, yf, w = 1.55, 3.45, 3.0
piston(ax, 0, yi, w, yf - yi - 0.36, color=GHOST, ec="#AAAAAA", z=1); piston(ax, 0, yf, w, 1.95)
beaker(ax, 0, 0, w, 4.9)
for y, lab in [(yi, "initial ($i$)"), (yf, "final ($f$)")]:
    line(ax, [-0.35, 3.75], [y, y], REF, 0.8, ":", zorder=5); text(ax, -0.42, y, lab, ha="right", size=8.5)
for x in np.linspace(0.45, 2.55, 6):
    arr(ax, (x, 1.18), (x, 1.5), lw=0.8, size=5); arr(ax, (x, 0.4), (x, 0.08), lw=0.8, size=5)
arr(ax, (0.4, 0.8), (0.06, 0.8), lw=0.8, size=5); arr(ax, (2.6, 0.8), (2.94, 0.8), lw=0.8, size=5)
text(ax, 1.5, 0.79, "$P$", size=10)
arr(ax, (2.55, 5.45), (2.55, 3.87), WINE, 1.6, 10); text(ax, 2.55, 5.68, r"$P_{\mathrm{ext}}$", color=WINE, size=10)
arr(ax, (2.55, 1.98), (2.55, 3.4), CYAN, 1.6, 10)
arr(ax, (3.6, yi), (3.6, yf), lw=0.8, size=6, style="<|-|>"); text(ax, 3.72, 2.62, r"$h=\int_i^f dh$", ha="left", size=9.5)
arr(ax, (3.95, yi), (3.95, yi + 0.33), REF, 0.8, 5); text(ax, 4.05, yi + 0.17, "$dh$", ha="left", size=8, color="#555555")
save(fig, f"{out}/ch2_piston.png")


# ---------- ch. 3: Joule expansion ----------
fig, ax = canvas(0.9, (0, 10.0), (0, 2.7))
joule(ax, 0, 0, False); joule(ax, 5.6, 0, True, temp=r"$T_f$")
arr(ax, (4.5, 1.2), (5.5, 1.2), lw=1.6, size=11)
save(fig, f"{out}/ch3_joule.png")


# ---------- ch. 3 and 5: expansion and compression of a gas under a piston ----------
def gas_state(ax, x, y, level, lab, pv):
    """Beaker 1.5 wide with a piston at height level; the state number is written next to the piston level."""
    ax.add_patch(Rectangle((x, y + 0.02), 1.5, 1.75, fc="white", ec="none", zorder=1))
    piston(ax, x, y + level, 1.5, 2.15 - level); beaker(ax, x, y, 1.5, 1.8)
    text(ax, x + 0.75, y + level / 2, pv, size=9)
    side = -0.45 if lab == "1" else 1.95
    line(ax, [x - 0.2, x + 1.7], [y + level] * 2, REF, 0.8, ":", zorder=5); text(ax, x + side, y + level, f"$\\mathbf{{{lab}}}$", size=10)


def small_piston(ax, x, y, up):
    """Small beaker (0.8 wide) that shows the direction of the piston."""
    ax.add_patch(Rectangle((x - 0.12, y), 0.95, 1.0, fc="white", ec="none", zorder=1))
    lo, hi = 0.28, 0.62
    piston(ax, x, y + (lo if up else hi), 0.8, 0.95 - (lo if up else hi) + 0.12, thick=0.1, color=GHOST, ec="#AAAAAA", z=1.5)  # rod runs up behind the dark piston
    piston(ax, x, y + (hi if up else lo), 0.8, 0.95 - (hi if up else lo) + 0.12, thick=0.1); beaker(ax, x, y, 0.8, 1.0, lw=0.9)
    arr(ax, (x + 0.62, y + (lo if up else hi)), (x + 0.62, y + (hi if up else lo + 0.08)), CYAN if up else WINE, 1.2, 7, z=6)


def piston_cycle(path, top, bottom, extra=None):
    fig, ax = canvas(0.75, (-4.1, 4.1), (-3.95, 3.95))
    ring_arrow(ax, (0, 0), 2.3, 0.75, 157, 25, EXPAND, top); ring_arrow(ax, (0, 0), 2.3, 0.75, -23, -155, COMPRESS, bottom)
    gas_state(ax, -3.45, -0.95, 0.55, "1", r"$P_1V_1$"); gas_state(ax, 1.95, -0.95, 1.2, "2", r"$P_2V_2$")
    small_piston(ax, -0.4, 2.76, True); small_piston(ax, -0.4, -3.88, False)
    if extra:
        extra(ax)
    save(fig, path)


def spontaneity(ax):
    """Fig. 5.1: the top leg is what the isolated system does by itself; the bottom leg is a reversible path,
    driven by the surroundings, used only to calculate Delta S (it is not labelled non-spontaneous)."""
    line(ax, [-0.28, -0.08, 0.32], [1.33, 1.11, 1.65], GREEN, 3.0)
    text(ax, 0, 0.72, "spontaneous", color=GREEN, size=9.5); text(ax, 0, 0.3, r"isolated, $Q=0$", size=8.5)
    text(ax, 0, -0.42, "driven from outside", color=WINE, size=9.5); text(ax, 0, -0.84, r"path used to calculate $\Delta S$", size=8.5)


piston_cycle(f"{out}/ch3_piston_cycle.png", "EXPANSION", "COMPRESSION")
piston_cycle(f"{out}/ch5_spontaneity.png", "IRREVERSIBLE", "REVERSIBLE", spontaneity)

# ---------- ch. 4: Joule expansion closed in a cycle ----------
fig, ax = canvas(0.85, (-5.3, 5.3), (-2.95, 2.95))
ring_arrow(ax, (0, 0), 2.35, 0.8, 150, 26, EXPAND, "EXPANSION"); ring_arrow(ax, (0, 0), 2.35, 0.8, -30, -154, COMPRESS, "COMPRESSION")
joule(ax, -5.2, -1.0, False, s=0.86, temp=r"$T_{\mathrm{const}}$", f=0.9); joule(ax, 1.4, -1.0, True, s=0.86, temp=r"$T_{\mathrm{const}}$", f=0.9)
text(ax, -4.6, 1.4, r"$\mathbf{1}$", size=10); text(ax, 4.6, 1.4, r"$\mathbf{2}$", size=10)
save(fig, f"{out}/ch4_joule_cycle.png")


# ---------- ch. 4: heat engine and refrigerator ----------
def carnot_machine(path, engine, width):
    fig, ax = canvas(width, (-5.0, 5.0), (-3.0, 2.3))
    k = width / 0.8
    for x, col, name, T in [(-4.95, tint(HOT, 0.35), "hot\nreservoir", "$T_h$"), (3.05, tint(COLD, 0.45), "cold\nreservoir", "$T_l$")]:
        ax.add_patch(FancyBboxPatch((x, -2.2), 1.9, 4.4, boxstyle="round,pad=0,rounding_size=0.18", fc=col, ec=INK, lw=0.7, zorder=1))
        text(ax, x + 0.95, 1.6, name, size=8.5); text(ax, x + 1.2, -1.3, T, size=10); thermometer(ax, x + 0.62, -1.6, 0.6, HOT if x < 0 else COLD, level=0.85 if x < 0 else 0.35)
    n = 16; th = np.linspace(0, 2 * np.pi, 4 * n, endpoint=False) + 0.05                       # gear
    r = np.where((np.arange(4 * n) % 4) < 2, 1.36, 1.2)
    ax.add_patch(Polygon(np.column_stack([r * np.cos(th), r * np.sin(th)]), fc="#17171A", ec="none", zorder=3))
    text(ax, 0, 0, "ideal\n" + ("heat engine" if engine else "refrigerator") + "\nfollowing\nCarnot cycle", size=8 if k > 0.95 else 7.5, color="white", linespacing=1.05)
    hot, cold = [(-3.0, 0), (-1.42, 0)], [(1.42, 0), (3.0, 0)]
    for (a, b), col, lab, xm in [(hot, HOT, "$|Q_h|$", -2.35), (cold, COLD, "$|Q_l|$", 2.08)]:
        if not engine:
            a, b = b, a; xm += 0.27 if xm < 0 else 0.27
        fat_arrow(ax, a, b, 0.62, 0.5, col); text(ax, xm, 0, lab, color="white", size=8.5)
        text(ax, (a[0] + b[0]) / 2, 0.75, "heat in" if (col == HOT) == engine else "heat out", size=8, color=col)
    a, b = (0, -1.45), (0, -2.4)
    fat_arrow(ax, *((a, b) if engine else (b, a)), 0.42, 0.4, GREEN)
    text(ax, 0.55, -1.9, "work out" if engine else "work in", size=8, color=GREEN, ha="left"); text(ax, 0, -2.7, r"$|W_{\mathrm{TOT}}|$", color=GREEN, size=9.5)
    save(fig, path)


carnot_machine(f"{out}/ch4_heat_engine.png", True, 0.85)
carnot_machine(f"{out}/ch4_refrigerator.png", False, 0.85)

# ---------- ch. 11: Joule-Thomson expansion ----------
fig, ax = canvas(0.9, (-5.0, 5.0), (-2.35, 2.45))
for y in (-1.45, 1.25):
    ax.add_patch(Rectangle((-5, y), 10, 0.2, fc=STEEL, ec=INK, lw=0.6, zorder=3))
for y in (-1.25, 0.1):                                                     # porous plug
    ax.add_patch(Rectangle((-0.1, y), 0.2, 1.15, fc=STEEL, ec=INK, lw=0.6, zorder=3))


def side_piston(x, rod_to, color, ec, z):
    """Piston with its face at x (0.45 thick), rod up to rod_to."""
    ax.add_patch(Rectangle((min(x, rod_to), -0.28), abs(rod_to - x), 0.56, fc=color, ec=ec, lw=0.6, zorder=z))
    ax.add_patch(Rectangle((x, -1.23), 0.42, 2.46, fc=color, ec=ec, lw=0.6, zorder=z + 0.1))


side_piston(-3.75, -5.2, GHOST, "#AAAAAA", 1); side_piston(-2.15, -5.2, STEEL, INK, 2)
side_piston(1.75, 5.2, GHOST, "#AAAAAA", 1); side_piston(3.35, 5.2, STEEL, INK, 2)
arr(ax, (-3.55, 0), (-2.2, 0), CYAN, 1.6, 10, z=6); arr(ax, (1.95, 0), (3.3, 0), CYAN, 1.6, 10, z=6)
for dy in (-0.32, 0, 0.32):                                                # gas through the plug
    arr(ax, (0.12, dy * 0.1), (0.85, dy), SPECIAL, 0.9, 6)
line(ax, [-0.75, 0.12], [0, 0], SPECIAL, 0.9)
for x, k in [(-0.62, 1), (0.62, 2)]:
    thermometer(ax, x, 0.92, 0.85, HOT); text(ax, x, 2.17, f"$T_{k}$", size=10)
    line(ax, [x, x], [-1.05, -1.6], INK, 1.0, zorder=5); ax.add_patch(Circle((x, -1.68), 0.2, fc="white", ec=INK, lw=0.9, zorder=5))
    line(ax, [x, x + 0.1], [-1.68, -1.56], INK, 0.9, zorder=6); text(ax, x, -2.13, f"$P_{k}$", size=10)
for x, lab in [(1.75, "initial ($i$)"), (3.35, "final ($f$)")]:
    line(ax, [x, x], [-1.9, 1.75], REF, 0.8, ":", zorder=5); text(ax, x, 1.93, lab)
arr(ax, (1.75, -1.8), (3.35, -1.8), lw=0.8, size=6, style="<|-|>")
save(fig, f"{out}/ch11_joule_thomson.png")

# ---------- ch. 13: osmosis ----------
fig, ax = canvas(0.9, (-0.6, 9.9), (-1.25, 5.0))
LIQ = tint(CYAN, 0.35)
a, gap, top, rb = 0.9, 1.5, 4.6, 0.75                                     # arm width, distance between the arms, height, inner radius of the bend


def u_tube(x, hl, hr, seed, n):
    """U-tube with the left arm at x; levels hl and hr; solute particles in the left arm and half of the bend."""
    xc = x + a + gap / 2; ro = rb + a; yc = ro
    th = np.linspace(np.pi, 2 * np.pi, 80)
    outer = np.column_stack([xc + ro * np.cos(th), yc + ro * np.sin(th)]); inner = np.column_stack([xc + rb * np.cos(th), yc + rb * np.sin(th)])
    ax.add_patch(Polygon(np.vstack([[x, hl], outer, [x + 2 * a + gap, hr], [x + a + gap, hr], inner[::-1], [x + a, hl]]), fc=LIQ, ec="none", zorder=1))
    line(ax, np.r_[x, outer[:, 0], x + 2 * a + gap], np.r_[top, outer[:, 1], top]); line(ax, np.r_[x + a, inner[:, 0], x + a + gap], np.r_[top, inner[:, 1], top])
    line(ax, [x, x + a], [hl, hl], lw=0.9); line(ax, [x + a + gap, x + 2 * a + gap], [hr, hr], lw=0.9)
    line(ax, [xc, xc], [yc - ro, yc - rb], WINE, 1.6, (0, (1.6, 1.1)), solid_capstyle="butt", zorder=5)
    rng = np.random.default_rng(seed); pts = []
    while len(pts) < n:                                                   # uniform along the arm and the bend, not touching each other
        s = rng.uniform(0, (hl - yc) + np.pi / 2 * (rb + a / 2)); q = rng.uniform(0.17, a - 0.17)
        if s < hl - yc:
            p = (x + q, hl - s)
        else:
            t = np.pi + (s - hl + yc) / (rb + a / 2); p = (xc + (ro - q) * np.cos(t), yc + (ro - q) * np.sin(t))
        if p[1] < hl - 0.15 and p[0] < xc - 0.5 and all(np.hypot(p[0] - o[0], p[1] - o[1]) > 0.27 for o in pts):
            pts.append(p)
    for p in pts:
        ax.add_patch(Circle(p, 0.085, fc=ORANGE, ec="none", zorder=4))
    return xc, yc - ro


h0, hl, hr = 3.3, 3.85, 2.75
xc1, y1 = u_tube(0, h0, h0, 2, 20); xc2, y2 = u_tube(5.4, hl, hr, 2, 20)
for x, h in [(0, h0), (a + gap, h0), (5.4, hl), (5.4 + a + gap, hr)]:
    arr(ax, (x + a / 2, h + 0.62), (x + a / 2, h + 0.06), lw=0.9, size=7); text(ax, x + a / 2, h + 0.82, r"$P^{\mathrm{ext}}$", size=8.5)
for dy in (0.28, 0.5, 0.72):                                              # solvent flows from the pure side into the solution
    arr(ax, (xc1 + 0.42, y1 + dy), (xc1 - 0.38, y1 + dy), SPECIAL, 0.8, 5, z=6)
arr(ax, (3.75, 2.3), (4.95, 2.3), lw=1.3, size=10)
xr = 5.4 + 2 * a + gap                                                    # levels at the end
line(ax, [5.4 + a, xr + 0.55], [hl, hl], REF, 0.8, ":"); line(ax, [5.4, xr + 0.55], [hr, hr], REF, 0.8, ":", zorder=5)
arr(ax, (xr + 0.35, hr), (xr + 0.35, hl), lw=0.8, size=6, style="<|-|>"); text(ax, xr + 0.5, (hl + hr) / 2, r"$\Delta h$", ha="left", size=9.5)
text(ax, 5.3, hr, r"$P^{\mathrm{ext}}+\pi$", ha="right", size=8.5, color=WINE)
text(ax, (xc1 + xc2) / 2, -0.95, "semi-permeable (osmotic) membrane", size=8.5, color=WINE)
for xc, s in [(xc1, 0.3), (xc2, -0.3)]:
    ax.add_patch(FancyArrowPatch(((xc1 + xc2) / 2 + (-2.35 if xc == xc1 else 2.35), -0.95), (xc, -0.1), connectionstyle=f"arc3,rad={-s if xc == xc1 else -s}", arrowstyle="-|>", mutation_scale=7, lw=0.8, color=WINE, shrinkA=0, shrinkB=0))
text(ax, -0.1, 2.2, "solution", size=8, rotation=90, ha="right"); text(ax, 2 * a + gap + 0.1, 2.2, "pure solvent", size=8, rotation=90, ha="left")
save(fig, f"{out}/ch13_osmosis.png")
