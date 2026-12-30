"""Figures for chapter 8. Usage (from the project root): python3 scripts/make_figures_ch8.py img"""
import sys
from matplotlib.patches import FancyArrowPatch
from figstyle import *
from machine import draw_machine, draw_machine_ax

out = sys.argv[1] if len(sys.argv) > 1 else "img"
S = ("S", "$S$", "$dS$"); V = ("V", "$V$", "$dV$"); T = ("T", "$T$", "$dT$"); P = ("P", "$P$", "$dP$")
n = ("n", r"$n_i$", r"$dn_i$")
draw_machine(f"{out}/machine_U.png", "$U$", [S, V, n], width=0.45)

# Legendre transformations as knob swaps
fig, ax = new(0.95, 3.45)
ax.set_xlim(0.6, 20.4); ax.set_ylim(0.3, 16.4); ax.set_aspect("equal"); ax.axis("off")
s = 0.82
draw_machine_ax(ax, 0.0, 5.5, s, "$U$", [S, V, n], "internal energy", f=0.8)
for y0, disp, knobs, title, lab in [
        (11.0, "$H$", [S, P, n], "enthalpy", r"$H=U+PV$" + "\nswap $V$ for $P$"),
        (5.5, "$A$", [T, V, n], "Helmholtz energy", r"$A=U-TS$" + "\nswap $S$ for $T$"),
        (0.0, "$G$", [T, P, n], "Gibbs energy", r"$G=U-TS+PV$" + "\nswap both")]:
    draw_machine_ax(ax, 12.6, y0, s, disp, knobs, title, f=0.8)
    ax.add_patch(FancyArrowPatch((7.9, 8.0), (13.1, y0 + 2.5), arrowstyle="-|>", mutation_scale=9, lw=1.1, color=SPECIAL, shrinkA=0, shrinkB=0))
    # labels beside the arrows, never on them: above the upper and middle arrows, below the lower one
    x, y, ha, va = {11.0: (9.7, 11.0, "right", "bottom"), 5.5: (11.4, 8.3, "center", "bottom"), 0.0: (9.7, 4.9, "right", "top")}[y0]
    ax.text(x, y, lab, ha=ha, va=va, fontsize=8, color=SPECIAL)
save(fig, f"{out}/ch8_legendre_machines.png")
