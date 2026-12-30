"""Computed phase diagrams for chapters 12 and 13. Usage: python3 scripts/make_figures_ch12_13.py img

Looks used in both chapters: solid black, liquid cyan, gas wine; liquidus and total pressure black, dew point line cyan,
partial pressures wine (A) and orange (B); special points and paths indigo; two-phase regions gray."""
import sys
import numpy as np
import matplotlib.transforms as mtransforms
from matplotlib.patches import Rectangle, FancyArrowPatch
from scipy.optimize import brentq
from figstyle import *

out = sys.argv[1] if len(sys.argv) > 1 else "img"
Rj = 8.314
FADED = "#999999"                            # the same lines at the other pressure, or for the pure solvent

# =================== chapter 12 ===================
# chemical potential vs temperature (water-like entropies, J/(mol K))
T = np.linspace(180, 470, 400)
Tm, Tb = 273.0, 373.0
S_s, S_l, S_g = 30.0, 75.0, 180.0           # schematic entropies: S_gas >> S_liquid > S_solid
curv = 0.03                                  # small downward curvature (S increases with T)
mu_l = lambda T: (-S_l * (T - Tm) - curv * (T - Tm) ** 2) / 1000
mu_s = lambda T: (-S_s * (T - Tm) - curv * (T - Tm) ** 2) / 1000
mu_g0 = lambda T: mu_l(Tb) + (-S_g * (T - Tb) - curv * (T - Tb) ** 2) / 1000
END = T[-1] + 5


def crossings(l, g):
    return brentq(lambda t: mu_s(t) - l(t), 200, 360), brentq(lambda t: l(t) - g(t), 280, 465)


def mu_axes(ax, ylabel=r"$\mu$", xmax=520, ymin=-40):
    ax.set_xlabel("$T$"); ax.set_ylabel(ylabel); ax.set_yticks([]); ax.set_ylim(ymin, 12); ax.set_xlim(175, xmax)


fig, ax = new(0.7, 2.1)
tm, tb = crossings(mu_l, mu_g0)
low = np.minimum(np.minimum(mu_s(T), mu_l(T)), mu_g0(T))
ax.plot(T, low, "-", color="#CCCCCC", lw=5, zorder=0, label="most stable phase", solid_capstyle="butt")
for k, (f, name) in enumerate([(mu_s, "solid"), (mu_l, "liquid"), (mu_g0, "gas")], 1):
    ax.plot(T, f(T), lw=1.2, **look(k)); ax.text(END, f(T[-1]), name, fontsize=8, color=COLORS[k - 1], va="center")
for t in (tm, tb):
    ax.axvline(t, ls=":", color=REF); ax.plot(t, mu_l(t), **point())
mu_axes(ax); ax.set_xticks([tm, tb]); ax.set_xticklabels([r"$T_{\mathrm{m}}$", r"$T_{\mathrm{b}}$"], fontsize=9)
ax.legend(loc="upper right", fontsize=8)
save(fig, f"{out}/ch12_mu_vs_T.png")

fig, ax = new(0.75, 2.25)
shift = Rj * 300 * np.log(0.1) / 1000          # pressure lowered tenfold: gas shifts a lot
shift_l = 0.05 * shift                         # the liquid shifts too, but much less (V_liquid << V_gas)
l2, g2 = (lambda T: mu_l(T) + shift_l), (lambda T: mu_g0(T) + shift)
tm1, tb1 = crossings(mu_l, mu_g0); tm2, tb2 = crossings(l2, g2)
ax.plot(T, mu_l(T), lw=0.9, color=FADED, linestyle=LONG); ax.plot(T, mu_g0(T), lw=0.9, color=FADED, linestyle=SHORT)
for k, (f, name) in enumerate([(mu_s, "solid"), (l2, "liquid"), (g2, "gas, $P_2<P_1$")], 1):
    ax.plot(T, f(T), lw=1.2, **look(k)); ax.text(END, f(T[-1]), name, fontsize=8, color=COLORS[k - 1], va="center")
ax.text(END, mu_g0(T[-1]), "gas, $P_1$", color="#666666", fontsize=8, va="center")
ax.annotate("", xy=(425, g2(425)), xytext=(425, mu_g0(425)), arrowprops=arrow(SPECIAL))
for t in (tm1, tb1, tm2, tb2):
    ax.axvline(t, ls=":", color=REF, lw=0.8)
