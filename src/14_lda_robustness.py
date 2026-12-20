"""Step 14 - Robustness of the main findings to an alternative measure of attention: the
supplementary 15-topic LDA model (src/13). The CAP-based analysis stays the PRIMARY
specification; nothing here changes the hypotheses, the classification or the primary results.

Two LDA measures:
  - dominant: each question assigned its most probable LDA topic (counts, as for CAP);
  - probability: each question contributes its full document-topic distribution theta
    (a group's attention = mean theta of its questions). Used where the statistic allows it:
    entropy (H1) and Jensen-Shannon distance (H2c). Not for chi-square (H2a) or residuals (H2b),
    which need counts.

H1   same procedure as src/10: k = 100 questions, R = 2,000 draws, seed 20240609; exact split
     test over 252 splits and exact Spearman's rho (one-sided). Raw entropy and normalised entropy
     H / log2(number of topics): log2(15) for LDA, log2(20) for CAP. Probability version: entropy
     of the mean theta of each draw of 100 questions (averaging probabilities smooths the
     distribution, so its level is higher than with dominant topics; compare within a measure).
H2a  10 groups x 15 dominant LDA topics: chi-square, within-ISO-week permutation (B = 10,000),
     Cramer's V and its mean under the within-week null.
H2b  EXPLORATORY: only owner-topic pairs with a clear CAP-LDA correspondence, defined before any
     group-level LDA result (classification/lda_cap_correspondence.csv: an LDA topic labelled
     with the same domain that has >= 50% of its dominant questions in the CAP topic). Six pairs:
     RN-immigration, RN-policing/justice, LR-policing/justice, LFI/GDR/SOC-pension reform.
     Within-week permutation p (one-sided) and Holm across these 6.
H2c  JS distance; D = mean left-other - mean left-left; exact p over 210 four-group sets;
     dominant counts, equal samples (k = 130, 500 draws), and mean theta.

Outputs: outputs/tables/lda_robustness*.csv, lda_robustness.md; outputs/figures/lda_robustness_entropy.png
"""

import importlib
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd
from scipy.stats import chi2 as chi2_dist

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "outputs" / "tables"
FIGS = ROOT / "outputs" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)  # a fresh clone has no outputs/ folder
sys.path.insert(0, str(ROOT / "src"))
rq1 = importlib.import_module("10_rq1_entropy")
rq2 = importlib.import_module("11_rq2_distribution")
h2c = importlib.import_module("12_rq2_distances")

SEED, R, K, B = 20240609, 2000, 100, 10_000
N_LDA = 15
GROUPS = rq2.GROUP_ORDER
PAIRS = [("RN", 15, "9"), ("RN", 9, "12"), ("LR", 9, "12"), ("LFI", 14, "13"), ("GDR", 14, "13"), ("SOC", 14, "13")]
SERIES = {"CAP (20 topics)": "#257de0", "LDA dominant (15)": "#f47230", "LDA probabilities (15)": "#00b894"}
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"


def load():
    q = pd.read_csv(ROOT / "data" / "processed" / "qag_clean.csv", dtype=str)[["qag_uid", "group", "date_jo"]]
    th = pd.read_csv(ROOT / "outputs" / "lda" / "doc_topic_selected.csv")
    d = q.merge(th, on="qag_uid", validate="one_to_one")
    assert len(d) == 1926
    theta = d[[f"T{i}" for i in range(1, N_LDA + 1)]].to_numpy()
    d["lda"] = theta.argmax(1)          # 0-based dominant topic
    corr = pd.read_csv(ROOT / "classification" / "lda_cap_correspondence.csv", dtype=str)
    clear = corr[corr["correspondence"].str.startswith("clear")]
    assert {(int(r.lda_topic), r.cap_topic) for r in clear.itertuples()} == {(t, c) for _, t, c in PAIRS}
    return d, theta


def week_index(dates: pd.Series) -> np.ndarray:
    iso = pd.to_datetime(dates).dt.isocalendar()
    return (iso["year"] * 100 + iso["week"]).to_numpy()


