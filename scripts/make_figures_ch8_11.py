"""Computed figures for chapters 8-11. Usage: python3 scripts/make_figures_ch8_11.py img"""
import sys
import numpy as np
from scipy.optimize import brentq
from figstyle import *

out = sys.argv[1] if len(sys.argv) > 1 else "img"
R = 0.08314  # L bar / (mol K)

# ---------- ch. 8: A and G decrease to a minimum ----------
fig, axs = new(0.9, 1.7, 1, 2)
t = np.linspace(0, 5, 300)
for k, (ax, lab, cond) in enumerate(zip(axs, ["$A$", "$G$"], ["constant $T,V$", "constant $T,P$"]), 1):
    ax.axhline(1, ls=":", color=REF)
    ax.plot(t, 1 + 2 * np.exp(-1.2 * t), lw=1.2, **look(k))
    ax.text(4.9, 0.93, "equilibrium", ha="right", va="top", color="#555555", fontsize=8)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("$t$"); ax.set_ylabel(lab)
    ax.set_title(cond); ax.set_ylim(0.6, 3.2); ax.set_xlim(0, 5)
save(fig, f"{out}/ch8_AG_minimum.png")

# ---------- ch. 9: G of liquid and gaseous ethanol vs pressure at 310 K ----------
T = 310.0; Rk = 8.314e-3
G_l0 = -174.0                        # kJ/mol, liquid (nearly flat)
Pvap = 0.15                          # bar
G_g0 = G_l0 - Rk * T * np.log(Pvap)  # so that the curves cross at Pvap
Vl = 0.0584 * 0.1                    # kJ/(mol bar): 58.4 mL/mol = 0.0584 L/mol, and 1 L bar = 0.1 kJ
Pp = np.linspace(0.005, 10, 600)
fig, ax = new(0.75, 2.2)
ax.plot(Pp, G_l0 + Vl * (Pp - 1), lw=1.2, **look(2))
ax.plot(Pp, G_g0 + Rk * T * np.log(Pp), lw=1.2, **look(3))
ax.plot(Pvap, G_l0, **point())
ax.annotate(r"$P^*_{\mathrm{vap}}=0.15$ bar", (Pvap, G_l0), xytext=(1.3, -177.5), va="center", color=SPECIAL,
            arrowprops={**arrow(SPECIAL, lw=0.8, size=8), "shrinkB": 4, "connectionstyle": "arc3,rad=-0.25"})
ax.text(8, -162.6, "gas", color=WINE); ax.text(8, -173.3, "liquid", color=CYAN)
ax.text(0.3, -160.4, r"1 mol of C$_2$H$_5$OH, $T=310$ K", fontsize=8)
ax.set_xlim(0, 10); ax.set_ylim(-180, -159)
ax.set_xlabel(r"$P/\mathrm{bar}$"); ax.set_ylabel(r"$\Delta_{\mathrm{f}}G/(\mathrm{kJ\,mol^{-1}})$")
save(fig, f"{out}/ch9_G_vs_P_ethanol.png")

# ---------- ch. 10: van 't Hoff plots ----------
fig, axs = new(0.9, 1.75, 1, 2)
x = np.linspace(0, 1, 50)
for k, (ax, slope, title) in enumerate([(axs[0], -1, "endothermic, $\\Delta H^{\\ominus}>0$"),
                                        (axs[1], 1, "exothermic, $\\Delta H^{\\ominus}<0$")], 1):
    line = lambda x: 0.5 + slope * 0.6 * (x - 0.5)
    ax.plot(x, line(x), lw=1.2, **look(k))
    for xi, lab in [(0.15, "1"), (0.85, "2")]:
        ax.plot(xi, line(xi), **point())
        ax.annotate(lab, (xi, line(xi)), xytext=(3, 3) if slope < 0 else (-3, 5), textcoords="offset points", color=SPECIAL)
    ax.text(0.5 if slope < 0 else 0.62, 0.08, r"slope $=-\Delta H^{\ominus}/R$", ha="center", fontsize=8)
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("$1/T$"); ax.set_ylabel(r"$\ln K$")
    ax.set_title(title); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
save(fig, f"{out}/ch10_vanthoff.png")

# ---------- ch. 11: ideal gas laws ----------
fig, ax = new(0.7, 2.05)
V = np.linspace(0.02, 1.25, 400)
for k, Tk in enumerate([300, 900], 1):
    ax.plot(V, R * Tk / V, lw=1.2, **look(k))
ax.text(0.55, R * 300 / 0.55 + 12, "$T_1$"); ax.text(0.55, R * 900 / 0.55 + 12, "$T_2>T_1$", color=CYAN)
ax.set_ylim(0, 600); ax.set_xlim(0, 1.25); ax.set_xlabel(r"$V/\mathrm{L}$"); ax.set_ylabel(r"$P/\mathrm{bar}$")
ax.set_title("1 mol, constant $T$ (isotherms)")
save(fig, f"{out}/ch11_PV_ideal.png")

