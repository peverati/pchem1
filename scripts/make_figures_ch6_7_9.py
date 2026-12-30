"""Figures for chapters 6, 7, and 9: entropy of water vs T and the unattainability of 0 K (ch. 6),
Hess cycle for methane combustion (ch. 7), and Gibbs energy of reaction vs T for the four sign combinations of Delta H and Delta S.
Usage: python3 scripts/make_figures_ch6_7_9.py img"""
import sys
import numpy as np
from figstyle import *

out = sys.argv[1] if len(sys.argv) > 1 else "img"

# ---------- ch. 7: enthalpy-level diagram of the Hess cycle (data of eq-someDfH) ----------
H_el, H_r, H_p = 0.0, -75.0, -394.0 + 2 * (-286.0)
fig, ax = new(0.85, 2.7)


def level(x0, x1, y, col):
    ax.plot([x0, x1], [y, y], "-", color=col, lw=1.8, solid_capstyle="butt")


def link(x0, y0, x1, y1, col):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=arrow(col, lw=1.1, size=9))


level(0.55, 1.95, H_el, BLACK)
ax.text(1.97, H_el + 22, r"C$_{(s)}$ + 2 H$_{2(g)}$ + 2 O$_{2(g)}$ (elements)", ha="right", fontsize=8)
level(-0.1, 0.8, H_r, CYAN)
ax.text(0.33, H_r - 24, r"CH$_{4(g)}$ + 2 O$_{2(g)}$", ha="center", va="top", fontsize=8, color=CYAN)
level(1.2, 2.0, H_p, WINE)
ax.text(1.6, H_p - 24, r"CO$_{2(g)}$ + 2 H$_2$O$_{(l)}$", ha="center", va="top", fontsize=8, color=WINE)
link(0.65, H_el - 3, 0.65, H_r + 3, CYAN)
link(1.75, H_el - 3, 1.75, H_p + 6, WINE)
ax.text(1.8, (H_el + H_p) / 2, r"$\Delta_{\mathrm{f}}H^{\ominus}_{\mathrm{CO_2}}$" + "\n" + r"$+\,2\,\Delta_{\mathrm{f}}H^{\ominus}_{\mathrm{H_2O}}$" + "\n" + r"$= -966$", fontsize=8, color=WINE, va="center")
link(0.42, H_r - 85, 1.3, H_p + 6, SPECIAL)
ax.text(0.7, (H_r + H_p) / 2 - 20, r"$\Delta_{\mathrm{rxn}}H^{\ominus}$" + "\n" + r"$= -966-(-75)$" + "\n" + r"$= -891$", fontsize=8, color=SPECIAL, ha="right", va="center")
ax.text(-0.15, H_r, r"$\Delta_{\mathrm{f}}H^{\ominus}_{\mathrm{CH_4}} = -75$", fontsize=8, color=CYAN, ha="right", va="center")
ax.set_xlim(-0.95, 2.45); ax.set_ylim(-1060, 80)
ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
ax.set_ylabel(r"$H^{\ominus}/(\mathrm{kJ\,mol^{-1}})$")
save(fig, f"{out}/ch7_hess_methane.png")

# ---------- ch. 6: absolute entropy of water at 1 bar vs T (approximate heat capacities) ----------
Tm, Tb = 273.15, 373.15
dHfus, dHvap = 6010.0, 40650.0
Cp_ice = lambda T: 37.8 * (T / Tm) ** 0.86            # simple fit to the heat capacity of ice (about 38 J/(mol K) at 0 C)
Cp_liq, Cp_gas = 75.3, 33.6
T1 = np.linspace(1e-3, Tm, 300); S1 = 37.8 / 0.86 * (T1 / Tm) ** 0.86      # integral of Cp/T from 0
S_m_s = S1[-1]; S_m_l = S_m_s + dHfus / Tm
T2 = np.linspace(Tm, Tb, 200); S2 = S_m_l + Cp_liq * np.log(T2 / Tm)
S_b_l = S2[-1]; S_b_g = S_b_l + dHvap / Tb
T3 = np.linspace(Tb, 450, 100); S3 = S_b_g + Cp_gas * np.log(T3 / Tb)
fig, ax = new(0.75, 2.3)
# phases in every figure of the book: solid black, liquid cyan, gas wine
ax.plot(T1, S1, lw=1.2, **look(1)); ax.plot(T2, S2, lw=1.2, **look(2)); ax.plot(T3, S3, lw=1.2, **look(3))
ax.plot([Tm, Tm], [S_m_s, S_m_l], ":", color=SPECIAL); ax.plot([Tb, Tb], [S_b_l, S_b_g], ":", color=SPECIAL)
ax.text(Tm - 6, (S_m_s + S_m_l) / 2 + 10, r"$\frac{\Delta_{\mathrm{fus}}H}{T_{\mathrm{m}}}$", color=SPECIAL, fontsize=11, ha="right", va="center")
ax.text(Tb - 6, (S_b_l + S_b_g) / 2, r"$\frac{\Delta_{\mathrm{vap}}H}{T_{\mathrm{b}}}$", color=SPECIAL, fontsize=11, ha="right", va="center")
ax.text(150, 14, "ice"); ax.text(305, S_m_l - 12, "liquid", color=CYAN); ax.text(400, S_b_g - 17, "vapor", color=WINE)
ax.plot(0, 0, clip_on=False, **point())
ax.annotate(r"third law: $S=0$ at $0\;\mathrm{K}$", (0, 0), xytext=(12, 104), color=SPECIAL, fontsize=8,
            arrowprops={**arrow(SPECIAL, lw=0.7, size=7), "shrinkB": 4})
