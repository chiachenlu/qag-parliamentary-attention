"""Step 13 - Supplementary LDA topic model (exploratory; does NOT replace the approved
CAP-based classification and is not used to test any hypothesis).

Input: question_text from data/processed/qag_clean.csv - the MP's own words only (no government
answer, heckling or stage directions; src/03).

Preprocessing (docs/lda_preprocessing_proposal.md):
  1. NFC normalisation, curly apostrophe -> ', lower case.
  2. spaCy fr_core_news_sm 3.8.0: tokenise, lemmatise, part-of-speech tags.
  3. Keep nouns, proper nouns and adjectives.
  4. Remove spaCy's French stopwords and the parliamentary formulas in src/stopwords_qag.txt.
  5. Remove tokens of <= 2 characters and tokens that are not alphabetic (apostrophe/hyphen allowed).
  6. CountVectorizer(min_df=5, max_df=0.5), unigrams, raw counts.
  Lemmas after steps 1-3, spaCy stopwords and step 5 are cached in data/interim/lda_tokens.csv
  (deterministic); the custom formula list is applied after loading the cache.

Model: sklearn LatentDirichletAllocation(learning_method="batch", max_iter=50), default priors (1/K).

Choice of K - rule FIXED BEFORE ANY MODEL WAS FITTED, and blind to groups and hypotheses:
  candidates K in {10, 15, 20, 25, 30}; for each K, 5 fits with seeds 1-5.
  - coherence: mean NPMI of the top-10 words of each topic, from document co-occurrence in this
    corpus (P(w) = share of questions containing w; NPMI = -1 if two words never co-occur);
    averaged over topics and seeds;
  - stability: for every pair of seeds, topics are matched one-to-one (Hungarian algorithm) on
    the cosine similarity of their word distributions; stability = mean matched similarity,
    averaged over the 10 seed pairs;
  - topic diversity (reported, not used for selection): share of distinct words among the
    top-25 words of all topics.
  Selected K = best mean rank on coherence and stability; ties -> smaller K (parsimony).
  The selected model is the seed (of 1-5) with the highest mean similarity to the other four
  seeds (the most "typical" run). Interpretability is then checked by reading the topics.

Comparison with the CAP classification (primary `topic`):
  each question's dominant LDA topic vs its CAP topic: normalised mutual information (NMI),
  adjusted Rand index (ARI), and for each LDA topic its "purity" (share of its questions in its
  most common CAP topic) and the entropy of its CAP distribution. Low-purity LDA topics are
  candidate cross-cutting themes that the rubriques do not capture.

Outputs: outputs/lda/ (model selection, topic-word and doc-topic matrices, model file),
         outputs/tables/lda_results.md, outputs/figures/lda_*.png
Topic labels: classification/lda_topic_labels.csv (written by the researcher after reading the
         top words; used only for display). If absent, the top 3 words are used.
"""

import re
import unicodedata
from itertools import combinations
from pathlib import Path

import joblib
import matplotlib
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "lda"
TABLES = ROOT / "outputs" / "tables"
FIGS = ROOT / "outputs" / "figures"
FIGS.mkdir(parents=True, exist_ok=True)  # a fresh clone has no outputs/ folder
TOKENS = ROOT / "data" / "interim" / "lda_tokens.csv"
LABELS = ROOT / "classification" / "lda_topic_labels.csv"
K_GRID, SEEDS, TOP_COH, TOP_DIV = [10, 15, 20, 25, 30], [1, 2, 3, 4, 5], 10, 25
KEEP_POS = {"NOUN", "PROPN", "ADJ"}
TOKEN_OK = re.compile(r"^[a-zàâäçéèêëîïôöùûüÿœæ][a-zàâäçéèêëîïôöùûüÿœæ'\-]*$")

TOPIC_ORDER = ["1A", "1B", "2", "3", "4", "5", "6", "7", "8", "9", "10", "12", "13", "14", "15", "17", "19", "20",
               "21", "23"]
