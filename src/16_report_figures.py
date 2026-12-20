"""Step 16 - figures and one summary table for the policy report (report/policy_report.tex).

Reads only saved outputs and the cleaned data: no model is refitted and no permutation is rerun.
The only computation is deterministic: Jensen-Shannon distances between group topic distributions
and the statistic D for every one of the 210 four-group sets (the exact reference set of H2c),
for the four measures compared in the report. The values for the actual left bloc are checked
against the tables written by src/12 (CAP) and src/14 (LDA); the script stops if they differ.

Outputs:
  outputs/tables/report_h2c_measures.csv   left-left and left-other mean distances, D, exact p and
                                            rank for CAP, CAP without pensions (S3), LDA dominant
                                            topics and LDA topic probabilities
  outputs/figures/report/fig1_entropy_by_size.png
  outputs/figures/report/fig2_ownership_pairs.png
  outputs/figures/report/fig3_left_bloc_by_measure.png
The original figures in outputs/figures/ are not touched.
"""
import importlib
import sys
import textwrap
from itertools import combinations
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "outputs" / "tables"
FIGS = ROOT / "outputs" / "figures" / "report"
FIGS.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(ROOT / "src"))
rq2 = importlib.import_module("11_rq2_distribution")
h2c = importlib.import_module("12_rq2_distances")
lda = importlib.import_module("14_lda_robustness")

# reference light palette (validated default slots 1-2) and text inks
BLUE, ORANGE, GREY, LIGHT = "#257de0", "#f47230", "#9c9c9c", "#d9d9d9"
INK, INK2 = "#191919", "#666666"
SOURCE = ("Source: Assemblée nationale open data (QAG and AMO, 16th legislature), 1,926 questions by 10 groups; "
          "author's calculations")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2})


def style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="x", color="#eeeeee", linewidth=0.8)
    ax.set_axisbelow(True)


def titles(fig, title, subtitle, source):
    fig.text(0.01, 0.985, title, ha="left", va="top", fontsize=10, fontweight="bold", color=INK)
    fig.text(0.01, 0.925, "\n".join(textwrap.wrap(subtitle, 125)), ha="left", va="top", fontsize=7.5, color=INK2,
             linespacing=1.3)
    fig.text(0.01, 0.01, source, ha="left", va="bottom", fontsize=6.3, color=INK2)


# ---------------------------------------------------------------- H2c across measures
def all_sets(dist):
    """D for every four-group set, the left bloc's value, its exact p and rank."""
    null = np.array([h2c.d_stat(dist, c) for c in combinations(h2c.ORDER, 4)])
    obs, p, rank = h2c.exact_p(dist)
    li = [h2c.ORDER.index(g) for g in h2c.LEFT]
    rest = [i for i in range(len(h2c.ORDER)) if i not in li]
    ll = np.mean([dist[i, j] for i, j in combinations(li, 2)])
    lo = np.mean([dist[i, j] for i in li for j in rest])
    return null, {"mean_left_left": ll, "mean_left_other": lo, "D": obs, "p_exact": p, "rank_of_210": rank,
                  "mean_all_pairs": dist[np.triu_indices(len(h2c.ORDER), 1)].mean()}