def entropy_tables(d, theta, rng):
    """Rarefied entropy per group: dominant topics and mean-theta version."""
    rows = []
    for g in GROUPS:
        m = (d["group"] == g).to_numpy()
        codes, th = d.loc[m, "lda"].to_numpy(), theta[m]
        h_dom = rq1.rarefied(codes, N_LDA, K, R, rng)
        idx = rng.random((R, len(codes))).argsort(axis=1)[:, :K]
        h_prob = rq1.entropy_from_counts(th[idx].mean(axis=1))
        rows.append({"group": g, "n": int(m.sum()), "H_dom": h_dom.mean(), "H_dom_p2.5": np.percentile(h_dom, 2.5),
                     "H_dom_p97.5": np.percentile(h_dom, 97.5), "H_prob": h_prob.mean(),
                     "H_prob_p2.5": np.percentile(h_prob, 2.5), "H_prob_p97.5": np.percentile(h_prob, 97.5)})
    t = pd.DataFrame(rows).set_index("group")
    t["Hn_dom"] = t["H_dom"] / np.log2(N_LDA)
    t["Hn_prob"] = t["H_prob"] / np.log2(N_LDA)
    return t


def h1_tests(h: pd.Series, size: pd.Series, small, null_d2):
    t, p = rq1.split_test(h, small)
    rho, pr = rq1.spearman_exact(size[GROUPS], h[GROUPS], null_d2)
    return t, p, rho, pr


def crosstab(gi, ti, T):
    return np.bincount(gi * T + ti, minlength=len(GROUPS) * T).reshape(len(GROUPS), T)


def h2ab(d, rng):
    gi = d["group"].map({g: i for i, g in enumerate(GROUPS)}).to_numpy()
    ti = d["lda"].to_numpy()
    week = week_index(d["date_jo"])
    o = crosstab(gi, ti, N_LDA)
    e = rq2.expected(o)
    n = o.sum()
    x2 = rq2.chi2_stat(o, e)
    df = (len(GROUPS) - 1) * (N_LDA - 1)
    q = min(o.shape) - 1
    pidx = [(GROUPS.index(g), t - 1) for g, t, _ in PAIRS]
    base = np.argsort(week, kind="stable")
    chis, pc = np.empty(B), np.empty((B, len(PAIRS)), dtype=int)
    for b in range(B):
        order = np.lexsort((rng.random(len(gi)), week))
        gp = np.empty_like(gi)
        gp[base] = gi[order]
        ob = crosstab(gp, ti, N_LDA)
        chis[b] = rq2.chi2_stat(ob, e)
        pc[b] = [ob[i, j] for i, j in pidx]
    h2a = {"chi2": x2, "df": df, "p_asymptotic": float(chi2_dist.sf(x2, df)),
           "p_perm_week": float((1 + (chis >= x2 - 1e-9).sum()) / (1 + B)), "cramers_v": np.sqrt(x2 / (n * q)),
           "cramers_v_null_mean": float(np.sqrt(chis / (n * q)).mean()), "share_cells_E_lt5": float((e < 5).mean())}
    r = rq2.adj_resid(o, e)
    rows = []
    for j, ((g, t, cap), (i, k)) in enumerate(zip(PAIRS, pidx)):
        rows.append({"group": g, "lda_topic": t, "cap_topic": cap, "O": int(o[i, k]), "E": e[i, k],
                     "diff_pp": 100 * (o[i, k] / o[i].sum() - o[:, k].sum() / n), "adj_residual": r[i, k],
                     "p_perm_week": float((1 + (pc[:, j] >= o[i, k]).sum()) / (1 + B))})
    pairs = pd.DataFrame(rows)
    pairs["p_holm_6"] = rq2.holm(pairs["p_perm_week"].to_numpy())
    return h2a, pairs


