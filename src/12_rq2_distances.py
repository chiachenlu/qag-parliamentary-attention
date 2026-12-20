"""Step 12 - RQ2 / H2c: are the left-wing groups closer to each other than to the other groups?

Left bloc (decision D7, fixed in advance): LFI, SOC, ECOLO, GDR.

Distance: Jensen-Shannon distance (square root of the JS divergence, base 2; 0 = identical topic
distributions, 1 = no topic in common) between the groups' topic distributions (20 topics).

Statistic: D = mean(24 left-other distances) - mean(6 left-left distances). H2c predicts D > 0.

Inference / uncertainty:
  - exact permutation over all C(10,4) = 210 four-group sets: is the real left bloc tighter, in
    this sense, than an arbitrary set of four groups? One-sided p = share of sets with D >= D_obs
    (smallest attainable p = 1/210 = 0.005);
  - bootstrap of questions within groups (2,000 resamples): 95% percentile interval for D;
  - S4: distances on equal-sized samples (k = 130, mean over 500 draws), because JSD between small
    samples is inflated by sampling noise and three of the four left groups are small;
  - predefined coding sensitivity analyses S1, S2, S3, S5, S6 and the topic-12 diagnostic.
Map: classical (Torgerson) multidimensional scaling of the distance matrix, deterministic.

Outputs: outputs/tables/rq2_jsd_matrix.csv, rq2_h2c.csv, rq2_h2c_results.md;
         outputs/figures/rq2_jsd_heatmap.png, outputs/figures/rq2_jsd_mds.png
"""

import importlib
import sys
from itertools import combinations
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "outputs" / "tables"
FIGS = ROOT / "outputs" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)  # a fresh clone has no outputs/ folder
sys.path.insert(0, str(ROOT / "src"))
rq2 = importlib.import_module("11_rq2_distribution")

