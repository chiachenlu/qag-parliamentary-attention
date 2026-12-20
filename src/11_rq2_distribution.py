"""Step 11 - RQ2: do topic distributions differ across groups (H2a), and do groups emphasise
the issues they own (H2b)?

Table: 10 groups x 20 analysis topics (1,926 questions).

H2a  Pearson chi-square of independence.
     p-values: (i) PRIMARY: within-week permutation; (ii) unrestricted permutation; (iii) asymptotic.
     Within-week permutation: group labels are shuffled among the questions of the same ISO week
     (week of date_jo). Each group keeps its number of questions per week, and each week keeps its
     topic mix (shared news), so the reference distribution respects the weekly agenda and needs no
     large-sample approximation for the sparse table. B = 10,000, p = (1 + #{X* >= X}) / (1 + B).
     Effect size: Cramer's V = sqrt(chi2 / (N * min(G-1, T-1))). Because V is inflated in sparse
     tables, we also report its mean under the within-week null (the V expected with no association).

H2b  11 owner-topic pairs fixed before any result (classification/issue_ownership_proposal.md).
     Expected count E = n_g * n_t / N: what group g would ask on topic t if it followed the POOLED,
     question-weighted corpus distribution (which includes g itself) - not an unweighted group average.
     Adjusted standardised residual r = (O - E) / sqrt(E (1 - n_g/N)(1 - n_t/N))  (Haberman 1973).
     Inference per pair: one-sided within-week permutation p for O_gt (margins are fixed under the
     permutation, so O_gt and r give the same p); Holm correction across the 11 pairs (alpha 0.05).
     Substantive size: the group's share minus the pooled share (percentage points) and their ratio.

Sensitivity analyses (predefined): S1 outre-mer = 21; S2 secondary codes; S3 pension questions
excluded; S5 the 4 NI-recorded questions reassigned; S6 alternative codes for judgement rubriques.
Topic-12 diagnostic (announced before RQ2 was run): questions from the four rubriques moved into
topic 12 by the codebook review (femmes, élus, enfants, famille) are dropped.

Outputs: outputs/tables/rq2_*.csv, rq2_h2ab_results.md; outputs/figures/rq2_residual_heatmap.png,
         outputs/figures/rq2_ownership_pairs.png
"""

import importlib
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
from scipy.stats import chi2 as chi2_dist
from scipy.stats import norm

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "outputs" / "tables"
FIGS = ROOT / "outputs" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)  # a fresh clone has no outputs/ folder
SEED, B = 20240609, 10_000
sys.path.insert(0, str(ROOT / "src"))
rq1 = importlib.import_module("10_rq1_entropy")

TOPIC_ORDER = ["1A", "1B", "2", "3", "4", "5", "6", "7", "8", "9", "10", "12", "13", "14", "15", "17", "19", "20",
               "21", "23"]
SHORT = {"1A": "Economy", "1B": "Public finances", "2": "Civil rights", "3": "Health", "4": "Agriculture",
         "5": "Labour", "6": "Education", "7": "Environment", "8": "Energy", "9": "Immigration", "10": "Transport",
         "12": "Law & crime", "13": "Social welfare", "14": "Housing", "15": "Business", "17": "Technology",
         "19": "Intl. & EU", "20": "Gov. operations", "21": "Territorial status", "23": "Culture & media"}
# rough left-to-right order with government groups together: used for tables and figures only
GROUP_ORDER = ["LFI", "GDR", "ECOLO", "SOC", "LIOT", "RE", "DEM", "HOR", "LR", "RN"]
# fixed before any group x topic result (decision O1 / O3)
PAIRS = [("RN", "9", "strong"), ("RN", "12", "strong"), ("ECOLO", "7", "strong"),
         ("LFI", "13", "moderate"), ("GDR", "13", "moderate"), ("LR", "1B", "moderate"),
         ("SOC", "13", "weak to moderate"),
         ("LFI", "5", "weak"), ("GDR", "5", "weak"), ("SOC", "5", "weak"), ("LR", "12", "weak")]