# crossings: filled at P2, open at P1
ax.plot([tm1, tb1], [mu_s(tm1), mu_l(tb1)], **point(open=True)); ax.plot([tm2, tb2], [mu_s(tm2), l2(tb2)], **{**point(), "zorder": 6})
mu_axes(ax, xmax=545)
ax.set_xticks([tm2, tm1, tb2, tb1]); ax.set_xticklabels(["", "", r"$T_{\mathrm{b}}^{P_2}$", r"$T_{\mathrm{b}}^{P_1}$"], fontsize=9)
# the two melting points are close: put their labels right next to each other, around the midpoint
tr = mtransforms.blended_transform_factory(ax.transData, ax.transAxes)
mid = (tm1 + tm2) / 2
ax.text(mid - 1, -0.035, r"$T_{\mathrm{m}}^{P_2}$", transform=tr, ha="right", va="top")
ax.text(mid + 1, -0.035, r"$T_{\mathrm{m}}^{P_1}$", transform=tr, ha="left", va="top")
save(fig, f"{out}/ch12_mu_pressure.png")

# PT diagram of CO2 (Clausius-Clapeyron), with a water-like anomalous melting line
Ttp, Ptp, Tc, Pc = 216.6, 5.18, 304.1, 73.8
dH_sub = 26100.0
fig, ax = new(0.8, 2.55)
ax.axhline(1, ls=":", color=REF, lw=0.8); ax.text(172, 1.12, "1 bar", color="#555555", fontsize=8)
ax.axhline(Pc, ls=":", color=REF, lw=0.8); ax.axvline(Tc, ls=":", color=REF, lw=0.8)
Ts = np.linspace(170, Ttp, 100); ax.plot(Ts, Ptp * np.exp(-dH_sub / Rj * (1 / Ts - 1 / Ttp)), lw=1.2, **look(1))
Tv = np.linspace(Ttp, Tc, 100)   # schematic: starts flat at the triple point, then rises steeply to the critical point
ax.plot(Tv, Ptp * np.exp(np.log(Pc / Ptp) * ((Tv - Ttp) / (Tc - Ttp)) ** 2), lw=1.2, **look(2))
Pf = np.geomspace(Ptp, 2000, 50); ax.plot(Ttp + (Pf - Ptp) / 200, Pf, lw=1.2, **look(3))
ax.plot(Ttp - (Pf - Ptp) / 1000, np.where(Pf > 150, Pf, np.nan), lw=1.2, **look(4))      # below 150 bar it would lie on the normal line
ax.text(Ttp - 5, 900, "anomalous\n(water-like)", color=ORANGE, fontsize=8, ha="right", va="center")
ax.plot(Ttp, Ptp, **point()); ax.plot(Tc, Pc, **point())
ax.annotate("triple point", (Ttp, Ptp), xytext=(4, -9), textcoords="offset points", color=SPECIAL, fontsize=8)
ax.annotate("critical point", (Tc, Pc), xytext=(-4, 5), textcoords="offset points", color=SPECIAL, fontsize=8, ha="right")
for x, y, t in [(195, 30, "solid"), (252, 35, "liquid"), (262, 600, "compressible\nliquid"), (327, 500, "supercritical\nfluid"),
                (278, 5.0, "vapor"), (327, 15, "gas")]:
    ax.text(x, y, t, fontsize=8.5, ha="center", va="center")
ax.set_yscale("log"); ax.set_xlim(170, 350); ax.set_ylim(0.3, 2000)
ax.set_yticks([1, 10, Pc, 1000]); ax.set_yticklabels(["1", "10", r"$P_c$", "1000"])
ax.set_xticks([175, 200, 225, 250, 275, Tc, 325]); ax.set_xticklabels(["175", "200", "225", "250", "275", r"$T_c$", "325"])
ax.set_xlabel(r"$T/\mathrm{K}$"); ax.set_ylabel(r"$P/\mathrm{bar}$")
save(fig, f"{out}/ch12_PT_CO2.png")


# =================== chapter 13 ===================
def antoine(T_C, A, B, C):        # bar
    return 10 ** (A - B / (C + T_C)) / 750.06