SEED, B_BOOT, K_RARE, R_RARE = 20240609, 2000, 130, 500
LEFT = ["LFI", "GDR", "ECOLO", "SOC"]
ORDER = LEFT + ["LIOT", "RE", "DEM", "HOR", "LR", "RN"]
TOPICS = rq2.TOPIC_ORDER
BLUE_RAMP = ["#f4f9ff", "#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]
INK, INK2, GRID, BLUE = "#191919", "#666666", "#e6e6e6", "#257de0"


def jsd_matrix(counts: np.ndarray) -> np.ndarray:
    """Pairwise JS distance (base 2) between the rows of a counts matrix."""
    p = counts / counts.sum(axis=1, keepdims=True)
    m = 0.5 * (p[:, None, :] + p[None, :, :])

    def kl(a, b):
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(a > 0, a * np.log2(a / b), 0.0).sum(-1)

    js = 0.5 * kl(p[:, None, :], m) + 0.5 * kl(p[None, :, :], m)
    return np.sqrt(np.clip(js, 0, None))


def d_stat(dist: np.ndarray, members) -> float:
    idx = [ORDER.index(g) for g in members]
    rest = [i for i in range(len(ORDER)) if i not in idx]
    within = [dist[i, j] for i, j in combinations(idx, 2)]
    between = [dist[i, j] for i in idx for j in rest]
    return float(np.mean(between) - np.mean(within))


def exact_p(dist: np.ndarray) -> tuple[float, float, int]:
    obs = d_stat(dist, LEFT)
    null = np.array([d_stat(dist, c) for c in combinations(ORDER, 4)])
    assert len(null) == 210
    rank = int((null > obs + 1e-12).sum()) + 1
    return obs, float((null >= obs - 1e-12).mean()), rank


def counts_by_group(x: pd.DataFrame) -> tuple[np.ndarray, list]:
    tix = {t: i for i, t in enumerate(TOPICS)}
    codes = [x.loc[x["group"] == g, "code"].map(tix).to_numpy() for g in ORDER]
    return np.stack([np.bincount(c, minlength=len(TOPICS)) for c in codes]), codes


def bootstrap(codes, rng) -> np.ndarray:
    out = np.empty(B_BOOT)
    for b in range(B_BOOT):
        cnt = np.stack([np.bincount(c[rng.integers(0, len(c), len(c))], minlength=len(TOPICS)) for c in codes])
        out[b] = d_stat(jsd_matrix(cnt), LEFT)
    return out


def rarefied_matrix(codes, rng) -> np.ndarray:
    acc = np.zeros((len(ORDER), len(ORDER)))
    for _ in range(R_RARE):
        cnt = np.stack([np.bincount(rng.choice(c, K_RARE, replace=False), minlength=len(TOPICS)) for c in codes])
        acc += jsd_matrix(cnt)
    return acc / R_RARE


def classical_mds(dist: np.ndarray, k: int = 2):
    n = len(dist)
    j = np.eye(n) - np.ones((n, n)) / n
    bm = -0.5 * j @ (dist ** 2) @ j
    vals, vecs = np.linalg.eigh(bm)
    order = np.argsort(vals)[::-1]
    vals, vecs = vals[order], vecs[:, order]
    coords = vecs[:, :k] * np.sqrt(np.clip(vals[:k], 0, None))
    coords *= np.sign(coords[0])  # fix the arbitrary sign: LFI on the positive side of each axis
    explained = vals[:k] / vals[vals > 0].sum()
    return coords, explained


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    lines += ["| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False)]
    return "\n".join(lines)


def fig_heatmap(dist: np.ndarray, path: Path) -> None:
    cmap = LinearSegmentedColormap.from_list("seq", BLUE_RAMP)
    n = len(ORDER)
    masked = np.where(np.tril(np.ones((n, n)), -1) > 0, dist, np.nan)
    fig, ax = plt.subplots(figsize=(5.4, 4.4), dpi=200)
    off = dist[np.triu_indices(n, 1)]
    im = ax.imshow(masked, cmap=cmap, vmin=off.min() * 0.9, vmax=off.max())
    for i in range(n):
        for j in range(i):
            v = dist[i, j]
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=7,
                    color="white" if v > off.min() + 0.6 * (off.max() - off.min()) else INK)
    ax.set_xticks(range(n))
    ax.set_xticklabels(ORDER, rotation=45, ha="right", fontsize=8, color=INK)
    ax.set_yticks(range(n))
    ax.set_yticklabels(ORDER, fontsize=8, color=INK)
    ax.add_patch(plt.Rectangle((-.5, -.5), 4, 4, fill=False, edgecolor=INK, linewidth=1.3))
    ax.text(3.6, 0.2, "left bloc", fontsize=7.5, color=INK2, ha="right")
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.set_label("Jensen–Shannon distance", fontsize=7.5, color=INK2)
    cb.ax.tick_params(labelsize=7, colors=INK2)
    cb.outline.set_visible(False)
    ax.set_title("Topic-distribution distance between groups", fontsize=9, color=INK, loc="left")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def fig_mds(coords, explained, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(5.0, 4.2), dpi=200)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color(INK2)
    ax.tick_params(colors=INK2, labelsize=7.5)
    ax.grid(color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    is_left = np.array([g in LEFT for g in ORDER])
    ax.scatter(coords[~is_left, 0], coords[~is_left, 1], s=40, color="#9c9c9c", edgecolor="white", linewidth=1.5,
               label="Other groups", zorder=3)
    ax.scatter(coords[is_left, 0], coords[is_left, 1], s=40, color=BLUE, edgecolor="white", linewidth=1.5,
               label="Left bloc (LFI, GDR, ECOLO, SOC)", zorder=3)
    for g, (x, y) in zip(ORDER, coords):
        ax.annotate(g, (x, y), xytext=(5, 4), textcoords="offset points", fontsize=8, color=INK)
    ax.set_xlabel(f"Dimension 1 ({explained[0]:.0%} of variation)", fontsize=8.5, color=INK)
    ax.set_ylabel(f"Dimension 2 ({explained[1]:.0%})", fontsize=8.5, color=INK)
    ax.legend(fontsize=7.5, frameon=False, loc="best")
    ax.set_title("Map of topic distances (classical MDS)", fontsize=9, color=INK, loc="left")
    ax.set_aspect("equal", adjustable="datalim")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def main() -> None:
    d = rq2.load()
    sp = rq2.specs(d)
    rng = np.random.default_rng(SEED)

    cnt, codes = counts_by_group(sp["Primary"])
    dist = jsd_matrix(cnt)
    pd.DataFrame(dist, index=ORDER, columns=ORDER).round(4).to_csv(TABLES / "rq2_jsd_matrix.csv", encoding="utf-8")
    boot = bootstrap(codes, rng)

    rows = []
    obs, p, rank = exact_p(dist)
    iu = np.triu_indices(len(ORDER), 1)
    def summary(dm):
        li = [ORDER.index(g) for g in LEFT]
        rest = [i for i in range(len(ORDER)) if i not in li]
        return (np.mean([dm[i, j] for i, j in combinations(li, 2)]), np.mean([dm[i, j] for i in li for j in rest]))
    ll, lo = summary(dist)
    rows.append({"specification": "Primary", "mean_left_left": ll, "mean_left_other": lo, "D": obs, "p_exact": p,
                 "rank_of_left_bloc_among_210": rank, "D_boot_p2.5": np.percentile(boot, 2.5),
                 "D_boot_p97.5": np.percentile(boot, 97.5), "mean_all_pairs": dist[iu].mean()})
    rare = rarefied_matrix(codes, rng)
    obs_r, p_r, rank_r = exact_p(rare)
    ll, lo = summary(rare)
    rows.append({"specification": f"S4 equal samples (k={K_RARE})", "mean_left_left": ll, "mean_left_other": lo,
                 "D": obs_r, "p_exact": p_r, "rank_of_left_bloc_among_210": rank_r, "mean_all_pairs": rare[iu].mean()})
    for name, x in sp.items():
        if name == "Primary":
            continue
        dm = jsd_matrix(counts_by_group(x)[0])
        o, pp, rk = exact_p(dm)
        ll, lo = summary(dm)
        rows.append({"specification": name, "mean_left_left": ll, "mean_left_other": lo, "D": o, "p_exact": pp,
                     "rank_of_left_bloc_among_210": rk, "mean_all_pairs": dm[iu].mean()})
    res = pd.DataFrame(rows)
    res.to_csv(TABLES / "rq2_h2c.csv", index=False, encoding="utf-8")

    # nearest neighbour of each group (descriptive)
    nn = []
    for i, g in enumerate(ORDER):
        o_ = np.argsort(dist[i])[1:3]
        nn.append({"group": g, "nearest": ORDER[o_[0]], "distance": round(dist[i, o_[0]], 3),
                   "second": ORDER[o_[1]], "distance_2": round(dist[i, o_[1]], 3)})
    nn = pd.DataFrame(nn)
    nn.to_csv(TABLES / "rq2_jsd_nearest.csv", index=False, encoding="utf-8")

    coords, explained = classical_mds(dist)
    fig_heatmap(dist, FIGS / "rq2_jsd_heatmap.png")
    fig_mds(coords, explained, FIGS / "rq2_jsd_mds.png")

    out = ["# RQ2 results: H2c (left-bloc proximity)", "",
           "Jensen-Shannon distance (base 2) between group topic distributions. D = mean left-other - mean "
           "left-left (H2c predicts D > 0). Exact one-sided p over the 210 four-group sets; rank 1 = tightest set.", "",
           "## Distance matrix (primary)", "", md(pd.DataFrame(dist, index=ORDER, columns=ORDER).round(3).reset_index()), "",
           "## H2c statistic by specification", "", md(res.round(3)), "",
           "## Nearest neighbours (primary)", "", md(nn)]
    (TABLES / "rq2_h2c_results.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
