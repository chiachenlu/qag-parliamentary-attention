"""Step 15 - Is the LDA-based robustness check an artefact of one LDA model?

Refits ALL 25 models of the src/13 selection grid (K in {10,15,20,25,30} x seeds 1-5, identical
settings) and reports, for every model, the H1 split test and the H2c statistic (dominant topics
and mean document-topic probabilities). Every model is reported; none is selected. H2b is not
repeated because the CAP-LDA correspondence would have to be redefined for each model.

Output: outputs/tables/lda_model_sensitivity.csv, outputs/tables/lda_model_sensitivity.md
"""

import importlib
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "outputs" / "tables"
sys.path.insert(0, str(ROOT / "src"))
lda = importlib.import_module("13_lda_supplementary")
rq1 = importlib.import_module("10_rq1_entropy")
h2c = importlib.import_module("12_rq2_distances")
SEED, R, K = 20240609, 2000, 100


def main() -> None:
    q = lda.load_tokens()
    grp = pd.read_csv(ROOT / "data" / "processed" / "qag_clean.csv", dtype=str)[["qag_uid", "group"]]
    q = q.merge(grp, on="qag_uid", validate="one_to_one")
    g = pd.read_csv(ROOT / "data" / "processed" / "groups.csv").set_index("group")
    small = sorted(g.index[g["size_class"] == "small"])
    groups = list(g.sort_values("size_start", ascending=False).index)
    null_d2 = rq1.spearman_null()
    vec = lda.CountVectorizer(tokenizer=str.split, preprocessor=None, lowercase=False, token_pattern=None,
                              min_df=5, max_df=0.5)
    X = vec.fit_transform(q["tokens"])
    rows = []
    for k in lda.K_GRID:
        for seed in lda.SEEDS:
            theta = lda.fit(X, k, seed).transform(X)
            dom = theta.argmax(1)
            rng = np.random.default_rng(SEED)
            h = pd.Series({gr: rq1.rarefied(dom[(q["group"] == gr).to_numpy()], k, K, R, rng).mean()
                           for gr in groups})
            t, p_split = rq1.split_test(h, small)
            rho, p_rho = rq1.spearman_exact(g.loc[groups, "size_start"], h[groups], null_d2)
            cnt = np.stack([np.bincount(dom[(q["group"] == gr).to_numpy()], minlength=k) for gr in h2c.ORDER])
            d_dom, p_dom, rank_dom = h2c.exact_p(h2c.jsd_matrix(cnt))
            mt = np.stack([theta[(q["group"] == gr).to_numpy()].mean(0) for gr in h2c.ORDER])
            d_pr, p_pr, rank_pr = h2c.exact_p(h2c.jsd_matrix(mt))
            rows.append({"K": k, "seed": seed, "selected_model": (k == 15 and seed == 4),
                         "H1_T_bits": t, "H1_p_split": p_split, "H1_rho": rho, "H1_p_rho": p_rho,
                         "H2c_D_dominant": d_dom, "H2c_p_dominant": p_dom, "H2c_rank_dominant": rank_dom,
                         "H2c_D_prob": d_pr, "H2c_p_prob": p_pr, "H2c_rank_prob": rank_pr})
            print(f"K={k} seed={seed}: H1 p={p_split:.3f}  H2c p_dom={p_dom:.3f} p_prob={p_pr:.3f}")
    res = pd.DataFrame(rows)
    res.to_csv(TABLES / "lda_model_sensitivity.csv", index=False, encoding="utf-8")
    summ = res.groupby("K").agg(H1_share_p_lt_05=("H1_p_split", lambda x: (x < .05).mean()),
                                H2c_dom_share_p_lt_05=("H2c_p_dominant", lambda x: (x < .05).mean()),
                                H2c_dom_median_p=("H2c_p_dominant", "median"),
                                H2c_prob_share_p_lt_05=("H2c_p_prob", lambda x: (x < .05).mean()),
                                H2c_prob_median_p=("H2c_p_prob", "median")).reset_index()
    allrow = {"K": "all 25", "H1_share_p_lt_05": (res["H1_p_split"] < .05).mean(),
              "H2c_dom_share_p_lt_05": (res["H2c_p_dominant"] < .05).mean(),
              "H2c_dom_median_p": res["H2c_p_dominant"].median(),
              "H2c_prob_share_p_lt_05": (res["H2c_p_prob"] < .05).mean(),
              "H2c_prob_median_p": res["H2c_p_prob"].median()}
    summ = pd.concat([summ, pd.DataFrame([allrow])], ignore_index=True)
    md = lda.md
    out = ["# LDA model sensitivity: all 25 models of the selection grid", "",
           "Every model is reported; none is selected. One-sided exact p-values.", "",
           "## Summary by K (share of the 5 seeds with p < 0.05; median p)", "", md(summ.round(3)), "",
           "## All models", "", md(res.round(3))]
    (TABLES / "lda_model_sensitivity.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out[:8]))


if __name__ == "__main__":
    main()