benz = lambda t: antoine(t, 6.90565, 1211.033, 220.790)   # component B (more volatile)
tol = lambda t: antoine(t, 6.95464, 1344.800, 219.482)    # component A
x = np.linspace(0, 1, 201)
PBAR, TDEG = r"$P/\mathrm{bar}$", r"$T/$°C"
PAstar, PBstar = r"$P_{\mathrm{A}}^*$", r"$P_{\mathrm{B}}^*$"
PURE = mark(1, BLACK)                                    # points of the pure components
PURE = {**PURE, "clip_on": False}
W1, H1 = 0.75, 2.3                                       # one diagram
W2, H2 = 1.0, 1.95                                       # two diagrams side by side


def frame(ax, ylabel, left=None, right=None, title=None):
    """Composition diagram with an axis for pure A (left) and one for pure B (right).
    left/right: (value, label) of the pure-component point, written inside next to the axis frame."""
    ax.set_xlim(0, 1); ax.set_xlabel(r"$x_{\mathrm{B}}$", labelpad=-7); ax.set_ylabel(ylabel)
    ax.spines["right"].set_visible(True); ax.tick_params(right=True)
    ax.set_xticks([0, 0.2, 0.4, 0.6, 0.8, 1]); ax.set_xticklabels(["0\nA", "0.2", "0.4", "0.6", "0.8", "1\nB"])
    for side, at in [(left, 0), (right, 1)]:
        if side:
            ax.plot(at, side[0], **PURE)
            if at == 1:                                  # the right axis has no numbers: the label goes there
                ax.annotate(side[1], xy=(1, side[0]), xytext=(6, 0), textcoords="offset points", ha="left", va="center", annotation_clip=False)
            else:
                off = side[2] if len(side) > 2 else (6, 5)
                ax.annotate(side[1], xy=(0, side[0]), xytext=off, textcoords="offset points", ha="left" if off[0] > 0 else "right", va="center")
    if title:
        ax.set_title(title)


def region(ax, *where, size=9):
    for px, py, name in where:
        ax.text(px, py, name, fontsize=size, ha="center", va="center")


# one volatile component
fig, ax = new(W1, H1)
PA = tol(25)
ax.plot(x, (1 - x) * PA, lw=1.2, **look(1))
region(ax, (0.68, 0.033, "liquid"), (0.22, 0.010, "vapor"))
ax.set_ylim(0, 0.045); frame(ax, PBAR, left=(PA, PAstar), title="toluene (A) + nonvolatile solute (B), 25 °C")
save(fig, f"{out}/ch13_Px_one_volatile.png")

# two volatile components: partial and total pressures
PA, PB = tol(25), benz(25)
fig, ax = new(W1, H1)
ax.plot(x, (1 - x) * PA + x * PB, lw=1.2, **look(1))
ax.plot(x, (1 - x) * PA, lw=1.2, **look(3)); ax.plot(x, x * PB, lw=1.2, **look(4))
ax.text(0.5, 0.0225, r"$P_{\mathrm{A}}$", color=WINE); ax.text(0.84, 0.088, r"$P_{\mathrm{B}}$", color=ORANGE)
ax.text(0.45, 0.086, r"$P_{\mathrm{TOT}}$", ha="right")
region(ax, (0.2, 0.115, "liquid"), (0.75, 0.035, "vapor"))
ax.set_ylim(0, 0.14); frame(ax, PBAR, (PA, PAstar, (4, 14)), (PB, PBstar), "toluene (A) + benzene (B), 25 °C")
save(fig, f"{out}/ch13_Px_ideal.png")