tc = np.linspace(-273.15, 200, 300)


def lin_plot(path, vals, ylabel, title, unit_lab, labels):
    fig, ax = new(0.7, 2.15)
    for k, (v, lab) in enumerate(zip(vals, labels), 1):
        ax.plot(tc, R * (tc + 273.15) / v, lw=1.2, label=lab, **look(k))
        y0 = R * 273.15 / v
        ax.plot(0, y0, **mark(k))
        ax.annotate(f"{y0:.1f} {unit_lab}", (0, y0), xytext=(5, -9), textcoords="offset points", color=COLORS[k - 1], fontsize=8)
    ax.plot(-273.15, 0, clip_on=False, **point())
    ax.set_xlabel(r"$T/$°C"); ax.set_ylim(0, 46); ax.set_xlim(-280, 200)
    # y axis drawn at 0 degC, with its label written horizontally at the top of the axis;
    # absolute zero marked as an indigo tick label below the x axis
    ax.spines["left"].set_position(("data", 0))
    ax.set_yticks([10, 20, 30, 40]); ax.set_yticklabels([])
    for yt in [10, 20, 30, 40]:  # tick labels on a white background, so the lines do not run through them
        ax.text(-12, yt, str(yt), ha="right", va="center", fontsize=8, zorder=4, bbox=dict(fc="white", ec="none", pad=0.6))
    ax.text(8, 46, ylabel, va="top", ha="left")
    ax.set_xticks([-273.15, -100, 0, 100, 200])
    ax.set_xticklabels(["\u2212273.15", "\u2212100", "0", "100", "200"])
    ax.get_xticklabels()[0].set_color(SPECIAL); ax.get_xticklines()[0].set_color(SPECIAL)
    ax.legend(loc="upper left", fontsize=8); ax.set_title(title)
    save(fig, path)


lin_plot(f"{out}/ch11_VT_ideal.png", [1.0, 2.0], r"$V/\mathrm{L}$", "1 mol, constant $P$ (isobars)", "L",
         [r"$P_1=1$ bar", r"$P_2=2$ bar $>P_1$"])
lin_plot(f"{out}/ch11_PT_ideal.png", [1.0, 2.0], r"$P/\mathrm{bar}$", "1 mol, constant $V$ (isochors)", "bar",
         [r"$V_1=1$ L", r"$V_2=2$ L $>V_1$"])

# Avogadro's law
fig, ax = new(0.7, 2.05)
nn = np.linspace(0, 3, 50)
for k, Tk in enumerate([273.15, 373.15], 1):
    ax.plot(nn, nn * R * Tk / 1.0, lw=1.2, label=f"$T={Tk:.0f}$ K", **look(k))
ax.plot([1, 1], [0, R * 273.15], ":", color=SPECIAL)
ax.plot(1, R * 273.15, **point())
ax.annotate(f"1 mol: {R*273.15:.1f} L", (1, R * 273.15), xytext=(8, -12), textcoords="offset points", color=SPECIAL, fontsize=8)
ax.set_xlabel(r"$n/\mathrm{mol}$"); ax.set_ylabel(r"$V/\mathrm{L}$"); ax.set_xlim(0, 3); ax.set_ylim(0, 100)
ax.legend(loc="upper left", fontsize=8); ax.set_title("constant $P=1$ bar")
save(fig, f"{out}/ch11_V_n_ideal.png")

# ---------- ch. 11: van der Waals compressibility factors ----------
gases = {"H$_2$": (0.2476, 0.02661), "CO$_2$": (3.640, 0.04267)}


def vdw_V(P, T, a, b):
    """Molar volume of the gas-like root of the vdW equation."""
    roots = np.roots([P, -(P * b + R * T), a, -a * b])
    real = roots[np.abs(roots.imag) < 1e-9].real
    return real.max()


Pgrid = np.linspace(0.5, 600, 300)
fig, ax = new(0.75, 2.2)
ax.axhline(1, ls=":", color=REF); ax.text(250, 0.955, "ideal gas", fontsize=8, va="top", color="#555555")
for k, (name, (a, b)) in enumerate(gases.items(), 1):
    z = [p * vdw_V(p, 350, a, b) / (R * 350) for p in Pgrid]
    ax.plot(Pgrid, z, lw=1.2, **look(k))
    ax.text(590, 1.27 if k == 1 else 0.84, ("Type I (" if k == 1 else "Type II (") + name + ")", color=COLORS[k - 1], ha="right")
ax.set_xlim(0, 600); ax.set_xlabel(r"$P/\mathrm{bar}$"); ax.set_ylabel("$z$"); ax.set_title("van der Waals gases at 350 K")
save(fig, f"{out}/ch11_z_vs_P.png")