T12_MOVED = ["femmes", "élus", "enfants", "famille"]

BLUE, RED, MID, INK, INK2, GRID, GREY = "#257de0", "#ec4647", "#efefef", "#191919", "#666666", "#e6e6e6", "#9c9c9c"


def load() -> pd.DataFrame:
    q = pd.read_csv(ROOT / "data" / "processed" / "qag_clean.csv", dtype=str)
    t = pd.read_csv(ROOT / "data" / "interim" / "qag_topics_proposal.csv", dtype=str)
    d = q[["qag_uid", "group", "acteur_ref", "date_jo"]].merge(t, on="qag_uid", validate="one_to_one")
    assert len(d) == 1926
    return d


def s5_rows(d: pd.DataFrame) -> pd.DataFrame:
    s5 = rq1.s5_questions(d.columns, TOPIC_ORDER)
    ex = pd.read_csv(ROOT / "data" / "processed" / "exclusions_log.csv", dtype=str)[["qag_uid", "date_jo", "rubrique"]]
    return s5.merge(ex, on="qag_uid", validate="one_to_one")


def specs(d: pd.DataFrame) -> dict:
    """name -> DataFrame with columns group, code, date_jo (one row per question)."""
    keep = ["qag_uid", "group", "date_jo", "rubrique", "acteur_ref"]
    s5 = s5_rows(d)
    return {
        "Primary": d[keep].assign(code=d["topic"]),
        "S1 overseas = 21": d[keep].assign(code=d["topic_s1_overseas"]),
        "S2 secondary codes": d[keep].assign(code=d["topic_s2_secondary"]),
        "S3 pensions excluded": d.loc[d["is_pension"] != "True", keep].assign(code=lambda x: d["topic"]),
        "S5 NI reassigned": pd.concat([d[keep].assign(code=d["topic"]), s5[keep].assign(code=s5["topic"])]),
        "S6 alternative codes": d[keep].assign(code=d["topic_s6_alt"]),
        "T12 diagnostic (4 rubriques dropped)": d.loc[~d["rubrique"].isin(T12_MOVED), keep].assign(
            code=lambda x: d["topic"]),
    }


def encode(x: pd.DataFrame):
    gi = x["group"].map({g: i for i, g in enumerate(GROUP_ORDER)}).to_numpy()
    ti = x["code"].map({t: i for i, t in enumerate(TOPIC_ORDER)}).to_numpy()
    assert not (np.isnan(gi.astype(float)).any() or np.isnan(ti.astype(float)).any())
    iso = pd.to_datetime(x["date_jo"]).dt.isocalendar()
    week = (iso["year"] * 100 + iso["week"]).to_numpy()
    return gi.astype(int), ti.astype(int), week


def crosstab(gi, ti) -> np.ndarray:
    G, T = len(GROUP_ORDER), len(TOPIC_ORDER)
    return np.bincount(gi * T + ti, minlength=G * T).reshape(G, T)


def expected(o: np.ndarray) -> np.ndarray:
    return np.outer(o.sum(1), o.sum(0)) / o.sum()


def chi2_stat(o, e) -> float:
    m = e > 0
    return float((((o - e) ** 2)[m] / e[m]).sum())


def adj_resid(o, e) -> np.ndarray:
    n = o.sum()
    rs, cs = o.sum(1, keepdims=True) / n, o.sum(0, keepdims=True) / n
    with np.errstate(invalid="ignore", divide="ignore"):
        return (o - e) / np.sqrt(e * (1 - rs) * (1 - cs))