def path(ax, xi, yi, y0, yline, y1, base):
    """Path i -> liquidus -> tie line -> dew line -> f of the two worked diagrams."""
    ax.annotate("", xy=(xi, yline), xytext=(xi, y0), arrowprops={**arrow(SPECIAL), "shrinkB": 2})
    ax.annotate("", xy=(yi, y1), xytext=(yi, yline), arrowprops={**arrow(SPECIAL), "shrinkB": 2})
    ax.plot([xi, yi], [yline, yline], color=SPECIAL, lw=0.9, linestyle=(0, (3, 1.5)))
    ax.plot([xi, yi, xi, yi], [yline, yline, y0, y1], **point())
    ax.plot([xi, xi], [base, min(yline, y0)], ":", color=SPECIAL, lw=0.8); ax.plot([yi, yi], [base, min(yline, y1)], ":", color=SPECIAL, lw=0.8)
    ax.annotate("$i$", (xi, y0), xytext=(5, 0), textcoords="offset points", color=SPECIAL, va="center")
    ax.annotate("$f$", (yi, y1), xytext=(5, 0), textcoords="offset points", color=SPECIAL, va="center")
    for v, lab in [(xi, r"$x_{\mathrm{B}}^i$"), (yi, r"$y_{\mathrm{B}}^f$")]:
        ax.annotate(lab, (v, base), xytext=(-3, 3), textcoords="offset points", color=SPECIAL, ha="right", va="bottom")


# liquidus and dew point lines
Pliq = (1 - x) * PA + x * PB
ydew = x * PB / Pliq
fig, ax = new(W1, H1)
ax.fill_betweenx(Pliq, ydew, x, color=REGION, lw=0)
ax.plot(x, Pliq, lw=1.2, **look(1)); ax.plot(ydew, Pliq, lw=1.2, **look(2))
xi = 0.4; Pi = (1 - xi) * PA + xi * PB
path(ax, xi, xi * PB / Pi, 0.125, Pi, 0.03, 0)            # final state f at 0.03 bar: all vapor
region(ax, (0.17, 0.118, "liquid"), (0.83, 0.03, "vapor"))
ax.text(0.04, 0.076, "liquidus\n(bubble point) line", fontsize=8, va="bottom")
ax.text(0.73, 0.062, "dew point line", color=CYAN, fontsize=8, va="center")
ax.annotate("liquid + vapor", xy=(0.62, 0.083), xytext=(0.68, 0.126), fontsize=8, ha="center", va="center", arrowprops=arrow(INK, "-", lw=0.6))
ax.set_ylim(0, 0.14); frame(ax, PBAR, (PA, PAstar, (5, -8)), (PB, PBstar), "toluene (A) + benzene (B), 25 °C")
save(fig, f"{out}/ch13_Px_liquidus_dew.png")

# Tx diagram at 1 atm
P0 = 1.01325
Tbub = np.array([brentq(lambda t: (1 - xx) * tol(t) + xx * benz(t) - P0, 60, 130) for xx in x])
ybub = x * benz(Tbub) / P0
TAb, TBb = r"$T_{\mathrm{b}}^{\mathrm{A}}$", r"$T_{\mathrm{b}}^{\mathrm{B}}$"


def tx_base(ax, title):
    ax.fill_betweenx(Tbub, x, ybub, color=REGION, lw=0)
    ax.plot(x, Tbub, lw=1.2, **look(1)); ax.plot(ybub, Tbub, lw=1.2, **look(2))
    ax.set_ylim(75, 115); frame(ax, TDEG, (Tbub[0], TAb, (4, 9)), (Tbub[-1], TBb), title)


fig, ax = new(W1, H1)
tx_base(ax, "toluene (A) + benzene (B), 1 atm")
xi = 0.3; Ti = np.interp(xi, x, Tbub); yi = np.interp(xi, x, ybub)
path(ax, xi, yi, 84, Ti, 107, 75)                         # f at 107 °C, above the dew line: all vapor
region(ax, (0.82, 108, "vapor"), (0.12, 84, "liquid"))
ax.text(0.2, 111, "dew point line", color=CYAN, fontsize=8); ax.text(0.62, 81.5, "liquidus line", fontsize=8)
save(fig, f"{out}/ch13_Tx_ideal.png")

# fractional distillation: staircase + column
fig, (ax, ax2) = new(1.0, 2.35, 1, 2, gridspec_kw={"width_ratios": [2.0, 1]})
tx_base(ax, "theoretical plates")
xs = 0.15; steps = 0
while xs < 0.95 and steps < 6:
    Tn = np.interp(xs, x, Tbub); yn = np.interp(xs, x, ybub); Tnext = np.interp(yn, x, Tbub)
    ax.plot([xs, yn, yn], [Tn, Tn, Tnext], "-", color=SPECIAL, lw=1.0)
    steps += 1; ax.text(yn + 0.012, Tn + 0.2, str(steps), color=SPECIAL, fontsize=8, ha="left", va="bottom")
    xs = yn