SHORT = {"1A": "Economy", "1B": "Public finances", "2": "Civil rights", "3": "Health", "4": "Agriculture",
         "5": "Labour", "6": "Education", "7": "Environment", "8": "Energy", "9": "Immigration", "10": "Transport",
         "12": "Law & crime", "13": "Social welfare", "14": "Housing", "15": "Business", "17": "Technology",
         "19": "Intl. & EU", "20": "Gov. operations", "21": "Territorial status", "23": "Culture & media"}
BLUE_RAMP = ["#ffffff", "#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]
BLUE, INK, INK2, GRID = "#257de0", "#191919", "#666666", "#e6e6e6"


# ---------------------------------------------------------------- preprocessing
def custom_stopwords() -> set:
    lines = (ROOT / "src" / "stopwords_qag.txt").read_text(encoding="utf-8").splitlines()
    return {w.strip() for w in lines if w.strip() and not w.startswith("#")}


def normalise(s: str) -> str:
    return unicodedata.normalize("NFC", s).replace("’", "'").replace("‘", "'").lower()


def lemmatise(texts: list[str]) -> list[str]:
    import spacy
    nlp = spacy.load("fr_core_news_sm", disable=["parser", "ner"])
    stop = set(nlp.Defaults.stop_words)  # the custom formula list is applied in load_tokens()
    out = []
    for doc in nlp.pipe((normalise(t) for t in texts), batch_size=64):
        toks = []
        for tok in doc:
            if tok.pos_ not in KEEP_POS:
                continue
            lem = normalise(tok.lemma_).strip("'-")
            if len(lem) <= 2 or lem in stop or tok.lower_ in stop or not TOKEN_OK.match(lem):
                continue
            toks.append(lem)
        out.append(" ".join(toks))
    return out


def load_tokens() -> pd.DataFrame:
    q = pd.read_csv(ROOT / "data" / "processed" / "qag_clean.csv", dtype=str)
    t = pd.read_csv(ROOT / "data" / "interim" / "qag_topics_proposal.csv", dtype=str)
    q = q[["qag_uid", "numero", "title", "question_text"]].merge(t[["qag_uid", "rubrique", "topic"]], on="qag_uid",
                                                                 validate="one_to_one")
    if TOKENS.exists():
        tok = pd.read_csv(TOKENS, dtype=str, keep_default_na=False)
    else:
        tok = pd.DataFrame({"qag_uid": q["qag_uid"], "tokens": lemmatise(q["question_text"].tolist())})
        tok.to_csv(TOKENS, index=False, encoding="utf-8")
    q = q.merge(tok, on="qag_uid", validate="one_to_one")
    custom = custom_stopwords()
    q["tokens"] = q["tokens"].map(lambda s: " ".join(w for w in s.split() if w not in custom))
    assert len(q) == 1926
    return q


# ---------------------------------------------------------------- evaluation
def npmi_coherence(components: np.ndarray, X_bin, top: int = TOP_COH) -> np.ndarray:
    n = X_bin.shape[0]
    df = np.asarray(X_bin.sum(0)).ravel() / n
    scores = []
    for row in components:
        w = np.argsort(row)[::-1][:top]
        sub = X_bin[:, w]
        co = (sub.T @ sub).toarray() / n
        vals = []
        for i, j in combinations(range(top), 2):
            pij = co[i, j]
            if pij == 0:
                vals.append(-1.0)
            else:
                vals.append(np.log(pij / (df[w[i]] * df[w[j]])) / -np.log(pij))
        scores.append(np.mean(vals))
    return np.array(scores)


def topic_word(model) -> np.ndarray:
    return model.components_ / model.components_.sum(1, keepdims=True)


def matched_similarity(a: np.ndarray, b: np.ndarray) -> float:
    an = a / np.linalg.norm(a, axis=1, keepdims=True)
    bn = b / np.linalg.norm(b, axis=1, keepdims=True)
    sim = an @ bn.T
    r, c = linear_sum_assignment(-sim)
    return float(sim[r, c].mean())


def diversity(components: np.ndarray, top: int = TOP_DIV) -> float:
    words = np.argsort(components, axis=1)[:, ::-1][:, :top]
    return len(np.unique(words)) / words.size


def fit(X, k: int, seed: int):
    return LatentDirichletAllocation(n_components=k, learning_method="batch", max_iter=50,
                                     random_state=seed).fit(X)


# ---------------------------------------------------------------- outputs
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
    ax.tick_params(colors=INK2, labelsize=8)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def fig_selection(sel: pd.DataFrame, k_sel: int, path: Path) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(8.0, 2.6), dpi=200)
    for ax, col, sd, lab in [(axes[0], "coherence_npmi", "coherence_sd", "Coherence (NPMI, top 10)"),
                             (axes[1], "stability", "stability_sd", "Stability across seeds"),
                             (axes[2], "diversity", None, "Topic diversity (top 25)")]:
        style(ax)
        ax.plot(sel["K"], sel[col], color=BLUE, linewidth=2, marker="o", markersize=6,
                markeredgecolor="white", markeredgewidth=1.5)
        if sd:
            ax.errorbar(sel["K"], sel[col], yerr=sel[sd], fmt="none", ecolor=BLUE, alpha=0.5, elinewidth=1)
        ax.axvline(k_sel, color=INK2, linestyle=(0, (3, 3)), linewidth=0.9)
        ax.set_xticks(K_GRID)
        ax.set_xlabel("Number of topics K", fontsize=8.5, color=INK)
        ax.set_title(lab, fontsize=8.5, color=INK, loc="left")
    fig.suptitle(f"LDA model selection (mean of 5 seeds; dashed line: selected K = {k_sel})", fontsize=9,
                 color=INK, x=0.01, ha="left")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def fig_crosstab(ct: pd.DataFrame, labels: list[str], path: Path) -> None:
    share = ct.div(ct.sum(axis=1), axis=0)
    cmap = LinearSegmentedColormap.from_list("seq", BLUE_RAMP)
    fig, ax = plt.subplots(figsize=(8.6, 0.28 * len(ct) + 1.9), dpi=200)
    im = ax.imshow(share.to_numpy(), cmap=cmap, vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(ct.shape[1]))
    ax.set_xticklabels([SHORT[c] for c in ct.columns], rotation=50, ha="right", fontsize=7.5, color=INK)
    ax.set_yticks(range(len(ct)))
    ax.set_yticklabels(labels, fontsize=7.5, color=INK)
    ax.set_xticks(np.arange(-.5, ct.shape[1]), minor=True)
    ax.set_yticks(np.arange(-.5, len(ct)), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.5)
    ax.tick_params(which="both", length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    v = share.to_numpy()
    for i in range(v.shape[0]):
        for j in range(v.shape[1]):
            if v[i, j] >= 0.25:
                ax.text(j, i, f"{v[i, j]:.0%}", ha="center", va="center", fontsize=6.5,
                        color="white" if v[i, j] >= 0.55 else INK)
    cb = fig.colorbar(im, ax=ax, fraction=0.025, pad=0.01)
    cb.set_label("Share of the LDA topic's questions", fontsize=7.5, color=INK2)
    cb.ax.tick_params(labelsize=7, colors=INK2)
    cb.outline.set_visible(False)
    ax.set_title("Where each LDA topic's questions fall in the CAP classification (numbers where ≥ 25%)",
                 fontsize=8.5, color=INK, loc="left")
    fig.tight_layout()
    fig.savefig(path, facecolor="white")
    plt.close(fig)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    q = load_tokens()
    vec = CountVectorizer(tokenizer=str.split, preprocessor=None, lowercase=False, token_pattern=None,
                          min_df=5, max_df=0.5)
    X = vec.fit_transform(q["tokens"])
    vocab = np.array(vec.get_feature_names_out())
    X_bin = (X > 0).astype(np.int32).tocsc()
    doc_len = np.asarray(X.sum(axis=1)).ravel()
    empty = int((doc_len == 0).sum())

    # ---- model selection
    rows, models = [], {}
    for k in K_GRID:
        fits = [fit(X, k, s) for s in SEEDS]
        models[k] = fits
        tw = [topic_word(m) for m in fits]
        coh = [npmi_coherence(m.components_, X_bin).mean() for m in fits]
        sims = {(i, j): matched_similarity(tw[i], tw[j]) for i, j in combinations(range(len(SEEDS)), 2)}
        stab = list(sims.values())
        typical = [np.mean([v for (i, j), v in sims.items() if s in (i, j)]) for s in range(len(SEEDS))]
        rows.append({"K": k, "coherence_npmi": np.mean(coh), "coherence_sd": np.std(coh),
                     "stability": np.mean(stab), "stability_sd": np.std(stab),
                     "diversity": np.mean([diversity(m.components_) for m in fits]),
                     "typical_seed": SEEDS[int(np.argmax(typical))]})
        print(f"K={k}: coherence {rows[-1]['coherence_npmi']:.3f}, stability {rows[-1]['stability']:.3f}")
    sel = pd.DataFrame(rows)
    sel["rank_coherence"] = sel["coherence_npmi"].rank(ascending=False)
    sel["rank_stability"] = sel["stability"].rank(ascending=False)
    sel["mean_rank"] = (sel["rank_coherence"] + sel["rank_stability"]) / 2
    k_sel = int(sel.sort_values(["mean_rank", "K"]).iloc[0]["K"])
    sel["selected"] = sel["K"] == k_sel
    sel.to_csv(OUT / "model_selection.csv", index=False, encoding="utf-8")

    # top words of every candidate model (typical seed), for the interpretability check
    with open(OUT / "candidate_topics.md", "w", encoding="utf-8") as f:
        for k in K_GRID:
            seed = int(sel.loc[sel["K"] == k, "typical_seed"].iloc[0])
            m = models[k][SEEDS.index(seed)]
            coh = npmi_coherence(m.components_, X_bin)
            f.write(f"\n## K = {k} (seed {seed})\n\n")
            for i, row in enumerate(m.components_):
                f.write(f"- T{i + 1:02d} (NPMI {coh[i]:.2f}): {', '.join(vocab[np.argsort(row)[::-1][:12]])}\n")

    # ---- selected model
    seed = int(sel.loc[sel["selected"], "typical_seed"].iloc[0])
    model = models[k_sel][SEEDS.index(seed)]
    joblib.dump({"model": model, "vectorizer": vec}, OUT / f"lda_K{k_sel}_seed{seed}.joblib")
    theta = model.transform(X)
    coh = npmi_coherence(model.components_, X_bin)
    tw = topic_word(model)
    # topic-level stability: best match of each topic in the other 4 seeds
    others = [topic_word(m) for s, m in zip(SEEDS, models[k_sel]) if s != seed]
    twn = tw / np.linalg.norm(tw, axis=1, keepdims=True)
    topic_stab = np.mean([(twn @ (o / np.linalg.norm(o, axis=1, keepdims=True)).T).max(1) for o in others], axis=0)

    q["lda_topic"] = theta.argmax(1) + 1
    q["lda_weight"] = theta.max(1)
    prev = theta.mean(0)

    labels = {i + 1: ", ".join(vocab[np.argsort(model.components_[i])[::-1][:3]]) for i in range(k_sel)}
    if LABELS.exists():
        lab = pd.read_csv(LABELS, dtype={"lda_topic": int})
        if len(lab) == k_sel:
            labels = dict(zip(lab["lda_topic"], lab["label"]))

    ct = pd.crosstab(q["lda_topic"], q["topic"]).reindex(columns=[t for t in TOPIC_ORDER if t in set(q["topic"])],
                                                          fill_value=0)
    ct = ct.reindex(range(1, k_sel + 1), fill_value=0)
    share = ct.div(ct.sum(axis=1).replace(0, np.nan), axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        cap_entropy = -(share * np.log2(share.where(share > 0))).sum(axis=1)

    topics = []
    for i in range(k_sel):
        t = i + 1
        top_cap = share.loc[t].idxmax() if ct.loc[t].sum() else ""
        ex = q.assign(w=theta[:, i]).sort_values("w", ascending=False).head(3)
        topics.append({"lda_topic": t, "label": labels[t], "prevalence": prev[i],
                       "n_dominant": int(ct.loc[t].sum()), "coherence_npmi": coh[i], "stability": topic_stab[i],
                       "top_words": ", ".join(vocab[np.argsort(model.components_[i])[::-1][:10]]),
                       "main_cap_topic": f"{top_cap} {SHORT.get(top_cap, '')}".strip(),
                       "purity": share.loc[t].max() if ct.loc[t].sum() else np.nan,
                       "cap_entropy_bits": cap_entropy.loc[t],
                       "examples": " | ".join(f"QG{n}: {ti.title()}" for n, ti in zip(ex["numero"], ex["title"]))})
    topics = pd.DataFrame(topics).sort_values("prevalence", ascending=False)
    topics.to_csv(OUT / "topics_selected.csv", index=False, encoding="utf-8")
    pd.DataFrame(tw, columns=vocab).to_csv(OUT / "topic_word_selected.csv", index_label="lda_topic", encoding="utf-8")
    pd.DataFrame(theta, columns=[f"T{i + 1}" for i in range(k_sel)]).assign(qag_uid=q["qag_uid"].values).to_csv(
        OUT / "doc_topic_selected.csv", index=False, encoding="utf-8")
    ct.to_csv(OUT / "crosstab_lda_cap.csv", encoding="utf-8")

    # CAP topics: how many LDA topics they spread over
    cap_side = (ct.div(ct.sum(axis=0), axis=1).T)
    cap_spread = pd.DataFrame({"cap_topic": [f"{c} {SHORT[c]}" for c in ct.columns], "n": ct.sum(axis=0).values,
                               "main_lda_topic": [labels[i] for i in cap_side.idxmax(axis=1)],
                               "share_in_main_lda": cap_side.max(axis=1).values.round(2),
                               "lda_topics_with_10pct+": (cap_side >= 0.10).sum(axis=1).values})
    cap_spread.to_csv(OUT / "cap_topics_spread.csv", index=False, encoding="utf-8")

    nmi = normalized_mutual_info_score(q["topic"], q["lda_topic"])
    ari = adjusted_rand_score(q["topic"], q["lda_topic"])
    # chance baseline for NMI: shuffle the LDA assignment (keeps both marginals)
    rng = np.random.default_rng(20240609)
    nmi_null = np.mean([normalized_mutual_info_score(q["topic"], rng.permutation(q["lda_topic"]))
                        for _ in range(200)])
    agreement = pd.DataFrame([{"K": k_sel, "seed": seed, "NMI": nmi, "NMI_shuffled_mean": nmi_null, "ARI": ari,
                               "vocabulary": len(vocab), "empty_documents": empty,
                               "median_tokens_per_question": float(np.median(doc_len))}])
    agreement.to_csv(OUT / "agreement_with_cap.csv", index=False, encoding="utf-8")

    order = topics["lda_topic"].tolist()
    fig_selection(sel, k_sel, FIGS / "lda_model_selection.png")
    fig_crosstab(ct.loc[order], [f"T{t} {labels[t]}" for t in order], FIGS / "lda_vs_cap_heatmap.png")

    show = topics.copy()
    show["prevalence"] = (100 * show["prevalence"]).round(1)
    out = ["# Supplementary LDA (exploratory)", "",
           f"Vocabulary {len(vocab)} lemmas (min_df 5, max_df 0.5); median {np.median(doc_len):.0f} tokens per question; "
           f"{empty} empty documents.", "",
           "## Model selection (5 seeds per K; rule fixed in advance: best mean rank of coherence and stability)", "",
           md(sel.round(3)), "",
           f"Selected: K = {k_sel}, seed {seed} (the most typical of the 5 runs).", "",
           "## Agreement with the CAP classification (dominant LDA topic vs primary CAP topic)", "",
           md(agreement.round(3)), "",
           "## Topics of the selected model (prevalence = mean topic share, %; purity = share of the topic's "
           "questions in its main CAP topic)", "",
           md(show[["lda_topic", "label", "prevalence", "n_dominant", "coherence_npmi", "stability", "main_cap_topic",
                    "purity", "cap_entropy_bits", "top_words"]].round(2)), "",
           "## Example questions (highest topic weight)", "",
           md(show[["lda_topic", "label", "examples"]]), "",
           "## CAP topics: concentration across LDA topics", "", md(cap_spread)]
    (TABLES / "lda_results.md").write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out[:12]))


if __name__ == "__main__":
    main()
