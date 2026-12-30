"""Figures for chapter 2 (work in isothermal expansions). Usage: python3 scripts/make_figures_ch2.py img"""
import sys
import numpy as np
from figstyle import *

out = sys.argv[1] if len(sys.argv) > 1 else "img"
nRT = 0.08314 * 298          # L bar, 1 mol of ideal gas at 298 K
P = lambda V: nRT / V
V = np.linspace(0.12, 1.25, 400)
Vi, V1, Vf = 0.2, 0.5, 1.0
BOX = dict(fc="white", ec="none", pad=1.5)


def base(Vi=Vi, mid=False):
    fig, ax = new(0.7, 1.95)
    ax.plot(V, P(V), color=BLACK)
    for v, lab in [(Vi, "$i$"), (Vf, "$f$")] + ([(V1, "1")] if mid else []):
        ax.plot([v, v], [0, P(v)], ":", color=REF, lw=0.8, zorder=1); ax.plot([0, v], [P(v), P(v)], ":", color=REF, lw=0.8, zorder=1)
        ax.plot(v, P(v), **point())
        ax.annotate(lab, (v, P(v)), xytext=(4, 3), textcoords="offset points", color=SPECIAL)
    ax.set_xlim(0, 1.25); ax.set_ylim(0, 140)
    ax.set_xlabel(r"$V/\mathrm{L}$"); ax.set_ylabel(r"$P/\mathrm{bar}$")
    return ax, fig


FIRST, SECOND = dict(edgecolor=CYAN, hatch="/////"), dict(edgecolor=WINE, hatch="\\\\\\\\\\")   # areas of the two steps


def area(ax, v0, v1, p, look, label=None):
    ax.fill_between([v0, v1], 0, p, facecolor="none", lw=0.9, zorder=1.5, **look)
    if label:
        ax.text((v0 + v1) / 2, p / 2, label, ha="center", va="center", fontsize=8.5, bbox=BOX)


ax, fig = base(Vi=0.25); save(fig, f"{out}/ch2_pv_isotherm.png")
ax, fig = base(); area(ax, Vi, Vf, P(Vf), FIRST, r"$P_f\,(V_f-V_i)$"); save(fig, f"{out}/ch2_pv_1step.png")
ax, fig = base(mid=True); area(ax, Vi, V1, P(V1), FIRST, r"$P_1\,(V_1-V_i)$"); save(fig, f"{out}/ch2_pv_2stepA.png")
ax, fig = base(mid=True); area(ax, V1, Vf, P(Vf), SECOND, r"$P_f\,(V_f-V_1)$"); save(fig, f"{out}/ch2_pv_2stepB.png")

ax, fig = base(mid=True); area(ax, Vi, V1, P(V1), FIRST); area(ax, V1, Vf, P(Vf), SECOND)
ax.text(0.5, 12, r"$|W_{\mathrm{2\text{-}step}}|$", ha="center", va="center", bbox=BOX)
save(fig, f"{out}/ch2_pv_2step.png")

ax, fig = base()
Vs = np.linspace(Vi, Vf, 200)
ax.fill_between(Vs, 0, P(Vs), color=REGION, lw=0, zorder=0)
for n, col, lw in [(6, CYAN, 1.0), (30, WINE, 0.7)]:       # solid stairs: dashes would hide the small steps
    edges = np.linspace(Vi, Vf, n + 1)
    vv = np.repeat(edges, 2)[:-1]; pp = np.repeat(P(edges), 2)[1:]
    ax.plot(vv, pp, "-", color=col, lw=lw)
ax.text(0.5, 13, r"$|W_{\max}|$", ha="center", va="center", bbox=BOX)
for y, lab, col in [(84, "6 steps", CYAN), (71, "30 steps", WINE), (58, r"$\infty$ steps (gray area)", "#555555")]:
    ax.text(0.62, y, lab, color=col, fontsize=8)
save(fig, f"{out}/ch2_pv_max.png")