ax2.axis("off"); ax2.set_xlim(-0.9, 4.6); ax2.set_ylim(-1.0, 11.4)
ax2.add_patch(Rectangle((1, 1), 2, 8, fc="#F2F2F2", ec=INK, lw=0.8))
for yy in np.linspace(2, 8, 6):
    ax2.plot([1.1, 2.6] if int(yy) % 2 == 0 else [1.4, 2.9], [yy, yy], "-", color=INK, lw=0.9)
arr = dict(arrowstyle="-|>", mutation_scale=8, lw=1.0, shrinkA=0, shrinkB=0)
ax2.add_patch(FancyArrowPatch((2, 9), (2, 9.9), color=COLD, **arr))
ax2.text(2, 9.95, "vapor rich in B\n(to condenser)", ha="center", va="bottom", fontsize=7.5, color=COLD)
ax2.add_patch(FancyArrowPatch((2, 1), (2, 0.1), color=HOT, **arr))
ax2.text(2, 0.0, "liquid rich in A", ha="center", va="top", fontsize=7.5, color=HOT)
ax2.add_patch(FancyArrowPatch((-0.2, 5), (1, 5), color=BLACK, **arr))
ax2.text(-0.1, 5.25, "feed", fontsize=7.5, ha="center")
ax2.text(3.15, 5, "trays\n(plates)", fontsize=7.5, va="center")
ax2.text(3.15, 1.4, "heat", fontsize=7.5, color=HOT); ax2.text(3.15, 8.4, "cooler", fontsize=7.5, color=COLD)
save(fig, f"{out}/ch13_distillation.png")


# non-ideal solutions (one-parameter Margules model, ln gamma_A = W x_B^2)
def margules_fig(ax, PA, PB, W, title):
    gA = np.exp(W * x ** 2); gB = np.exp(W * (1 - x) ** 2)
    pa = (1 - x) * gA * PA; pb = x * gB * PB
    ax.plot(x, (1 - x) * PA + x * PB, ":", color=REF)
    ax.plot(x, pa + pb, lw=1.2, label=r"$P_{\mathrm{TOT}}$", **look(1))
    ax.plot(x, pa, lw=1.2, label=r"$P_{\mathrm{A}}$", **look(3)); ax.plot(x, pb, lw=1.2, label=r"$P_{\mathrm{B}}$", **look(4))
    ax.set_ylim(0, 1.6); frame(ax, PBAR, (PA, PAstar, (-4, 8)), (PB, PBstar), title)


# only A is volatile: Raoult's and Henry's laws
fig, ax = new(W1, H1)
W, PA = 1.0, 1.0
ax.plot(x, (1 - x) * np.exp(W * x ** 2) * PA, lw=1.2, **look(1))
ax.plot(x, (1 - x) * PA, lw=1.2, **look(2)); ax.text(0.5, 0.42, "Raoult's law", color=CYAN, fontsize=8, ha="right")
xh = np.linspace(0.6, 1, 50); ax.plot(xh, (1 - xh) * PA * np.exp(W), lw=1.2, **look(3))
ax.text(0.69, 0.92, "Henry's law", color=WINE, fontsize=8)
region(ax, (0.3, 1.1, "liquid"), (0.2, 0.25, "vapor"))
ax.set_ylim(0, 1.3); frame(ax, PBAR, left=(PA, PAstar, (4, 8)), title="only A is volatile (model mixture)")
save(fig, f"{out}/ch13_Px_henry.png")

fig, axs = new(W2, H2, 1, 2); fig.get_layout_engine().set(wspace=0.06)
margules_fig(axs[0], 0.6, 1.0, 1.4, "positive deviation")
margules_fig(axs[1], 0.6, 1.0, -1.4, "negative deviation")
axs[1].legend(loc="upper center", ncol=1, fontsize=8); axs[1].set_ylabel("")
save(fig, f"{out}/ch13_Px_nonideal.png")


# Tx with azeotropes (model mixture: Clausius-Clapeyron vapor pressures + Margules)
def Psat(T, Tb, dH=35000.0):
    return P0 * np.exp(-dH / Rj * (1 / T - 1 / Tb))


