"""Figures for chapter 14 (kinetics). Usage: python3 scripts/make_figures_ch14.py img"""
import sys
import numpy as np
from figstyle import *

out = sys.argv[1] if len(sys.argv) > 1 else "img"
A0 = 1.6
t = np.linspace(0, 4, 300)


def simple(path, y, ylabel, title, slope_lab):
    fig, ax = new(0.7, 1.95)
    ax.plot(t, y, "-", color=BLACK, lw=1.2)
    ax.set_xlabel("$t$"); ax.set_ylabel(ylabel); ax.set_title(title)
    ax.set_xlim(0, 4); ax.set_ylim(min(0, y.min() * 1.1), max(2.0, y.max() * 1.1))
    if slope_lab:
        k = 150; up = "+" in slope_lab       # label just below the line, on the side away from the curve
        ax.annotate(slope_lab, (t[k], y[k]), xytext=(6, -10) if up else (-6, -10), textcoords="offset points",
                    color=SPECIAL, ha="left" if up else "right", va="top")
    save(fig, path)


k0, k1, k2 = 0.4, 0.8, 0.4
simple(f"{out}/ch14_zeroth.png", np.clip(A0 - k0 * t, 0, None), r"$[\mathrm{A}]$", "zeroth-order reaction", r"slope $=-k_0$")
simple(f"{out}/ch14_first.png", A0 * np.exp(-k1 * t), r"$[\mathrm{A}]$", "first-order reaction", None)
simple(f"{out}/ch14_first_lin.png", np.log(A0 * np.exp(-k1 * t)), r"$\ln[\mathrm{A}]$", "first-order reaction", r"slope $=-k_1$")
simple(f"{out}/ch14_second_lin.png", 1 / A0 + k2 * t, r"$1/[\mathrm{A}]$", "second-order reaction", r"slope $=+k_2$")

tt = np.linspace(0, 100, 500)


def conc_plot(curves, title, loc="center right", ncol=1):
    """[A] black, [B] cyan, [C] wine, each with its own line style."""
    fig, ax = new(0.75, 2.1)
    for k, (y, lab) in enumerate(zip(curves, ["[A]", "[B]", "[C]"]), 1):
        ax.plot(tt, y, lw=1.2, label=lab, **look(k))
    ax.set_xlabel(r"$t/\mathrm{s}$"); ax.set_ylabel(r"$[\mathrm{X}]/[\mathrm{A}]_0$"); ax.set_ylim(0, 1.05); ax.set_xlim(0, 100)
    ax.legend(loc=loc, ncol=ncol, fontsize=8); ax.set_title(title)
    return fig, ax


def consecutive(k1, k2):
    A = np.exp(-k1 * tt); B = k1 / (k2 - k1) * (np.exp(-k1 * tt) - np.exp(-k2 * tt))
    return A, B, 1 - A - B


fig, ax = conc_plot(consecutive(0.08, 0.04), r"$k_1=0.08\;\mathrm{s^{-1}}$, $k_2=0.04\;\mathrm{s^{-1}}$ (second step slower)")
save(fig, f"{out}/ch14_consecutive_slow2.png")
fig, ax = conc_plot(consecutive(0.08, 2.0), r"$k_1=0.08\;\mathrm{s^{-1}}$, $k_2=2.0\;\mathrm{s^{-1}}$ (first step slower)")
save(fig, f"{out}/ch14_consecutive_slow1.png")

k1c, k2c = 0.04, 0.02
A = np.exp(-(k1c + k2c) * tt); B = k1c / (k1c + k2c) * (1 - A); C = k2c / (k1c + k2c) * (1 - A)
fig, ax = conc_plot([A, B, C], r"competitive: $k_1=0.04\;\mathrm{s^{-1}}$, $k_2=0.02\;\mathrm{s^{-1}}$", loc="upper right", ncol=3)
save(fig, f"{out}/ch14_competitive.png")

kf, kr = 0.1, 0.05
A = (kr + kf * np.exp(-(kf + kr) * tt)) / (kf + kr); B = 1 - A
fig, ax = conc_plot([A, B], r"opposed: $k_1=0.1\;\mathrm{s^{-1}}$, $k_{-1}=0.05\;\mathrm{s^{-1}}$")
for y in (kr / (kf + kr), kf / (kf + kr)):
    ax.axhline(y, ls=":", color=REF, zorder=1)
ax.text(98, kf / (kf + kr) + 0.05, r"$[\mathrm{B}]_{\mathrm{eq}}/[\mathrm{A}]_{\mathrm{eq}}=K_C=k_1/k_{-1}$" + "\n" + r"($=2$ for the rate constants of this example)", fontsize=8, ha="right")
save(fig, f"{out}/ch14_opposed.png")

# Arrhenius plot
fig, ax = new(0.7, 1.95)
x = np.linspace(0, 1, 50); line = lambda x: 0.9 - 0.7 * x
ax.plot(x, line(x), "-", color=BLACK, lw=1.2)
for xi, lab in [(0.25, "1"), (0.75, "2")]:
    ax.plot([xi, xi], [0, line(xi)], ":", color=REF)
    ax.plot(xi, line(xi), **point())
    ax.annotate(lab, (xi, line(xi)), xytext=(3, 4), textcoords="offset points", color=SPECIAL)
ax.set_xticks([0.25, 0.75]); ax.set_xticklabels([r"$1/T_1$", r"$1/T_2$"]); ax.set_yticks([])
ax.text(0.45, 0.66, r"slope $=-E_a/R$")
ax.set_xlabel("$1/T$"); ax.set_ylabel(r"$\ln k$"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
save(fig, f"{out}/ch14_arrhenius.png")

# reaction coordinate diagram: a Gaussian barrier on a smooth step down to the products
s = np.linspace(0, 1, 400)
E = np.exp(-((s - 0.45) / 0.12) ** 2) - 0.5 / (1 + np.exp(-(s - 0.55) * 14))
fig, ax = new(0.7, 2.1)
i_ts = np.argmax(E); Ets = E[i_ts]; Er = E[0]; Ep = E[-1]
for x0, x1, y in [(0, 0.88, Er), (0.7, 1.02, Ep), (0.2, s[i_ts], Ets)]:
    ax.plot([x0, x1], [y, y], ":", color=REF)
ax.plot(s, E, "-", color=BLACK, lw=1.2)
ax.annotate("", xy=(0.2, Ets), xytext=(0.2, Er), arrowprops=arrow(SPECIAL, "<|-|>", size=7))
ax.text(0.22, (Ets + Er) / 2, r"$E_a$", color=SPECIAL, fontsize=10)
ax.annotate("", xy=(0.88, Ep), xytext=(0.88, Er), arrowprops=arrow(CYAN, "<|-|>", size=7))
ax.text(0.9, (Er + Ep) / 2, r"$\Delta E$", color=CYAN, fontsize=10, va="center")
ax.text(s[i_ts], Ets + 0.05, "transition state", ha="center", fontsize=8)
ax.text(0.02, Er + 0.05, "reactants", fontsize=8); ax.text(0.78, Ep - 0.13, "products", fontsize=8)
ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("reaction coordinate"); ax.set_ylabel("$E$")
ax.set_xlim(-0.03, 1.03); ax.set_ylim(Ep - 0.25, Ets + 0.2)
save(fig, f"{out}/ch14_reaction_coordinate.png")
