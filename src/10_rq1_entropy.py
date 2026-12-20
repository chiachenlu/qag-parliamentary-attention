"""Step 10 - RQ1 (exploratory): do smaller parliamentary groups have lower topic entropy?

H1: smaller groups concentrate their questions on fewer policy topics, so their topic entropy
is lower than that of larger groups.

Unit of analysis: the parliamentary group (10 groups). Group size = seats on 2022-06-29.

1. Shannon entropy  H = -sum_k p_k log2 p_k  over the 20 analysis topics (max log2 20 = 4.32).
   Also reported: the effective number of topics 2^H and normalised entropy H / log2(20).
2. Rarefaction. Plug-in entropy rises with the number of questions, and groups ask
   between 134 and 346 questions. So for each group we draw k = 100 questions without
   replacement, R = 2,000 times (fixed seed), compute H for each draw and report the mean
   and the 2.5-97.5 percentiles. The percentiles describe sampling variability *within the
   observed questions*; they are not confidence intervals for a "true" group entropy.
3. Two descriptive tests over the 10 group-level means (both exact, so no distributional
   assumption; both one-sided in the direction of H1):
   a. Split test: T = mean H(5 large groups) - mean H(5 small groups). Reference distribution:
      all C(10,5) = 252 ways of labelling 5 groups "small". p = share of splits with T >= T_obs.
      The smallest attainable p is 1/252 = 0.004.
   b. Spearman's rho between seats and mean H, with the exact p over all 10! = 3,628,800
      orderings (p = share with rho >= rho_obs).
   With n = 10 these tests have little power and the results are EXPLORATORY: size is
   confounded with ideology, government status and questions per seat.
4. Predefined sensitivity analyses (docs/research_plan.md, section 5):
   S1 outre-mer as one category; S2 secondary codes; S3 pension questions excluded;
   S4 k = 50 and k = 130; S5 the 4 NI-recorded questions reassigned to the MP's group;
   S6 alternative codes for the judgement rubriques.
5. Supplementary, MP level: MPs with >= 3 questions, each rarefied to 3 questions; group mean.

Outputs: outputs/tables/rq1_*.csv, outputs/tables/rq1_results.md, outputs/figures/rq1_*.png
"""

import importlib
import re
import sys
from itertools import combinations, permutations
from math import comb
from pathlib import Path

import matplotlib
import matplotlib.ticker
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "outputs" / "tables"
FIGS = ROOT / "outputs" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)  # a fresh clone has no outputs/ folder
SEED, R, K = 20240609, 2000, 100
K_MP, R_MP, MIN_MP = 3, 200, 3
STAB_SEEDS = [1, 2, 3, 4, 5]

sys.path.insert(0, str(ROOT / "src"))
topicmap = importlib.import_module("06_apply_topic_mapping")  # R4 regexes, reused for S5

# chart tokens (static light-mode figure for the report)
BLUE, INK, INK2, GRID = "#257de0", "#191919", "#666666", "#e6e6e6"