def tx_nonideal(ax, W, title):
    TbA, TbB = 360.0, 352.0
    Tl, yv = [], []
    for xx in x:
        gA, gB = np.exp(W * xx ** 2), np.exp(W * (1 - xx) ** 2)
        f = lambda t: (1 - xx) * gA * Psat(t, TbA) + xx * gB * Psat(t, TbB) - P0
        t = brentq(f, 250, 450); Tl.append(t); yv.append(xx * gB * Psat(t, TbB) / P0)
    Tl = np.array(Tl) - 273.15; yv = np.array(yv)
    ax.plot(x, Tl, lw=1.2, label="liquidus line", **look(1)); ax.plot(yv, Tl, lw=1.2, label="dew point line", **look(2))
    k = np.argmin(Tl) if W > 0 else np.argmax(Tl)
    ax.plot(x[k], Tl[k], **point())
    ax.annotate("azeotrope", (x[k], Tl[k]), xytext=(0, -11 if W > 0 else 6), textcoords="offset points", ha="center", color=SPECIAL, fontsize=8)
    frame(ax, TDEG, (Tl[0], TAb, (4, 9) if W > 0 else (4, -9)), (Tl[-1], TBb), title)
    ax.set_ylim(Tl.min() - 6, Tl.max() + 8 if W > 0 else Tl.max() + 6)


fig, axs = new(W2, H2, 1, 2); fig.get_layout_engine().set(wspace=0.06)
tx_nonideal(axs[0], 1.2, "minimum-boiling azeotrope")
tx_nonideal(axs[1], -1.2, "maximum-boiling azeotrope")
axs[0].legend(loc="upper right"); axs[1].set_ylabel("")
save(fig, f"{out}/ch13_Tx_azeotropes.png")

# activity coefficients from the vapor pressure of A
fig, axs = new(W2, H2, 1, 2); fig.get_layout_engine().set(wspace=0.06)
for ax, W, title in [(axs[0], 1.0, r"$\gamma_{\mathrm{A}}>1$"), (axs[1], -1.0, r"$0<\gamma_{\mathrm{A}}<1$")]:
    PA = 1.0; pa = (1 - x) * np.exp(W * x ** 2) * PA
    ax.plot(x, pa, lw=1.2, **look(1)); ax.plot(x, (1 - x) * PA, lw=1.2, **look(2))
    xb = 0.6; pm = (1 - xb) * np.exp(W * xb ** 2) * PA; pr = (1 - xb) * PA
    ax.plot([xb, xb], [0, max(pm, pr)], ":", color=REF)
    ax.plot(xb, pm, **mark(1)); ax.plot(xb, pr, **mark(2))
    ax.annotate(r"$P_{\mathrm{A}}$", (xb, pm), xytext=(5, 3) if W > 0 else (-5, -4), textcoords="offset points", ha="left" if W > 0 else "right", va="center")
    ax.annotate(r"$P_{\mathrm{A}}^{\mathrm{R}}=x_{\mathrm{A}}P_{\mathrm{A}}^*$", (xb, pr), xytext=(-5, -5) if W > 0 else (4, 5),
                textcoords="offset points", ha="right" if W > 0 else "left", va="center", color=CYAN)
    ax.text(0.04, 0.06, "Raoult's law", color=CYAN, fontsize=8)
    ax.set_ylim(0, 1.15); frame(ax, r"$P_{\mathrm{A}}/\mathrm{bar}$", left=(PA, PAstar, (5, 7)), title=title)
axs[1].set_ylabel("")
save(fig, f"{out}/ch13_activity.png")

# colligative properties: mu-T with the solution line
fig, ax = new(0.75, 2.35)
lower = -3.0   # schematic lowering of the chemical potential of the solvent, RT ln x
sol = lambda T: mu_l(T) + lower
tm0, tb0 = crossings(mu_l, mu_g0); tm1, tb1 = crossings(sol, mu_g0)
for t in (tm0, tb0, tm1, tb1):
    ax.axvline(t, ls=":", color=REF, lw=0.8)
for k, f, name in [(1, mu_s, "solid"), (2, mu_l, "pure solvent"), (3, mu_g0, "gas"), (4, sol, "solution")]:
    ax.plot(T, f(T), lw=1.2, **look(k)); ax.text(END, f(T[-1]) + {2: 0.5, 4: -0.5}.get(k, 0), name, fontsize=8, color=COLORS[k - 1], va="center")