def permute(gi, ti, week, rng, within_week: bool, pair_idx):
    """Return (chi2 null, pair counts null[B, n_pairs])."""
    o = crosstab(gi, ti)
    e = expected(o)
    base = np.argsort(week, kind="stable")
    chis = np.empty(B)
    pc = np.empty((B, len(pair_idx)), dtype=int)
    for b in range(B):
        if within_week:
            order = np.lexsort((rng.random(len(gi)), week))
            gp = np.empty_like(gi)
            gp[base] = gi[order]
        else:
            gp = rng.permutation(gi)
        ob = crosstab(gp, ti)
        chis[b] = chi2_stat(ob, e)
        pc[b] = [ob[g, t] for g, t in pair_idx]
    return chis, pc


def holm(p: np.ndarray) -> np.ndarray:
    m = len(p)
    order = np.argsort(p)
    adj = np.empty(m)
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * p[i]))
        adj[i] = running
    return adj


def analyse(x: pd.DataFrame, rng, unrestricted: bool):
    gi, ti, week = encode(x)
    o = crosstab(gi, ti)
    e = expected(o)
    n = o.sum()
    x2 = chi2_stat(o, e)
    df = (o.shape[0] - 1) * (o.shape[1] - 1)
    q = min(o.shape) - 1
    pair_idx = [(GROUP_ORDER.index(g), TOPIC_ORDER.index(t)) for g, t, _ in PAIRS]
    chis_w, pc_w = permute(gi, ti, week, rng, True, pair_idx)
    h2a = {"n": int(n), "chi2": x2, "df": df, "p_asymptotic": float(chi2_dist.sf(x2, df)),
           "p_perm_week": float((1 + (chis_w >= x2 - 1e-9).sum()) / (1 + B)),
           "cramers_v": np.sqrt(x2 / (n * q)), "cramers_v_null_mean": float(np.sqrt(chis_w / (n * q)).mean()),
           "share_cells_E_lt5": float((e < 5).mean())}
    if unrestricted:
        chis_u, pc_u = permute(gi, ti, week, rng, False, pair_idx)
        h2a["p_perm_unrestricted"] = float((1 + (chis_u >= x2 - 1e-9).sum()) / (1 + B))
    r = adj_resid(o, e)
    rows = []
    for j, ((g, t, grade), (gx, tx)) in enumerate(zip(PAIRS, pair_idx)):
        obs = o[gx, tx]
        row = {"group": g, "topic": t, "topic_label": SHORT[t], "evidence_grade": grade, "O": int(obs),
               "E": e[gx, tx], "n_group": int(o[gx].sum()), "share_group": obs / o[gx].sum(),
               "share_pooled": o[:, tx].sum() / n, "adj_residual": r[gx, tx],
               "p_asymptotic": float(norm.sf(r[gx, tx])),
               "p_perm_week": float((1 + (pc_w[:, j] >= obs).sum()) / (1 + B))}
        if unrestricted:
            row["p_perm_unrestricted"] = float((1 + (pc_u[:, j] >= obs).sum()) / (1 + B))
        rows.append(row)
    pairs = pd.DataFrame(rows)
    pairs["diff_pp"] = 100 * (pairs["share_group"] - pairs["share_pooled"])
    pairs["ratio"] = pairs["share_group"] / pairs["share_pooled"]
    pairs["p_holm"] = holm(pairs["p_perm_week"].to_numpy())
    pairs["holm_significant"] = pairs["p_holm"] < 0.05
    return h2a, pairs, o, e, r


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    lines += ["| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False)]
    return "\n".join(lines)


def fig_heatmap(r: np.ndarray, o: np.ndarray, path: Path) -> None:
    cmap = LinearSegmentedColormap.from_list("div", [BLUE, MID, RED])
    lim = 6.0
    fig, ax = plt.subplots(figsize=(8.6, 4.4), dpi=200)
    im = ax.imshow(np.clip(r, -lim, lim), cmap=cmap, norm=TwoSlopeNorm(0, -lim, lim), aspect="auto")
    G, T = r.shape
    ax.set_xticks(range(T))
    ax.set_xticklabels([f"{SHORT[t]}" for t in TOPIC_ORDER], rotation=50, ha="right", fontsize=7.5, color=INK)
    ax.set_yticks(range(G))
    ax.set_yticklabels(GROUP_ORDER, fontsize=8.5, color=INK)
    ax.set_xticks(np.arange(-.5, T), minor=True)
    ax.set_yticks(np.arange(-.5, G), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="both", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    for gx in range(G):
        for tx in range(T):
            if abs(r[gx, tx]) >= 3:
                ax.text(tx, gx, f"{r[gx, tx]:.0f}", ha="center", va="center", fontsize=6.5,
                        color="white" if abs(r[gx, tx]) >= 4.5 else INK)
    for g, t, _ in PAIRS:
        gx, tx = GROUP_ORDER.index(g), TOPIC_ORDER.index(t)
        # zorder above the white cell grid (zorder 1.5), which otherwise hides the boxes
        ax.add_patch(plt.Rectangle((tx - .5, gx - .5), 1, 1, fill=False, edgecolor=INK, linewidth=1.4, zorder=3))
    cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.01)
    cb.set_label("Adjusted residual (clipped at ±6)", fontsize=7.5, color=INK2)
    cb.ax.tick_params(labelsize=7, colors=INK2)
    cb.outline.set_visible(False)
    ax.set_title("Over- (red) and under-representation (blue) of topics by group; boxes = 11 ownership pairs; "
                 "numbers where |r| ≥ 3", fontsize=8.5, color=INK, loc="left")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def fig_pairs(prim: pd.DataFrame, sens: pd.DataFrame, path: Path) -> None:
    labels = [f"{g} – {SHORT[t]}  ({gr})" for g, t, gr in PAIRS]
    y = np.arange(len(PAIRS))[::-1]
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.9), dpi=200, sharey=True)
    for ax, col, xl in [(axes[0], "diff_pp", "Group share minus pooled share (percentage points)"),
                        (axes[1], "adj_residual", "Adjusted residual")]:
        for s in ["top", "right"]:
            ax.spines[s].set_visible(False)
        for s in ["left", "bottom"]:
            ax.spines[s].set_color(INK2)
        ax.tick_params(colors=INK2, labelsize=8)
        ax.grid(axis="x", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        ax.axvline(0, color=INK2, linewidth=0.9)
        first = True
        for name, s in sens.groupby("specification"):
            s = s.set_index(["group", "topic"]).loc[[(g, t) for g, t, _ in PAIRS]]
            ax.scatter(s[col], y, s=14, color=GREY, zorder=2, label="Sensitivity specifications" if first else None)
            first = False
        ax.scatter(prim[col], y, s=40, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3, label="Primary")
        ax.set_xlabel(xl, fontsize=8.5, color=INK)
    axes[1].axvline(1.96, color=INK2, linewidth=0.8, linestyle=(0, (3, 3)))
    axes[0].set_yticks(y)
    axes[0].set_yticklabels(labels, fontsize=7.8, color=INK)
    lo, hi = axes[1].get_xlim()
    xcol = hi + 0.6                       # p-values in a fixed column right of all markers
    axes[1].set_xlim(lo, hi + 6.5)
    axes[1].set_xticks([t for t in axes[1].get_xticks() if lo <= t <= hi])
    axes[1].text(xcol, y[0] + 0.75, "p (perm.)   p (Holm)", fontsize=7, color=INK2, va="bottom")
    for yy, (_, row) in zip(y, prim.iterrows()):
        pw = "< 0.001" if row["p_perm_week"] < 0.001 else f"{row['p_perm_week']:.3f}"
        ph = "< 0.01" if row["p_holm"] < 0.01 else f"{row['p_holm']:.2f}"
        axes[1].text(xcol, yy, f"{pw:>7}      {ph}", fontsize=7, va="center",
                     color=INK if row["holm_significant"] else INK2,
                     fontweight="bold" if row["holm_significant"] else "normal")
    axes[0].legend(fontsize=7.5, frameon=False, loc="lower right")
    fig.suptitle("H2b: the 11 predefined ownership pairs (one-sided within-week permutation p, primary coding)",
                 fontsize=9, color=INK, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def main() -> None:
    d = load()
    rng = np.random.default_rng(SEED)
    h2a_rows, sens_pairs = [], []
    for name, x in specs(d).items():
        h2a, pairs, o, e, r = analyse(x, rng, unrestricted=(name == "Primary"))
        h2a_rows.append({"specification": name, **h2a})
        sens_pairs.append(pairs.assign(specification=name))
        if name == "Primary":
            prim, o_p, e_p, r_p, x_p = pairs, o, e, r, x

    h2a = pd.DataFrame(h2a_rows)
    sens = pd.concat(sens_pairs, ignore_index=True)
    h2a.to_csv(TABLES / "rq2_h2a.csv", index=False, encoding="utf-8")
    prim.to_csv(TABLES / "rq2_h2b_pairs.csv", index=False, encoding="utf-8")
    sens.to_csv(TABLES / "rq2_h2b_sensitivity.csv", index=False, encoding="utf-8")

    cols = [f"{t} {SHORT[t]}" for t in TOPIC_ORDER]
    pd.DataFrame(o_p, index=GROUP_ORDER, columns=cols).to_csv(TABLES / "rq2_group_topic_counts.csv", encoding="utf-8")
    pd.DataFrame(100 * o_p / o_p.sum(1, keepdims=True), index=GROUP_ORDER, columns=cols).round(1).to_csv(
        TABLES / "rq2_group_topic_shares_pct.csv", encoding="utf-8")
    pd.DataFrame(r_p, index=GROUP_ORDER, columns=cols).round(2).to_csv(
        TABLES / "rq2_adjusted_residuals.csv", encoding="utf-8")

    # composition of topic 12 for the two pairs most exposed to the classification of topic 12
    t12 = x_p[x_p["code"] == "12"]
    comp = (t12.assign(grp=t12["group"].where(t12["group"].isin(["RN", "LR"]), "other groups"))
            .groupby(["rubrique", "grp"]).size().unstack(fill_value=0))
    comp["all"] = comp.sum(axis=1)
    comp = comp.sort_values("all", ascending=False)
    comp.to_csv(TABLES / "rq2_topic12_composition.csv", encoding="utf-8")

    fig_heatmap(r_p, o_p, FIGS / "rq2_residual_heatmap.png")
    fig_pairs(prim, sens[sens["specification"] != "Primary"], FIGS / "rq2_ownership_pairs.png")

    show = prim[["group", "topic_label", "evidence_grade", "O", "E", "share_group", "share_pooled", "diff_pp",
                 "ratio", "adj_residual", "p_asymptotic", "p_perm_unrestricted", "p_perm_week", "p_holm",
                 "holm_significant"]].copy()
    show[["share_group", "share_pooled"]] *= 100
    wide = sens.pivot_table(index=["group", "topic"], columns="specification", values="p_holm", sort=False)
    wide_r = sens.pivot_table(index=["group", "topic"], columns="specification", values="adj_residual", sort=False)
    out = ["# RQ2 results: H2a and H2b", "",
           f"Within-week permutation (71 ISO weeks), B = {B}, seed {SEED}. One-sided p for H2b; Holm across 11 pairs.", "",
           "## H2a: chi-square test of independence (10 groups x 20 topics)", "", md(h2a.round(4)), "",
           "## H2b: the 11 predefined ownership pairs (primary coding)", "",
           "`share_*` in %; `diff_pp` = group share minus pooled share; `ratio` = group share / pooled share.", "",
           md(show.round(3)), "",
           "## H2b sensitivity: Holm-adjusted p by specification", "", md(wide.round(3).reset_index()), "",
           "## H2b sensitivity: adjusted residual by specification", "", md(wide_r.round(2).reset_index()), "",
           "## Composition of topic 12 by rubrique (primary coding)", "", md(comp.reset_index())]
    (TABLES / "rq2_h2ab_results.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