def h2c_all(d, theta, rng):
    order = h2c.ORDER
    codes = [d.loc[d["group"] == g, "lda"].to_numpy() for g in order]
    cnt = np.stack([np.bincount(c, minlength=N_LDA) for c in codes])
    out = {}
    out["dominant"] = h2c.exact_p(h2c.jsd_matrix(cnt))
    acc = np.zeros((len(order), len(order)))
    for _ in range(h2c.R_RARE):
        c = np.stack([np.bincount(rng.choice(x, h2c.K_RARE, replace=False), minlength=N_LDA) for x in codes])
        acc += h2c.jsd_matrix(c)
    out["dominant, equal samples (k=130)"] = h2c.exact_p(acc / h2c.R_RARE)
    mean_theta = np.stack([theta[(d["group"] == g).to_numpy()].mean(0) for g in order])
    out["probabilities"] = h2c.exact_p(h2c.jsd_matrix(mean_theta))
    labels = pd.read_csv(ROOT / "classification" / "lda_topic_labels.csv").set_index("lda_topic")["label"]
    cols = [f"T{i} {labels[i]}" for i in range(1, N_LDA + 1)]
    pd.DataFrame(100 * cnt / cnt.sum(1, keepdims=True), index=order, columns=cols).round(1).to_csv(
        TABLES / "lda_robustness_group_topic_shares_pct.csv", encoding="utf-8")
    pd.DataFrame(h2c.jsd_matrix(cnt), index=order, columns=order).round(3).to_csv(
        TABLES / "lda_robustness_jsd_matrix.csv", encoding="utf-8")
    return out


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    lines += ["| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False)]
    return "\n".join(lines)


def fig_entropy(tab: pd.DataFrame, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(6.4, 3.6), dpi=200)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color(INK2)
    ax.tick_params(colors=INK2, labelsize=8)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    order = tab.sort_values("size_start").index.tolist()   # smallest group at the bottom
    y = np.arange(len(order))
    for off, (name, col) in zip([-0.22, 0, 0.22], [("CAP (20 topics)", "Hn_cap"), ("LDA dominant (15)", "Hn_dom"),
                                                    ("LDA probabilities (15)", "Hn_prob")]):
        ax.scatter(tab.loc[order, col], y + off, s=30, color=SERIES[name], edgecolor="white", linewidth=1.2,
                   label=name, zorder=3)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{g} ({tab.loc[g, 'size_start']})" for g in order], fontsize=8, color=INK)
    ax.axhline(4.5, color=INK2, linestyle=(0, (3, 3)), linewidth=0.8)
    ax.text(ax.get_xlim()[0], 4.55, " large groups above, small below", fontsize=7, color=INK2, va="bottom")
    ax.set_xlabel("Normalised entropy H / log2(number of topics), 100-question samples", fontsize=8.5, color=INK)
    ax.legend(fontsize=7.5, frameon=False, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=3)
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def main() -> None:
    d, theta = load()
    g = pd.read_csv(ROOT / "data" / "processed" / "groups.csv").set_index("group")
    small = sorted(g.index[g["size_class"] == "small"])
    null_d2 = rq1.spearman_null()
    rng = np.random.default_rng(SEED)

    # ---- H1
    ent = entropy_tables(d, theta, rng)
    cap = pd.read_csv(TABLES / "rq1_entropy_groups.csv").set_index("group")
    ent["size_start"] = g["size_start"]
    ent["H_cap"], ent["Hn_cap"] = cap["H_rarefied"], cap["H_normalised"]
    ent.round(4).to_csv(TABLES / "lda_robustness_entropy_groups.csv", encoding="utf-8")
    h1 = {}
    for name, col in [("CAP", "Hn_cap"), ("LDA dominant", "Hn_dom"), ("LDA probabilities", "Hn_prob")]:
        h1[name] = h1_tests(ent[col], g["size_start"], small, null_d2)
    stab = []
    for seed in rq1.STAB_SEEDS:
        e2 = entropy_tables(d, theta, np.random.default_rng(seed))
        for name, col in [("LDA dominant", "Hn_dom"), ("LDA probabilities", "Hn_prob")]:
            t, p, rho, pr = h1_tests(e2[col], g["size_start"], small, null_d2)
            stab.append({"seed": seed, "measure": name, "T_normalised": t, "p_split": p, "rho": rho, "p_rho": pr})
    stab = pd.DataFrame(stab)
    stab.round(4).to_csv(TABLES / "lda_robustness_h1_seeds.csv", index=False, encoding="utf-8")

    # ---- H2a / H2b
    h2a, pairs = h2ab(d, rng)
    cap_pairs = pd.read_csv(TABLES / "rq2_h2b_pairs.csv", dtype={"topic": str}).set_index(["group", "topic"])
    pairs["cap_adj_residual"] = [cap_pairs.loc[(gg, c), "adj_residual"] for gg, _, c in PAIRS]
    pairs["cap_diff_pp"] = [cap_pairs.loc[(gg, c), "diff_pp"] for gg, _, c in PAIRS]
    pairs["cap_p_holm_11"] = [cap_pairs.loc[(gg, c), "p_holm"] for gg, _, c in PAIRS]
    pairs.round(4).to_csv(TABLES / "lda_robustness_h2b.csv", index=False, encoding="utf-8")
    cap_h2a = pd.read_csv(TABLES / "rq2_h2a.csv").set_index("specification").loc["Primary"]

    # ---- H2c
    hc = h2c_all(d, theta, rng)
    cap_h2c = pd.read_csv(TABLES / "rq2_h2c.csv").set_index("specification")

    # ---- robustness table
    def f(x, nd=3):
        return f"{x:.{nd}f}"

    def pfmt(p):
        return "< 0.001" if p < 0.001 else f"{p:.3f}"

    rows = []
    for name in ["CAP", "LDA dominant", "LDA probabilities"]:
        t, p, rho, pr = h1[name]
        rows.append({"hypothesis": "H1 small < large entropy", "measure": name,
                     "estimate": f"T = {f(t)} (normalised), rho = {rho:.2f}",
                     "p": f"split {pfmt(p)}; rho {pfmt(pr)}", "supported": "yes" if p < 0.05 else "no"})
    rows.append({"hypothesis": "H2a distributions differ", "measure": "CAP",
                 "estimate": f"V = {cap_h2a['cramers_v']:.3f} (null mean {cap_h2a['cramers_v_null_mean']:.3f})",
                 "p": pfmt(cap_h2a["p_perm_week"]), "supported": "yes" if cap_h2a["p_perm_week"] < 0.05 else "no"})
    rows.append({"hypothesis": "H2a distributions differ", "measure": "LDA dominant",
                 "estimate": f"V = {h2a['cramers_v']:.3f} (null mean {h2a['cramers_v_null_mean']:.3f})",
                 "p": pfmt(h2a["p_perm_week"]), "supported": "yes" if h2a["p_perm_week"] < 0.05 else "no"})
    for r in pairs.itertuples():
        lab = {15: "immigration", 9: "policing/justice", 14: "pension reform"}[r.lda_topic]
        rows.append({"hypothesis": f"H2b {r.group} - {lab}", "measure": "CAP (Holm over 11)",
                     "estimate": f"r = {r.cap_adj_residual:.2f}, {r.cap_diff_pp:+.1f} pts",
                     "p": f"Holm {pfmt(r.cap_p_holm_11)}", "supported": "yes" if r.cap_p_holm_11 < 0.05 else "no"})
        rows.append({"hypothesis": f"H2b {r.group} - {lab}", "measure": "LDA dominant (Holm over 6, exploratory)",
                     "estimate": f"r = {r.adj_residual:.2f}, {r.diff_pp:+.1f} pts",
                     "p": f"Holm {pfmt(r.p_holm_6)}", "supported": "yes" if r.p_holm_6 < 0.05 else "no"})
    for name, (dd, p, rank) in [("CAP", (cap_h2c.loc["Primary", "D"], cap_h2c.loc["Primary", "p_exact"],
                                         int(cap_h2c.loc["Primary", "rank_of_left_bloc_among_210"])))] + \
            [(f"LDA {k}", v) for k, v in hc.items()]:
        rows.append({"hypothesis": "H2c left bloc closer", "measure": name, "estimate": f"D = {f(dd)}, rank {rank}/210",
                     "p": pfmt(p), "supported": "yes" if p < 0.05 else "no"})
    rob = pd.DataFrame(rows)
    rob.to_csv(TABLES / "lda_robustness.csv", index=False, encoding="utf-8")

    fig_entropy(ent, FIGS / "lda_robustness_entropy.png")

    show = ent[["size_start", "n", "Hn_cap", "H_dom", "Hn_dom", "H_prob", "Hn_prob"]].round(3).reset_index()
    out = ["# Robustness of the main findings to an LDA-based measure of attention", "",
           "CAP results are the primary specification (src/10-12). LDA: the 15-topic model of src/13. "
           "H2b uses only pairs with a clear CAP-LDA correspondence fixed beforehand "
           "(classification/lda_cap_correspondence.csv) and is exploratory.", "",
           "## Robustness table", "", md(rob), "",
           "## H1: entropy by group (k = 100, 2,000 draws)", "",
           "`H_*` raw entropy in bits; `Hn_*` normalised by log2 of the number of topics (CAP 20, LDA 15).", "",
           md(show), "",
           "## H1: Monte Carlo stability (5 other seeds)", "", md(stab.round(3)), "",
           "## H2a: chi-square, 10 groups x 15 dominant LDA topics", "", md(pd.DataFrame([h2a]).round(4)), "",
           "## H2b (exploratory): corresponding pairs", "", md(pairs.round(3))]
    (TABLES / "lda_robustness.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