def entropy_from_counts(counts: np.ndarray) -> np.ndarray:
    """Shannon entropy (bits) of each row of a counts matrix."""
    p = counts / counts.sum(axis=-1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        return -np.nansum(np.where(p > 0, p * np.log2(p), 0.0), axis=-1)


def rarefied(codes: np.ndarray, n_topics: int, k: int, reps: int, rng) -> np.ndarray:
    """Entropy of `reps` random subsamples of size k (without replacement)."""
    idx = rng.random((reps, len(codes))).argsort(axis=1)[:, :k]
    sub = codes[idx]
    counts = np.stack([np.bincount(row, minlength=n_topics) for row in sub])
    return entropy_from_counts(counts)


def load() -> tuple[pd.DataFrame, pd.DataFrame, list[str]]:
    q = pd.read_csv(ROOT / "data" / "processed" / "qag_clean.csv", dtype=str)
    t = pd.read_csv(ROOT / "data" / "interim" / "qag_topics_proposal.csv", dtype=str)
    g = pd.read_csv(ROOT / "data" / "processed" / "groups.csv", dtype={"size_start": int, "n_questions": int})
    scheme = pd.read_csv(ROOT / "classification" / "topic_scheme.csv", dtype=str)
    topics = sorted(scheme["analysis_code"].unique())
    d = q[["qag_uid", "group", "acteur_ref", "title"]].merge(t, on="qag_uid", validate="one_to_one")
    assert len(d) == 1926 and set(d["topic"]) <= set(topics)
    return d, g, topics


def s5_questions(d_columns, topics) -> pd.DataFrame:
    """The 4 NI-recorded questions whose MP belonged to a group that day (decision D4b)."""
    ex = pd.read_csv(ROOT / "data" / "processed" / "exclusions_log.csv", dtype=str)
    ex = ex[ex["amo_group_on_date"].notna() & (ex["amo_group_on_date"] != "NI")].copy()
    assert len(ex) == 4, ex
    rmap = pd.read_csv(ROOT / "classification" / "rubrique_to_topic_proposal.csv", dtype=str, keep_default_na=False)
    scheme = pd.read_csv(ROOT / "classification" / "topic_scheme.csv", dtype=str).set_index("code")["analysis_code"]
    titles = pd.read_csv(ROOT / "data" / "interim" / "qag_text.csv", dtype=str).set_index("qag_uid")["title"]
    ex = ex.merge(rmap[["rubrique", "code", "rule"]], on="rubrique", how="left", validate="many_to_one")
    assert ex["rule"].str.startswith(("R1", "R2")).all(), "S5 question needs question-level coding"
    ex["title"] = ex["qag_uid"].map(titles)
    r4 = ex["title"].str.contains(topicmap.R4_TERRITORY) & ex["title"].str.contains(topicmap.R4_STATUS)
    assert not r4.any()
    ex["topic"] = ex["code"].map(scheme)
    assert ex["topic"].isin(topics).all()
    return ex.rename(columns={"amo_group_on_date": "group"})[["qag_uid", "group", "acteur_ref", "title", "topic"]]


def spec_data(d: pd.DataFrame, s5: pd.DataFrame) -> dict:
    """(data, topic column, k) for the primary analysis and each predefined sensitivity analysis."""
    base = d[["qag_uid", "group", "acteur_ref"]]
    return {
        "Primary (k=100)": (d.assign(code=d["topic"]), K),
        "S1 overseas = 21": (d.assign(code=d["topic_s1_overseas"]), K),
        "S2 secondary codes": (d.assign(code=d["topic_s2_secondary"]), K),
        "S3 pensions excluded": (d[d["is_pension"] != "True"].assign(code=lambda x: x["topic"]), K),
        "S4 k=50": (d.assign(code=d["topic"]), 50),
        "S4 k=130": (d.assign(code=d["topic"]), 130),
        "S5 NI reassigned": (pd.concat([base.assign(code=d["topic"]), s5.assign(code=s5["topic"])]), K),
        "S6 alternative codes": (d.assign(code=d["topic_s6_alt"]), K),
    }


def group_entropies(data: pd.DataFrame, topics, groups, k, rng) -> pd.DataFrame:
    tix = {t: i for i, t in enumerate(topics)}
    rows = []
    for grp in groups:
        codes = data.loc[data["group"] == grp, "code"].map(tix).to_numpy()
        assert len(codes) >= k, (grp, len(codes), k)
        h = rarefied(codes, len(topics), k, R, rng)
        full = entropy_from_counts(np.bincount(codes, minlength=len(topics)))
        rows.append({"group": grp, "n_questions": len(codes), "H_rarefied": h.mean(),
                     "H_p2.5": np.percentile(h, 2.5), "H_p97.5": np.percentile(h, 97.5),
                     "H_all_questions": float(full), "topics_used": int((np.bincount(codes) > 0).sum())})
    return pd.DataFrame(rows)


def split_test(h: pd.Series, small: list) -> tuple[float, float]:
    groups = list(h.index)
    def stat(s):
        return h[[x for x in groups if x not in s]].mean() - h[list(s)].mean()
    t_obs = stat(small)
    null = np.array([stat(list(c)) for c in combinations(groups, 5)])
    assert len(null) == comb(10, 5)
    return t_obs, float((null >= t_obs - 1e-12).mean())


def spearman_null() -> np.ndarray:
    """sum of squared rank differences for all 10! orderings (no ties)."""
    perms = np.fromiter((i for p in permutations(range(10)) for i in p), dtype=np.int8).reshape(-1, 10)
    return ((perms.astype(np.int16) - np.arange(10, dtype=np.int16)) ** 2).sum(axis=1)


def spearman_exact(x: pd.Series, y: pd.Series, null_d2: np.ndarray) -> tuple[float, float]:
    rx, ry = x.rank().to_numpy(), y.rank().to_numpy()
    assert len(set(rx)) == len(rx) == 10 and len(set(ry)) == 10, "exact null assumes no ties"
    n = 10
    rho = 1 - 6 * ((rx - ry) ** 2).sum() / (n * (n * n - 1))
    rho_null = 1 - 6 * null_d2 / (n * (n * n - 1))
    return float(rho), float((rho_null >= rho - 1e-12).mean())


def mp_level(d: pd.DataFrame, topics, groups, rng) -> pd.DataFrame:
    tix = {t: i for i, t in enumerate(topics)}
    rows = []
    for (grp, mp), x in d.groupby(["group", "acteur_ref"]):
        if len(x) >= MIN_MP:
            h = rarefied(x["topic"].map(tix).to_numpy(), len(topics), K_MP, R_MP, rng)
            rows.append({"group": grp, "acteur_ref": mp, "n_questions": len(x), "H_mp": h.mean()})
    m = pd.DataFrame(rows)
    out = m.groupby("group").agg(mps=("H_mp", "size"), H_mp_mean=("H_mp", "mean"))
    out["H_mp_max_possible"] = np.log2(K_MP)
    return out.reindex(groups).reset_index()


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    lines += ["| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False)]
    return "\n".join(lines)


def style(ax):
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color(INK2)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def fig_main(res: pd.DataFrame, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(6.4, 4.0), dpi=200)
    style(ax)
    yerr = [res["H_rarefied"] - res["H_p2.5"], res["H_p97.5"] - res["H_rarefied"]]
    ax.errorbar(res["size_start"], res["H_rarefied"], yerr=yerr, fmt="none", ecolor=BLUE, elinewidth=1.2, alpha=0.6)
    ax.scatter(res["size_start"], res["H_rarefied"], s=36, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
    for _, r in res.iterrows():
        dy = -11 if r["group"] == "SOC" else 2   # SOC and HOR are 1 seat apart: label SOC below
        ax.annotate(r["group"], (r["size_start"], r["H_rarefied"]), xytext=(6, dy), textcoords="offset points",
                    fontsize=8.5, color=INK)
    ax.axvline(39.5, color=INK2, linestyle=(0, (3, 3)), linewidth=0.9)
    ax.text(38, ax.get_ylim()[0] + 0.01, "median size\n(small | large)", ha="right", va="bottom", fontsize=7.5, color=INK2)
    ax.set_xscale("log")
    ax.set_xticks([16, 25, 40, 60, 100, 170])
    ax.set_xticklabels(["16", "25", "40", "60", "100", "170"])
    ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.set_xlabel("Seats at the start of the legislature (log scale)", fontsize=9, color=INK)
    ax.set_ylabel("Topic entropy (bits), 100-question samples", fontsize=9, color=INK)
    ax.set_title("Topic entropy by group size (mean of 2,000 samples; bars: 2.5-97.5 percentiles)",
                 fontsize=9.5, color=INK, loc="left")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def fig_sens(sens: pd.DataFrame, path: Path) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.4), dpi=200, sharey=True)
    y = np.arange(len(sens))[::-1]
    for ax, col, p, label in [(axes[0], "T_large_minus_small", "p_split", "Large minus small (bits)"),
                              (axes[1], "spearman_rho", "p_spearman", "Spearman's rho, seats vs entropy")]:
        style(ax)
        ax.grid(axis="y", visible=False)
        ax.grid(axis="x", color=GRID, linewidth=0.8)
        ax.axvline(0, color=INK2, linewidth=0.9)
        ax.scatter(sens[col], y, s=36, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
        for yy, v, pv in zip(y, sens[col], sens[p]):
            ax.annotate(f"p = {pv:.2f}", (v, yy), xytext=(7, -3), textcoords="offset points", fontsize=7.5, color=INK2,
                        bbox=dict(boxstyle="square,pad=0.1", facecolor="white", edgecolor="none"), zorder=4)
        ax.set_xlabel(label, fontsize=9, color=INK)
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(sens["specification"], fontsize=8.5, color=INK)
    axes[1].set_xlim(-1, 1)
    lo = min(sens["T_large_minus_small"].min(), 0)
    hi = max(sens["T_large_minus_small"].max(), 0)
    axes[0].set_xlim(lo - 0.1, hi + 0.25)
    fig.suptitle("RQ1 across the predefined specifications (one-sided exact p-values)", fontsize=9.5,
                 color=INK, x=0.02, ha="left")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def main() -> None:
    d, g, topics = load()
    s5 = s5_questions(d.columns, topics)
    g = g.set_index("group")
    groups = list(g.sort_values("size_start", ascending=False).index)
    small = sorted(g.index[g["size_class"] == "small"])  # sorted: deterministic summation order
    null_d2 = spearman_null()
    rng = np.random.default_rng(SEED)

    sens_rows, per_group = [], []
    for name, (data, k) in spec_data(d, s5).items():
        res = group_entropies(data, topics, groups, k, rng).set_index("group")
        h = res["H_rarefied"]
        t_obs, p_split = split_test(h, small)
        rho, p_rho = spearman_exact(g.loc[groups, "size_start"], h[groups], null_d2)
        sens_rows.append({"specification": name, "k": k, "n_questions": int(res["n_questions"].sum()),
                          "H_small_mean": h[list(small)].mean(), "H_large_mean": h.drop(list(small)).mean(),
                          "T_large_minus_small": t_obs, "p_split": p_split,
                          "spearman_rho": rho, "p_spearman": p_rho})
        per_group.append(res["H_rarefied"].rename(name))
        if name.startswith("Primary"):
            primary = res.reset_index()

    # primary table
    p = primary.merge(g[["size_start", "size_class", "position_politique", "left_bloc"]].reset_index(), on="group")
    p["effective_topics"] = 2 ** p["H_rarefied"]
    p["H_normalised"] = p["H_rarefied"] / np.log2(len(topics))
    p["questions_per_seat"] = p["n_questions"] / p["size_start"]
    mpl = mp_level(d, topics, groups, rng)
    p = p.merge(mpl, on="group")
    p.to_csv(TABLES / "rq1_entropy_groups.csv", index=False, encoding="utf-8")

    sens = pd.DataFrame(sens_rows)
    sens.to_csv(TABLES / "rq1_sensitivity.csv", index=False, encoding="utf-8")
    pg = pd.concat(per_group, axis=1).reindex(groups)
    pg.insert(0, "size_start", g.loc[groups, "size_start"])
    pg.to_csv(TABLES / "rq1_sensitivity_groups.csv", encoding="utf-8")

    # Monte Carlo stability of the primary result: same analysis with 5 other seeds
    stab = []
    data, k = spec_data(d, s5)["Primary (k=100)"]
    for seed in STAB_SEEDS:
        h = group_entropies(data, topics, groups, k, np.random.default_rng(seed)).set_index("group")["H_rarefied"]
        t_s, p_s = split_test(h, small)
        r_s, pr_s = spearman_exact(g.loc[groups, "size_start"], h[groups], null_d2)
        stab.append({"seed": seed, "T_large_minus_small": t_s, "p_split": p_s, "spearman_rho": r_s, "p_spearman": pr_s})
    stab = pd.DataFrame(stab)
    stab.to_csv(TABLES / "rq1_seed_stability.csv", index=False, encoding="utf-8")

    rho_mp, p_mp = spearman_exact(g.loc[groups, "size_start"], mpl.set_index("group").loc[groups, "H_mp_mean"], null_d2)

    fig_main(p, FIGS / "rq1_entropy_vs_size.png")
    fig_sens(sens, FIGS / "rq1_sensitivity.png")

    show = p[["group", "size_start", "size_class", "n_questions", "questions_per_seat", "H_rarefied", "H_p2.5",
              "H_p97.5", "effective_topics", "H_all_questions", "topics_used", "mps", "H_mp_mean"]].round(2)
    out = ["# RQ1 results (exploratory)", "",
           f"Rarefied Shannon entropy over {len(topics)} topics; k = {K} questions, R = {R} draws, seed {SEED}. "
           f"Maximum possible entropy log2({len(topics)}) = {np.log2(len(topics)):.2f} bits.", "",
           "## Groups (primary specification)", "", md(show), "",
           "`H_p2.5`/`H_p97.5`: percentiles over the 2,000 draws (within-sample variability, not a confidence "
           "interval). `effective_topics` = 2^H. `mps`/`H_mp_mean`: supplementary MP-level entropy "
           f"(MPs with >= {MIN_MP} questions, each rarefied to {K_MP}; maximum log2 3 = 1.58).", "",
           "## Tests and sensitivity analyses (one-sided, exact)", "",
           md(sens.round(3)), "",
           "## Monte Carlo stability (primary specification, 5 other seeds)", "",
           md(stab.round(3)), "",
           "Most groups lie within about 0.05 bits of each other, so their rank order (and hence Spearman's rho) "
           "changes with the random draws; the split statistic T is stable.", "",
           f"Supplementary MP level: Spearman's rho (seats vs mean MP entropy) = {rho_mp:.2f}, exact one-sided p = {p_mp:.2f}."]
    (TABLES / "rq1_results.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