def h2c_measures():
    d = rq2.load()
    sp = rq2.specs(d)
    out, nulls = [], {}
    for name, key in [("CAP, primary", "Primary"), ("CAP, pensions excluded (S3)", "S3 pensions excluded")]:
        null, row = all_sets(h2c.jsd_matrix(h2c.counts_by_group(sp[key])[0]))
        out.append({"measure": name, **row})
        nulls[name] = null
    dl, theta = lda.load()
    codes = [dl.loc[dl["group"] == g, "lda"].to_numpy() for g in h2c.ORDER]
    cnt = np.stack([np.bincount(c, minlength=lda.N_LDA) for c in codes])
    mt = np.stack([theta[(dl["group"] == g).to_numpy()].mean(0) for g in h2c.ORDER])
    for name, m in [("LDA, dominant topics", cnt), ("LDA, topic probabilities", mt)]:
        null, row = all_sets(h2c.jsd_matrix(m))
        out.append({"measure": name, **row})
        nulls[name] = null
    res = pd.DataFrame(out)

    # consistency with the saved results of src/12 and src/14
    saved = pd.read_csv(TABLES / "rq2_h2c.csv").set_index("specification")
    for name, key in [("CAP, primary", "Primary"), ("CAP, pensions excluded (S3)", "S3 pensions excluded")]:
        r = res.set_index("measure").loc[name]
        assert np.isclose(r["D"], saved.loc[key, "D"]) and np.isclose(r["p_exact"], saved.loc[key, "p_exact"])
        assert r["rank_of_210"] == saved.loc[key, "rank_of_left_bloc_among_210"]
    rob = pd.read_csv(TABLES / "lda_robustness.csv")
    for name, label in [("LDA, dominant topics", "LDA dominant"), ("LDA, topic probabilities", "LDA probabilities")]:
        est = rob[(rob["hypothesis"].str.startswith("H2c")) & (rob["measure"] == label)]["estimate"].iloc[0]
        r = res.set_index("measure").loc[name]
        assert f"D = {r['D']:.3f}" in est and f"rank {int(r['rank_of_210'])}/210" in est, (name, est)
    res.round(4).to_csv(TABLES / "report_h2c_measures.csv", index=False, encoding="utf-8")
    return res, nulls


