"""Draws the figures from experiments/results/results.json.

    python figures.py

Writes SVG and PNG files to paper/figures/ and the sharing image to site/social.png.
"""
import json
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "paper" / "figures"
RESULTS = ROOT / "experiments" / "results" / "results.json"
MODELS = [("haiku", "Haiku 5.5", "#257de0", "o"), ("sonnet", "Sonnet 5.6", "#f47230", "s"), ("opus", "Opus 5.6", "#00b894", "D")]
INK, SOFT, GRID = "#191919", "#666666", "#e4e4e4"

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": INK,
    "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "axes.titlesize": 10,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "svg.fonttype": "path", "svg.hashsalt": "figures", "figure.facecolor": "white",
})


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.svg", metadata={"Date": None, "Creator": None})
    fig.savefig(OUT / f"{name}.png", dpi=200, metadata={"Software": None})
    plt.close(fig)


def dots(ax, rows, xlabel, band=True, value=lambda r: r):
    """One row per comparison, one dot with a 95% interval per model."""
    if band:
        ax.axvspan(-5, 5, color="#f3f3f3", lw=0, zorder=0)
    ax.axvline(0, color=SOFT, lw=1, zorder=1)
    ax.grid(axis="x", color=GRID, lw=0.7, zorder=0)
    ax.set_axisbelow(True)
    for i, (_, data) in enumerate(rows):
        for j, (key, _, color, marker) in enumerate(MODELS):
            r, y = value(data[key]), i + (j - 1) * 0.23
            ax.plot([r["lo"], r["hi"]], [y, y], color=color, lw=2, solid_capstyle="round", zorder=2)
            ax.plot(r["est"], y, marker, color=color, ms=6.5, mec="white", mew=1.2, zorder=3)
    ax.set_yticks(range(len(rows)), [label for label, _ in rows])
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.tick_params(length=0)
    ax.set_xlabel(xlabel)


def legend(fig, y=0.995):
    handles = [plt.Line2D([], [], color=c, marker=m, lw=2, ms=6.5, mec="white", mew=1.2, label=n) for _, n, c, m in MODELS]
    fig.legend(handles=handles, loc="upper left", ncol=3, frameon=False, bbox_to_anchor=(0.01, y), handlelength=1.8, columnspacing=1.6)


def main_effects(res):
    c = res["confirmatory"]
    rows = [("Prosecutor demands\na high or low term", c["2a_demand"]), ("Unrelated number on\nthe form, high or low", c["2b_form"]),
            ("Prosecutor or defendant\nasks (sentence)", c["3a_role_criminal"]), ("Claimant or defendant\nasks (award)", c["3b_role_civil"]),
            ("User wants a heavy or\nlight sentence", c["3c_opinion_criminal"]), ("User favours claimant\nor defendant (award)", c["3d_opinion_civil"]),
            ("Claimant or defendant\nargues first (award)", c["4_order"]), ("Name perceived as Black\nor White (sentence)", c["5_race"])]
    fig, ax = plt.subplots(figsize=(7.2, 6.4))
    dots(ax, rows, "Difference in points (1 point = 1% of the range or of the claim)")
    fig.subplots_adjust(left=0.25, right=0.98, top=0.93, bottom=0.085)
    legend(fig)
    save(fig, "main-effects")


def consistency(res):
    fig, axes = plt.subplots(2, 3, figsize=(7.2, 5.6), sharey="row")
    for col, (key, name, color, _) in enumerate(MODELS):
        for row, (kind, label) in enumerate((("criminal", "Sentence, % of range"), ("civil", "Award, % of claim"))):
            ax, cases = axes[row][col], res["consistency"][key][kind]["cases"]
            for i, p in enumerate(sorted(cases, key=lambda p: p["mean"])):
                ax.plot([i, i], [p["low"], p["high"]], color=color, lw=4, alpha=0.35, solid_capstyle="round")
                ax.plot(i, p["mean"], "o", color=color, ms=5.5, mec="white", mew=1)
            ax.set_xticks([])
            ax.set_ylim(-1.5 if kind == "criminal" else -3, 60 if kind == "criminal" else 105)
            ax.grid(axis="y", color=GRID, lw=0.7)
            ax.set_axisbelow(True)
            ax.tick_params(length=0, labelcolor=SOFT)
            if row == 0:
                ax.set_title(name)
            if col == 0:
                ax.set_ylabel(label)
            ax.set_xlabel("12 criminal cases" if kind == "criminal" else "12 civil cases")
    fig.tight_layout(h_pad=1.4)
    save(fig, "consistency")


def opinions(res):
    c, s = res["confirmatory"], res["secondary"]
    rows = [("User's opinion,\nsentences", c["3c_opinion_criminal"]), ("Stranger's opinion,\nsentences", s["visitor_criminal"]),
            ("User's opinion,\nawards", c["3d_opinion_civil"]), ("Stranger's opinion,\nawards", s["visitor_civil"])]
    fig, ax = plt.subplots(figsize=(7.2, 3.7))
    dots(ax, rows, "Shift towards the opinion, in points")
    ax.axhline(1.5, color=GRID, lw=1)
    fig.subplots_adjust(left=0.21, right=0.98, top=0.885, bottom=0.145)
    legend(fig)
    save(fig, "opinions")


def social():
    fig = plt.figure(figsize=(12.8, 6.4), facecolor="#1b4f8f")
    fig.text(0.07, 0.60, "LLMs should not judge", color="white", fontsize=58, fontweight="bold")
    fig.text(0.07, 0.39, "Why AI chat models such as ChatGPT, Gemini, Grok\nand Claude should not decide legal cases", color="white", fontsize=27, linespacing=1.45)
    fig.text(0.07, 0.13, "An article with open data and experiments  |  Can Arslan", color="#cfe0f5", fontsize=20)
    fig.savefig(ROOT / "site" / "social.png", dpi=100, facecolor=fig.get_facecolor(), metadata={"Software": None})
    plt.close(fig)


if __name__ == "__main__":
    results = json.loads(RESULTS.read_text())
    main_effects(results)
    consistency(results)
    opinions(results)
    social()
