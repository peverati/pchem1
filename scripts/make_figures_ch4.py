"""Figures for chapter 4 (Carnot cycle). Usage: python3 scripts/make_figures_ch4.py img"""
import sys
import numpy as np
from matplotlib.patches import Circle, Rectangle, FancyArrowPatch
from figstyle import *

out = sys.argv[1] if len(sys.argv) > 1 else "img"
R = 0.08314            # L bar / (mol K)
Th, Tl = 500.0, 350.0  # K
g = 2.0 / 3.0          # T V^(2/3) = const for a monatomic ideal gas
VA, VB = 0.20, 0.30
VC = VB * (Th / Tl) ** 1.5
VD = VA * (Th / Tl) ** 1.5
P = lambda V, T: R * T / V
Pad = lambda v, Va: P(v, Th * (Va / v) ** g)          # pressure along the adiabat that starts at (Va, Th)

# ---------- PV diagram of the Carnot cycle ----------
fig, ax = new(0.75, 2.35)
V = np.linspace(0.15, 0.62, 400)
hot, cold = dict(color=HOT, linestyle=SHORT), dict(color=COLD, linestyle=LONG)
for T, a, b, col in [(Th, VA, VB, HOT), (Tl, VD, VC, COLD)]:      # the isotherms outside the cycle, thin
    for v in (V[V < a], V[V > b]):
        ax.plot(v, P(v, T), "-", color=tint(col, 0.6), lw=0.6)
v = np.linspace(VA, VB, 100); ax.plot(v, P(v, Th), lw=1.4, **hot)
v = np.linspace(VD, VC, 100); ax.plot(v, P(v, Tl), lw=1.4, **cold)
for Va, Vb in [(VB, VC), (VA, VD)]:
    v = np.linspace(Va, Vb, 100); ax.plot(v, Pad(v, Va), "-", color=BLACK, lw=1.4)
for v, T, lab, off in [(VA, Th, "A", (-9, 1)), (VB, Th, "B", (4, 3)), (VC, Tl, "C", (4, 2)), (VD, Tl, "D", (-9, -8))]:
    ax.plot(v, P(v, T), **point())
    ax.annotate(lab, (v, P(v, T)), xytext=off, textcoords="offset points", color=SPECIAL)
num = dict(fontsize=8, color=BLACK, textcoords="offset points", ha="center", va="center", fontweight="bold")
ax.annotate("1", (0.25, P(0.25, Th)), xytext=(5, 6), **num)
ax.annotate("3", (0.43, P(0.43, Tl)), xytext=(-2, -7), **num)
ax.text(0.62, P(0.55, Th) + 5, r"isotherm $T_h$", color=HOT, fontsize=8, ha="right")
ax.text(0.62, P(0.55, Tl) - 17, r"isotherm $T_l$", color=COLD, fontsize=8, ha="right")
ax.set_xlim(0.15, 0.62); ax.set_ylim(30, 230)
ax.set_xlabel(r"$V/\mathrm{L}$"); ax.set_ylabel(r"$P/\mathrm{bar}$")
fig.canvas.draw()


def adiabat_label(num, text, v0, Va, off):
    """Label beside an adiabat, rotated to follow it (angle measured on screen)."""
    p1, p2 = ax.transData.transform([(v0 - 0.004, Pad(v0 - 0.004, Va)), (v0 + 0.004, Pad(v0 + 0.004, Va))])
    ax.annotate(rf"$\mathbf{{{num}}}$ ({text})", (v0, Pad(v0, Va)), xytext=off, textcoords="offset points", fontsize=7.5, ha="center", va="center",
                rotation=np.degrees(np.arctan2(p2[1] - p1[1], p2[0] - p1[0])), rotation_mode="anchor")


adiabat_label(4, "adiabat 2", 0.236, VA, (-5, -4))   # D -> A
adiabat_label(2, "adiabat 1", 0.425, VB, (4, 5))     # B -> C
save(fig, f"{out}/ch4_carnot_pv.png")


# ---------- the four stages ----------
def stage(path, contact, piston_up, particles, heat):
    """contact: 'hot', 'cold' or 'insulated'; heat: 'in', 'out' or None."""
    fig, ax = new(0.55, 1.75)
    ax.set_xlim(-0.7, 10.1); ax.set_ylim(0.2, 7.6); ax.set_aspect("equal"); ax.axis("off")
    base = {"hot": (tint(HOT, 0.35), r"hot reservoir, $T_h$"), "cold": (tint(COLD, 0.45), r"cold reservoir, $T_l$"),
            "insulated": (REGION, r"insulation, $Q=0$")}[contact]
    ax.add_patch(Rectangle((0.5, 0.3), 9, 1.4, fc=base[0], ec=INK, lw=0.7))
    ax.text(5, 0.97, base[1], ha="center", va="center", fontsize=8.5)
    yp = 5.4 if piston_up else 4.0
    ax.add_patch(Rectangle((3.05, yp), 3.9, 0.35, fc=STEEL, ec=INK, lw=0.6))
    ax.add_patch(Rectangle((4.8, yp + 0.35), 0.4, 7.5 - 0.35 - yp, fc=STEEL, ec=INK, lw=0.6))
    ax.plot([3, 3, 7, 7], [6.8, 1.7, 1.7, 6.8], "-", color=INK, lw=1.3)
    rng = np.random.default_rng(3)
    for _ in range(9):
        ax.add_patch(Circle((rng.uniform(3.4, 6.6), rng.uniform(2.0, yp - 0.3)), 0.17, fc=particles, ec="none"))
    y0, y1 = (4.2, 5.8) if piston_up else (5.8, 4.2)          # motion of the piston
    ax.add_patch(FancyArrowPatch((2.2, y0), (2.2, y1), arrowstyle="-|>", mutation_scale=8, lw=1.1, color=INK, shrinkA=0, shrinkB=0))
    ax.text(1.9, 5.0, "expansion" if piston_up else "compression", fontsize=8, va="center", ha="right")
    if heat:
        a, b = ((7.9, 1.8), (7.9, 3.4)) if heat == "in" else ((7.9, 3.4), (7.9, 1.8))
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=9, lw=1.4, color=SPECIAL, shrinkA=0, shrinkB=0))
        ax.text(8.2, 2.6, r"$|Q_h|$ in" if heat == "in" else r"$|Q_l|$ out", fontsize=8, color=SPECIAL, va="center")
    save(fig, path)


stage(f"{out}/ch4_carnot_stage1.png", "hot", True, HOT, "in")
stage(f"{out}/ch4_carnot_stage2.png", "insulated", True, SPECIAL, None)       # temperature changes: neither hot nor cold
stage(f"{out}/ch4_carnot_stage3.png", "cold", False, COLD, "out")
stage(f"{out}/ch4_carnot_stage4.png", "insulated", False, SPECIAL, None)
