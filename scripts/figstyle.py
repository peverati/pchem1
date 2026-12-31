"""Common style for the computed figures of P-Chem 1 and P-Chem 2: Coulomb6 (https://peverati.github.io/Coulomb6/).
The same file is in both books: keep the two copies identical.

Figures are drawn at their printed size: new(0.7, 2.0) is 70% of the text width of the PDF (4.5 in) and 2.0 in high,
and the .qmd must show it with width=70%. Then text is 9/8/7.5 pt, curves 1 pt, and markers about 3.5 pt on the page.

Series take colors, line styles, and markers in order: black solid circle, cyan long-dash square, wine short-dash diamond,
orange dash-dot triangle, green dash-dot-dot star, indigo dotted triangle down.
Colors with a fixed meaning in both books: indigo = special points, nodes, and annotations; wine/cyan = positive/negative,
spin up/down, hot/cold; gray = reference lines and two-phase regions.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_rgb

TEXTWIDTH = 4.5                      # inches, text width of the printed book
BLACK, CYAN, WINE, ORANGE, GREEN, INDIGO = COLORS = ["#000000", "#138EBD", "#8A010E", "#F26B06", "#2C6C53", "#4600FD"]
SOLID, LONG, SHORT, DASHDOT, DASHDOTDOT, DOTTED = LINES = ["-", (0, (8, 2)), (0, (4, 2)), "-.", (0, (6, 1.5, 1, 1.5, 1, 1.5)), ":"]
MARKERS, SIZES = ["o", "s", "D", "^", "*", "v"], [3.5, 3.25, 3.0, 3.9, 6.0, 3.9]
SPECIAL = INDIGO                     # special points, nodes, annotations
HOT = POS = WINE
COLD = NEG = CYAN
REF = "#777777"                      # reference lines
REGION = "#DDDDDD"                   # two-phase regions and other gray areas
STEEL, INK = "#A6A6A6", "#333333"    # apparatus in the drawings

plt.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix",
    "font.size": 9, "axes.labelsize": 9, "axes.titlesize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "legend.fontsize": 7.5, "legend.frameon": False, "legend.handlelength": 2.8,
    "lines.linewidth": 1.0, "lines.markersize": 3.5, "lines.markeredgewidth": 0.8,
    "axes.linewidth": 0.7, "xtick.major.width": 0.7, "ytick.major.width": 0.7, "xtick.major.size": 3.5, "ytick.major.size": 3.5,
    "axes.spines.top": False, "axes.spines.right": False, "hatch.linewidth": 0.6,
    "axes.prop_cycle": matplotlib.cycler(color=COLORS) + matplotlib.cycler(linestyle=LINES),
    "figure.constrained_layout.use": True, "figure.constrained_layout.h_pad": 0.02, "figure.constrained_layout.w_pad": 0.02,
    "savefig.dpi": 450,
})


def look(k):
    """Color and line style of the k-th series (1 to 6)."""
    return dict(color=COLORS[k - 1], linestyle=LINES[k - 1])


def mark(k=1, color=None, open=False):
    """k-th marker (1 to 6), filled or open. Default color: that of the k-th series."""
    c = color or COLORS[k - 1]
    return dict(marker=MARKERS[k - 1], markersize=SIZES[k - 1], color=c, linestyle="none", markeredgecolor=c,
                markerfacecolor="white" if open else c, zorder=5)


def point(open=False):
    """Special point: indigo circle (a little larger than a data point)."""
    return {**mark(1, SPECIAL, open), "markersize": 4.2}


def arrow(color=INK, style="-|>", lw=1.0, size=8, **kw):
    """arrowprops for ax.annotate."""
    return dict(arrowstyle=style, color=color, lw=lw, mutation_scale=size, shrinkA=0, shrinkB=0, **kw)


def tint(color, strength=0.25):
    """The color mixed with white (strength 0 = white, 1 = the full color), for filled areas."""
    return tuple(1 - strength * (1 - c) for c in to_rgb(color))


# The standard Coulomb6 gradients for maps: cold for energies, warm for probabilities, sign for plus and minus (white is zero).
COLD_MAP = LinearSegmentedColormap.from_list("coulomb6_cold", ["#1A0B4E", "#220C73", "#281498", "#3423B6", "#4038C8", "#3A50CB", "#2564C9", "#0076C4", "#0386BF",
    "#3B95BD", "#62A3BB", "#7FB0BA", "#99BDB9", "#B0CAB8", "#C9D7B7", "#E3E5B5", "#FFF3B4"], 512)
WARM_MAP = LinearSegmentedColormap.from_list("coulomb6_warm", ["#22020A", "#36050B", "#4F000C", "#69000D", "#83000E", "#98160C", "#AA2A06", "#BD3B00", "#D04C00",
    "#E15C00", "#F46E0D", "#FF8428", "#FF9B42", "#FFB15C", "#FFC877", "#FFDE95", "#FFF3B4"], 512)
SIGN_MAP = LinearSegmentedColormap.from_list("coulomb6_sign", ["#0A4560", "#005D82", "#0075A1", "#118DBB", "#46A5D3", "#76BEE7", "#A8D7F5", "#D7EDFC", "#FFFFFF",
    "#FAE5E3", "#F2C6C4", "#E6A7A2", "#D78882", "#C76B63", "#B54F47", "#A1302B", "#8A010E"], 512)


def new(width, height, *grid, **kw):
    """Figure at its printed size: width as a fraction of the text width, height in inches."""
    return plt.subplots(*(grid or (1, 1)), figsize=(width * TEXTWIDTH, height), **kw)


def save(fig, path):
    fig.savefig(path)
    plt.close(fig)
    print("saved", path)