def fig3(res, nulls):
    fig, ax = plt.subplots(figsize=(7.0, 3.1), dpi=220)
    fig.subplots_adjust(left=0.27, right=0.80, top=0.77, bottom=0.2)
    names = list(res["measure"])
    rng = np.random.default_rng(1)  # vertical jitter of the grey dots only (display)
    for y, name in enumerate(names):
        null = nulls[name]
        ax.scatter(null, y + rng.uniform(-0.18, 0.18, len(null)), s=6, color=LIGHT, linewidth=0, zorder=2)
        r = res.iloc[y]
        col = BLUE if name.startswith("CAP") else ORANGE
        ax.scatter([r["D"]], [y], s=46, color=col, edgecolor="white", linewidth=1.2, zorder=3)
        ax.annotate(f"rank {int(r['rank_of_210'])}/210, p = {r['p_exact']:.3f}", (1.0, y),
                    xycoords=("axes fraction", "data"), xytext=(6, 0), textcoords="offset points",
                    va="center", fontsize=7.2, color=INK)
    ax.axvline(0, color=INK2, linewidth=0.8)
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels(["CAP topics (primary)", "CAP, pension questions\nexcluded (S3)",
                        "LDA, dominant topic\n(exploratory)", "LDA, topic probabilities\n(exploratory)"])
    ax.invert_yaxis()
    ax.set_xlabel("D = mean left–other distance minus mean left–left distance (Jensen–Shannon)")
    style(ax)
    titles(fig, "The left bloc stands out only when attention is measured with LDA topics",
           "Coloured dot: the four left groups (LFI, SOC, ECOLO, GDR). Grey dots: D for each of the 210 possible "
           "sets of four groups (exact reference set).",
           SOURCE + " (src/12, src/14, src/16).")
    fig.savefig(FIGS / "fig3_left_bloc_by_measure.png", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- H1
def fig1():
    t = pd.read_csv(TABLES / "rq1_entropy_groups.csv")
    tests = pd.read_csv(TABLES / "rq1_sensitivity.csv").set_index("specification").loc["Primary (k=100)"]
    fig, ax = plt.subplots(figsize=(7.0, 3.0), dpi=220)
    fig.subplots_adjust(left=0.09, right=0.98, top=0.76, bottom=0.2)
    for r in t.itertuples():
        col = BLUE if r.size_class == "large" else ORANGE
        ax.plot([r.size_start, r.size_start], [r._4, r._5], color=col, linewidth=1.4, alpha=0.55, zorder=2)
        ax.scatter([r.size_start], [r.H_rarefied], s=40, color=col, edgecolor="white", linewidth=1.2, zorder=3)
        dx = {"HOR": -7, "SOC": 7}.get(r.group, 0)  # HOR (30 seats) and SOC (31) sit side by side
        ax.annotate(r.group, (r.size_start, r._5), xytext=(dx, 3), textcoords="offset points",
                    ha={-7: "right", 7: "left"}.get(dx, "center"), fontsize=7, color=INK)
    ax.axvline(39.5, color=INK2, linewidth=0.8, linestyle=(0, (3, 3)))
    ax.text(39.5, 3.43, " median size (39.5 seats)", fontsize=6.8, color=INK2, va="bottom")
    ax.set_xscale("log")
    ax.set_xticks([16, 25, 50, 100, 175])
    ax.set_xticklabels(["16", "25", "50", "100", "175"])
    ax.minorticks_off()
    ax.set_ylim(3.4, 4.2)
    ax.set_xlabel("Seats on 29 June 2022 (log scale)")
    ax.set_ylabel("Topic entropy (bits; max 4.32)")
    ax.scatter([], [], s=30, color=ORANGE, label="small groups (5)")
    ax.scatter([], [], s=30, color=BLUE, label="large groups (5)")
    ax.legend(frameon=False, fontsize=7, loc="lower right")
    style(ax)
    titles(fig, "Small groups spread their questions about as widely as large groups",
           f"Rarefied entropy over 20 CAP topics (samples of 100 questions, 2,000 draws; bars: 2.5–97.5% of draws). "
           f"Large minus small: T = {tests['T_large_minus_small']:.3f} bits, exact p = {tests['p_split']:.2f}.",
           SOURCE + " (src/10, src/16).")
    fig.savefig(FIGS / "fig1_entropy_by_size.png", facecolor="white")
    plt.close(fig)


# ---------------------------------------------------------------- H2b
def fig2():
    p = pd.read_csv(TABLES / "rq2_h2b_pairs.csv")
    p["label"] = p["group"] + " – " + p["topic_label"] + "  (" + p["evidence_grade"] + ")"
    fig, ax = plt.subplots(figsize=(7.0, 3.5), dpi=220)
    fig.subplots_adjust(left=0.36, right=0.80, top=0.80, bottom=0.17)
    y = np.arange(len(p))
    for i, r in p.iterrows():
        col = BLUE if r["holm_significant"] else GREY
        ax.plot([0, r["diff_pp"]], [i, i], color=col, linewidth=1.6, alpha=0.6, zorder=2)
        ax.scatter([r["diff_pp"]], [i], s=40, color=col, edgecolor="white", linewidth=1.2, zorder=3)
        ax.annotate(f"Holm p = {r['p_holm']:.3f}" if r["p_holm"] < 0.995 else "Holm p = 1.0", (1.0, i),
                    xycoords=("axes fraction", "data"), xytext=(6, 0), textcoords="offset points",
                    va="center", fontsize=7, color=INK if r["holm_significant"] else INK2,
                    fontweight="bold" if r["holm_significant"] else "normal")
    ax.axvline(0, color=INK2, linewidth=0.8)
    ax.set_yticks(y)
    ax.set_yticklabels(p["label"])
    ax.invert_yaxis()
    ax.set_xlabel("Group's share of its questions minus share in all questions (percentage points)")
    ax.scatter([], [], s=30, color=BLUE, label="significant after Holm (4)")
    ax.scatter([], [], s=30, color=GREY, label="not significant (7)")
    ax.legend(frameon=False, fontsize=7, loc="lower right")
    style(ax)
    titles(fig, "Four of the eleven expected owner–issue pairs show clear extra emphasis",
           "Pre-specified pairs with their prior-evidence grade; within-week permutation test (B = 10,000), "
           "one-sided, Holm-corrected over 11 pairs.",
           SOURCE + " (src/11, src/16).")
    fig.savefig(FIGS / "fig2_ownership_pairs.png", facecolor="white")
    plt.close(fig)


def main() -> None:
    res, nulls = h2c_measures()
    print(res.round(4).to_string(index=False))
    fig1()
    fig2()
    fig3(res, nulls)
    print("figures written to", FIGS.relative_to(ROOT))


if __name__ == "__main__":
    main()
