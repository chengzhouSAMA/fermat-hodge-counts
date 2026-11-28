# -*- coding: utf-8 -*-
"""Generate the figures embedded in the READMEs.

All numbers are the ones printed by the scripts in this directory
(hodge-number.py, diamond44.py, h2-gap.py); nothing is hand-typed twice.
"""
import io, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.text
from matplotlib.ticker import FuncFormatter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "docs", "figures")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.edgecolor": "#444444",
    "axes.linewidth": 0.8,
    "figure.dpi": 200,
})

INK = "#1f3b57"
ACC = "#b5432f"
GREY = "#8a8a8a"


def fmt_int(x, _pos=None):
    return format(int(x), ",d")


def fig_split():
    """One-step joining into two surfaces: where it stops."""
    deg = [5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 21, 22, 24, 33, 44]
    unsplit = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0.5165, 0.3906]
    fig, ax = plt.subplots(figsize=(7.2, 3.0))
    bars = ax.bar([str(d) for d in deg], unsplit, width=0.62, color=[GREY] * 13 + [ACC, ACC])
    for b, v in zip(bars, unsplit):
        if v:
            ax.annotate("%.4f%%" % v, (b.get_x() + b.get_width() / 2, v),
                        textcoords="offset points", xytext=(0, 4),
                        ha="center", fontsize=8, color=ACC)
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("primitive Hodge dimension\nnot reached by one joining (%)")
    ax.set_xlabel("degree $m$  (fourfolds $X^4_m$)")
    ax.set_title("Two degrees resist the one-step surface joining of Shioda's Theorem 2.2",
                 fontsize=10, color=INK, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="y", color="#dddddd", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.annotate("single Galois orbit:\n4 types (2,880 dims)", xy=(13, 0.5165), xytext=(10.6, 0.86),
                fontsize=7.5, color="#333333",
                arrowprops=dict(arrowstyle="-", color="#777777", lw=0.7))
    ax.annotate("single Galois orbit:\n10 types (7,200 dims)", xy=(14, 0.3906), xytext=(13.2, 0.62),
                fontsize=7.5, color="#333333",
                arrowprops=dict(arrowstyle="-", color="#777777", lw=0.7))
    path = os.path.join(OUT, "split-coverage.png")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


def fig_growth():
    """Primitive Hodge dimensions, fourfolds and sixfolds, log scale."""
    m = [3, 4, 5, 6, 7, 8, 10, 12, 44]
    n4 = [20, 141, 400, 1751, 1860, 5881, 19881, 52991, 1843141]
    n6 = [70, 1107, 4900, 38165, 44730, 219871, 1225449, 4882179, 822935947]
    fig, ax = plt.subplots(figsize=(7.2, 3.2))
    ax.plot(m, n4, "o-", color=INK, lw=1.4, ms=4.5, label="$\\dim_\\mathbb{Q}\\,\\mathrm{Hdg}^{2,2}_{prim}(X^4_m)$")
    ax.plot(m, n6, "s-", color=ACC, lw=1.4, ms=4.5, label="$\\dim_\\mathbb{Q}\\,\\mathrm{Hdg}^{3,3}_{prim}(X^6_m)$")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("degree $m$  (log)")
    ax.set_ylabel("primitive Hodge dimension (log)")
    ax.set_title("The count grows with $m$; $m=44$ is the last point, not a limit case",
                 fontsize=10, color=INK, loc="left")
    for x, y in zip(m, n4):
        ax.annotate(format(y, ",d"), (x, y), textcoords="offset points", xytext=(4, -9),
                    fontsize=6.5, color=INK)
    for x, y in zip(m, n6):
        ax.annotate(format(y, ",d"), (x, y), textcoords="offset points", xytext=(4, 5),
                    fontsize=6.5, color=ACC)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(color="#dddddd", linewidth=0.6)
    ax.set_axisbelow(True)
    path = os.path.join(OUT, "primitive-dimensions.png")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


def fig_diamond():
    """The middle Hodge numbers of X^6_44 (primitive part)."""
    labels = ["$h^{3,3}$", "$h^{2,4}=h^{4,2}$", "$h^{1,5}=h^{5,1}$", "$h^{0,6}=h^{6,0}$"]
    values = [130333031003, 62084926672, 5536791413, 32224114]
    fig, ax = plt.subplots(figsize=(7.2, 2.6))
    y = range(len(values))
    ax.barh(list(y), values, color=[INK, "#3f6a8c", "#7d9db5", "#b8c9d6"], height=0.6)
    for i, v in enumerate(values):
        ax.annotate(format(v, ",d"), (v, i), textcoords="offset points", xytext=(4, -2.5),
                    fontsize=7.6, color="#222222", va="center")
    ax.set_yticks(list(y))
    ax.set_yticklabels(labels, fontsize=8.5)
    ax.set_xscale("log")
    ax.set_xlim(1e7, 1e12)
    ax.set_xlabel("dimension (log scale)")
    ax.set_title("Middle Hodge numbers of $X^6_{44}$, primitive part "
                 "(total 265,640,915,401)", fontsize=10, color=INK, loc="left")
    ax.spines[["top", "right"]].set_visible(False)
    ax.grid(axis="x", color="#dddddd", linewidth=0.6)
    ax.set_axisbelow(True)
    path = os.path.join(OUT, "hodge-numbers-x44-6.png")
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    return path


def _overlaps(fig):
    """Pairwise text-overlap check in display coordinates."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    arts = [t for t in fig.findobj(matplotlib.text.Text) if t.get_text().strip()]
    boxes = [(t.get_text()[:22], t.get_window_extent(renderer=r)) for t in arts]
    bad = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i][1], boxes[j][1]
            if a.overlaps(b):
                bad.append((boxes[i][0], boxes[j][0]))
    return bad


def main():
    ok = True
    for f in (fig_split, fig_growth, fig_diamond):
        p = f()
        size = os.path.getsize(p)
        print("%-32s %8d bytes" % (os.path.basename(p), size))
        if size < 15000:
            ok = False
            print("FAIL small figure", p)
    print("FIGURES_OK" if ok else "FIGURES_FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())