# crossings: pure solvent (open) and solution (filled)
ax.plot([tm0, tb0], [mu_s(tm0), mu_l(tb0)], **point(open=True)); ax.plot([tm1, tb1], [mu_s(tm1), sol(tb1)], **point())
ax.annotate("", xy=(tm1, -43), xytext=(tm0, -43), arrowprops=arrow(SPECIAL)); ax.annotate("", xy=(tb1, -43), xytext=(tb0, -43), arrowprops=arrow(SPECIAL))
for t, name in [(tm1, "melting point\ndecrease"), (tb1, "boiling point\nincrease")]:
    ax.text(t + 4, -40.5, name, color=SPECIAL, fontsize=8, bbox=dict(fc="white", ec="none", pad=0.3))
mu_axes(ax, xmax=560, ymin=-48)
ax.set_xticks([tm1, tm0, tb0, tb1]); ax.set_xticklabels([r"$T_{\mathrm{m}}$", r"$T_{\mathrm{m}}^*$", r"$T_{\mathrm{b}}^*$", r"$T_{\mathrm{b}}$"], fontsize=9)
for lab, dx in zip(ax.get_xticklabels(), (0, 0, -3, 3)):      # the two boiling points are close
    lab.set_transform(lab.get_transform() + mtransforms.ScaledTranslation(dx / 72, 0, fig.dpi_scale_trans))
save(fig, f"{out}/ch13_colligative.png")

# simple eutectic: naphthalene (A) + benzene (B), ideal solubility of each pure solid in the liquid
# (melting points and enthalpies of fusion: naphthalene 353.4 K, 19.01 kJ/mol; benzene 278.7 K, 9.87 kJ/mol)
TmA, HA = 353.4, 19010.0
TmB, HB = 278.68, 9870.0
xA_liq = lambda T: np.exp(HA / Rj * (1 / TmA - 1 / T))      # liquid in equilibrium with pure solid A
xB_liq = lambda T: np.exp(HB / Rj * (1 / TmB - 1 / T))      # liquid in equilibrium with pure solid B
Te = brentq(lambda T: xA_liq(T) + xB_liq(T) - 1, 200, TmB - 0.01); xe = xB_liq(Te)
fig, ax = new(0.8, 2.4)
TA = np.linspace(Te, TmA, 200); TB = np.linspace(Te, TmB, 200)
ax.fill_between(1 - xA_liq(TA), Te - 273.15, TA - 273.15, color=REGION, lw=0)
ax.fill_between(xB_liq(TB), Te - 273.15, TB - 273.15, color=REGION, lw=0)
ax.plot(1 - xA_liq(TA), TA - 273.15, lw=1.2, **look(1)); ax.plot(xB_liq(TB), TB - 273.15, lw=1.2, **look(1))
ax.plot([0, 1], [Te - 273.15] * 2, lw=1.2, **look(3))
ax.plot(xe, Te - 273.15, **point())
ax.annotate("eutectic", (xe, Te - 273.15), xytext=(0, -11), textcoords="offset points", color=SPECIAL, fontsize=8, ha="center")
Ti = 1 / (1 / TmA - Rj / HA * np.log(1 - 0.5))              # liquidus temperature at x_B = 0.5
region(ax, (0.68, 58, "liquid"), (0.33, 20, "liquid + solid A"), (0.4, -12, "solid A + solid B"))
ax.annotate("liquid + solid B", xy=(0.95, -0.5), xytext=(0.98, 38), fontsize=8, ha="right", arrowprops=arrow(INK, "-", lw=0.6))
ax.set_ylim(-20, 90)
frame(ax, TDEG, (TmA - 273.15, r"$T_{\mathrm{m}}^{\mathrm{A}}$", (5, 5)), (TmB - 273.15, r"$T_{\mathrm{m}}^{\mathrm{B}}$"), "naphthalene (A) + benzene (B), 1 atm")
save(fig, f"{out}/ch13_eutectic.png")
print(f"eutectic: T = {Te - 273.15:.1f} C, x_B = {xe:.3f}; liquidus at x_B = 0.5: {Ti - 273.15:.1f} C")