ax.set_xlim(0, 450); ax.set_ylim(0, 220)
ax.set_xticks([0, 100, 200, Tm, Tb]); ax.set_xticklabels(["0", "100", "200", r"$T_{\mathrm{m}}$", r"$T_{\mathrm{b}}$"])
ax.set_xlabel(r"$T/\mathrm{K}$"); ax.set_ylabel(r"$S/(\mathrm{J\,mol^{-1}\,K^{-1}})$")
save(fig, f"{out}/ch6_S_vs_T_water.png")
print(f"S(ice, Tm) = {S_m_s:.1f}, S(liq, Tm) = {S_m_l:.1f}, S(liq, 298) = {S_m_l + Cp_liq*np.log(298.15/Tm):.1f}, "
      f"S(liq, Tb) = {S_b_l:.1f}, S(gas, Tb) = {S_b_g:.1f}")

# ---------- ch. 6: unattainability of absolute zero (cooling by alternating isothermal and adiabatic steps) ----------
Tg = np.linspace(0, 1, 300)
S1 = lambda T: 1.0 * T ** 0.8          # entropy with the control parameter at its first value (e.g., zero magnetic field)
S2 = lambda T: 0.55 * T ** 0.8         # second value (e.g., high field): lower entropy at the same T; both reach S = 0 at T = 0
fig, ax = new(0.75, 2.3)
ax.plot(Tg, S1(Tg), lw=1.2, **look(1)); ax.plot(Tg, S2(Tg), lw=1.2, **look(2))
ax.text(0.8, S1(0.8) + 0.05, "parameter $X_1$", fontsize=8, ha="right")
ax.text(0.97, S2(0.97) - 0.12, "parameter $X_2$", color=CYAN, fontsize=8, ha="right", va="top")
T = 0.9
for k in range(7):
    s_hi, s_lo = S1(T), S2(T)
    ax.plot([T, T], [s_hi, s_lo], "-", color=SPECIAL, lw=0.9)                  # isothermal step: X1 -> X2
    Tn = (s_lo / 1.0) ** (1 / 0.8)                                             # adiabatic step: X2 -> X1 at constant S
    ax.plot([T, Tn], [s_lo, s_lo], color=SPECIAL, lw=0.9, linestyle=(0, (3, 1.5)))
    T = Tn
ax.text(0.89, (S1(0.9) + S2(0.9)) / 2 + 0.02, "isothermal", color=SPECIAL, fontsize=8, va="center", ha="right")
ax.text(0.62, S2(0.9) + 0.02, "adiabatic", color=SPECIAL, fontsize=8)
ax.plot(0, 0, clip_on=False, **mark(1))
ax.annotate("both curves reach $S=0$\nat $T=0$ (third law)", (0, 0), xytext=(0.36, 0.03), fontsize=8, va="bottom",
            arrowprops={**arrow(lw=0.7, size=7), "shrinkB": 4})
ax.set_xlim(0, 1); ax.set_ylim(0, 1.0); ax.set_xticks([0]); ax.set_yticks([])
ax.set_xlabel("$T$"); ax.set_ylabel("$S$")
save(fig, f"{out}/ch6_unattainability.png")

# ---------- ch. 9: Delta G = Delta H - T Delta S for the four sign combinations ----------
T = np.linspace(0, 1000, 200)
cases = [(50, -0.1, r"$\Delta H>0,\ \Delta S<0$:" + "\nnever spontaneous"),
         (-50, -0.1, r"$\Delta H<0,\ \Delta S<0$:" + "\nspontaneous at low $T$"),
         (50, 0.1, r"$\Delta H>0,\ \Delta S>0$:" + "\nspontaneous at high $T$"),
         (-50, 0.1, r"$\Delta H<0,\ \Delta S>0$:" + "\nalways spontaneous")]
fig, ax = new(0.9, 2.5)
ax.axhspan(-170, 0, color="#EEEEEE", lw=0); ax.axhline(0, color=REF, lw=0.7, linestyle="-")
ax.text(25, -160, r"$\Delta G<0$: spontaneous", fontsize=8)
ax.text(25, 160, r"$\Delta G>0$: not spontaneous", fontsize=8, va="top")
for k, (dH, dS, lab) in enumerate(cases, 1):
    ax.plot(T, dH - T * dS, lw=1.2, **look(k))
    ax.text(1015, dH - 1000 * dS, lab, color=COLORS[k - 1], fontsize=8, va="center", clip_on=False)
ax.plot(500, 0, **point())
ax.annotate(r"$T=\frac{\Delta H}{\Delta S}$", (500, 0), xytext=(0, 13), textcoords="offset points", color=SPECIAL, fontsize=10, ha="center")
ax.set_xlim(0, 1000); ax.set_ylim(-170, 170)
ax.set_xticks([0]); ax.set_yticks([0]); ax.set_xlabel("$T$"); ax.set_ylabel(r"$\Delta G$")
save(fig, f"{out}/ch9_dG_vs_T.png")