fig, axs = new(1.0, 2.1, 1, 2, sharey=True)
TB_CO2 = 3.640 / (0.04267 * R)
order = {200: 1, 350: 2, 500: 3, 1000: 4, TB_CO2: 5, 2000: 6}      # each temperature has the same look in both panels
for ax, (name, (a, b)), temps in zip(axs, gases.items(), [(200, 500, 1000), (350, 500, TB_CO2, 2000)]):
    ax.axhline(1, ls="-", color="#BBBBBB", lw=0.7)
    for Tk in temps:
        z = [p * vdw_V(p, Tk, a, b) / (R * Tk) for p in Pgrid]
        ax.plot(Pgrid, z, lw=1.2, label=r"$T_{\mathrm{B}}=1026$ K" if Tk == TB_CO2 else f"{Tk:.0f} K", **look(order[Tk]))
    ax.set_xlabel(r"$P/\mathrm{bar}$"); ax.set_xlim(0, 600)
    ax.legend(loc="upper left"); ax.set_title(("Type I: " if name.startswith("H") else "Type II: ") + name)
assert round(TB_CO2) == 1026
axs[0].set_ylabel("$z$"); axs[0].set_ylim(0.4, 1.8)
save(fig, f"{out}/ch11_z_vs_T.png")


# ---------- ch. 11: van der Waals isotherms with the liquid-vapor dome (reduced units) ----------
def p_r(v, t):
    return 8 * t / (3 * v - 1) - 3 / v ** 2


def maxwell(t):
    """Coexistence pressure and volumes for reduced temperature t<1 (equal-area construction)."""
    def area(p):
        roots = np.sort(np.roots([3 * p, -(p + 8 * t), 9, -3]).real)
        vl, vg = roots[0], roots[-1]
        integ = (8 * t / 3) * np.log((3 * vg - 1) / (3 * vl - 1)) + 3 / vg - 3 / vl
        return integ - p * (vg - vl), vl, vg
    vs = np.linspace(0.34, 6, 20000); ps = p_r(vs, t)
    d = np.diff(ps); ext = np.where(np.sign(d[:-1]) != np.sign(d[1:]))[0] + 1
    pmin, pmax = max(ps[ext[0]], 1e-4), ps[ext[1]]
    p = brentq(lambda q: area(q)[0], pmin + 1e-6, pmax - 1e-6)
    return p, area(p)[1], area(p)[2]


tdome = np.linspace(0.8, 0.9999, 80)
dome = [maxwell(t) for t in tdome]
vl_d = [d[1] for d in dome]; vg_d = [d[2] for d in dome]; p_d = [d[0] for d in dome]
fig, ax = new(0.8, 2.5)
dv = np.concatenate([vl_d, [1.0], vg_d[::-1]]); dp = np.concatenate([p_d, [1.0], p_d[::-1]])
ax.fill(dv, dp, color=REGION, lw=0)
ax.plot(dv, dp, color=WINE, linestyle=SHORT, lw=1.0)
vv = np.linspace(0.42, 4.5, 800)
for t, lab in [(0.88, "$T_1$"), (0.94, "$T_2$"), (1.0, "$T_c$"), (1.08, "$T_3$"), (1.2, "$T_4$"), (1.4, "$T_5$")]:
    pp = p_r(vv, t)
    if t < 1:
        p0, vl0, vg0 = maxwell(t)
        pp = np.where((vv > vl0) & (vv < vg0), p0, pp)
    # solid lines: long dashes would break the steep liquid branches and the flat steps; Tc is black and thicker
    col, lw = (BLACK, 1.4) if t == 1.0 else (CYAN, 0.9)
    ax.plot(vv, pp, "-", color=col, lw=lw)
    # labels spread out vertically at the right end, each joined to its own isotherm by a short leader line
    ylab = {0.88: 0.425, 0.94: 0.52, 1.0: 0.615, 1.08: 0.71, 1.2: 0.805, 1.4: 0.90}[t]
    ax.plot([4.5, 4.62, 4.75], [p_r(4.5, t), ylab, ylab], "-", color=col, lw=0.5)
    ax.text(4.78, ylab, lab, va="center", fontsize=8, color=col)
ax.plot(1, 1, **point()); ax.annotate("critical point", (1, 1), xytext=(4, 4), textcoords="offset points", color=SPECIAL, fontsize=8, bbox=dict(fc="white", ec="none", pad=0.4))
box = dict(fc="white", ec="none", pad=0.8)
ax.text(0.55, 0.985, "liquid", fontsize=8, ha="center", va="center", bbox=box); ax.text(1.75, 0.47, "liquid + vapor", fontsize=8, ha="center")
ax.text(3.25, 0.57, "vapor", fontsize=8, ha="center", va="center", bbox=box); ax.text(1.75, 1.45, "gas", fontsize=8, ha="center", va="center", bbox=box)
ax.set_xlim(0.3, 5.1); ax.set_ylim(min(p_d), 2.0)
ax.set_xlabel(r"$\overline{V}/\overline{V}_c$"); ax.set_ylabel(r"$P/P_c$")
save(fig, f"{out}/ch11_vdw_isotherms.png")
