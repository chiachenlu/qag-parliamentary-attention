"""Step 08 - Score the blind validation coding against the proposed classification.

Run AFTER the coding is final: save it as classification/validation/validation_sample_coded.csv
(same columns as validation_sample_review.csv; coder_note optional), using the 20 analysis codes.

Reports (outputs/tables/validation_results.md):
  - strict agreement: coder_topic == proposed analysis topic
  - lenient agreement: also counts a match between either party's secondary code and the
    other's primary code (secondary codes exist only for question-level recodes)
  - Cohen's kappa (agreement corrected for chance), with the caveat that kappa is unstable
    when some topics occur only once or twice in 100 questions
  - agreement by source of the proposed code (rubrique / question_level / territorial_rule)
  - the list of disagreements, for discussion in the report
"""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[1]
VAL = ROOT / "classification" / "validation"
SEED, B = 20240609, 2000


def md(df: pd.DataFrame) -> str:
    """Small markdown table writer (avoids an extra dependency on `tabulate`)."""
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    lines += ["| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False)]
    return "\n".join(lines)


def main() -> None:
    # The final coded file (the blank template validation_sample_review.csv is never overwritten).
    rev = pd.read_csv(VAL / "validation_sample_coded.csv", dtype=str, encoding="utf-8-sig").fillna("")
    for col in ["coder_secondary", "coder_confidence", "coder_note"]:
        if col not in rev:
            rev[col] = ""
    key = pd.read_csv(VAL / "validation_key_DO_NOT_OPEN.csv", dtype=str)
    rec = pd.read_csv(ROOT / "classification" / "question_level_recodes_proposal.csv", dtype=str)
    scheme = pd.read_csv(ROOT / "classification" / "topic_scheme.csv", dtype=str)
    valid = set(scheme["analysis_code"])

    d = rev.merge(key, on="val_id", validate="one_to_one")
    d["coder_topic"] = d["coder_topic"].str.strip().str.upper()
    missing = d["coder_topic"].eq("")
    bad = ~d["coder_topic"].isin(valid) & ~missing
    if missing.any() or bad.any():
        raise SystemExit(f"Not ready: {missing.sum()} uncoded, invalid codes in {d.loc[bad, 'val_id'].tolist()}")

    sec = rec.set_index("qag_num")["secondary_code"].map(
        lambda c: scheme.set_index("code")["analysis_code"].get(c) if isinstance(c, str) else None)
    d["proposed_secondary"] = d["numero"].map(sec)
    d["coder_secondary"] = d["coder_secondary"].str.strip().str.upper()
    d["strict"] = d["coder_topic"] == d["topic"]
    d["lenient"] = d["strict"] | (d["coder_topic"] == d["proposed_secondary"]) | (
        d["coder_secondary"] == d["topic"])
    # diagnostic only: agreement with the S6 alternative coding (never used to change the scheme)
    topics = pd.read_csv(ROOT / "data" / "interim" / "qag_topics_proposal.csv", dtype=str)
    d = d.merge(topics[["qag_uid", "topic_s6_alt"]], on="qag_uid", how="left", validate="one_to_one")
    d["strict_s6"] = d["coder_topic"] == d["topic_s6_alt"]
    kappa = cohen_kappa_score(d["coder_topic"], d["topic"])

    # 95% percentile bootstrap intervals (questions resampled with replacement)
    rng = np.random.default_rng(SEED)
    boot = {"strict": [], "lenient": [], "kappa": []}
    for _ in range(B):
        i = rng.integers(0, len(d), len(d))
        s = d.iloc[i]
        boot["strict"].append(s["strict"].mean())
        boot["lenient"].append(s["lenient"].mean())
        boot["kappa"].append(cohen_kappa_score(s["coder_topic"], s["topic"]))
    ci = {k: np.percentile(v, [2.5, 97.5]) for k, v in boot.items()}

    def by(col):
        g = d.groupby(col).agg(n=("strict", "size"), strict=("strict", "mean"), lenient=("lenient", "mean"))
        return md(g.round(2).reset_index())

    per_topic = (d.groupby("topic").agg(n=("strict", "size"), agreed=("strict", "sum"))
                 .assign(share=lambda x: (x.agreed / x.n).round(2)).reset_index())
    pairs = (d.loc[~d["strict"]].groupby(["topic", "coder_topic"]).size()
             .rename("n").sort_values(ascending=False).reset_index())
    dis = d.loc[~d["strict"], ["val_id", "title", "rubrique", "topic_source", "topic", "coder_topic",
                                "coder_secondary", "lenient", "coder_confidence", "coder_note"]]

    out = ["# Validation of the topic classification", "",
           "**Procedure.** 100 questions drawn at random (seed 20240609). The coder saw only the title and "
           "the question text (party names masked), never the rubrique, the proposed topic or the group. "
           "**Coding was done manually by the researcher** (single coder, who also approved the coding scheme), "
           "with a code, an optional secondary code and a confidence level for every question; the researcher "
           "then re-reviewed the 34 medium- or low-confidence cases (changing 1). An AI-generated coding was "
           "explored but not used (decisions log C11).", "",
           f"- n = {len(d)}",
           f"- Strict agreement (same primary code): **{d['strict'].mean():.0%}** "
           f"(95% bootstrap CI {ci['strict'][0]:.0%}-{ci['strict'][1]:.0%})",
           f"- Lenient agreement (either secondary code matches the other's primary): **{d['lenient'].mean():.0%}** "
           f"(95% CI {ci['lenient'][0]:.0%}-{ci['lenient'][1]:.0%})",
           f"- Cohen's kappa (primary codes): **{kappa:.2f}** (95% CI {ci['kappa'][0]:.2f}-{ci['kappa'][1]:.2f}); "
           "kappa is imprecise when many topics occur only a few times in 100 questions.",
           f"- Diagnostic only: strict agreement with the S6 alternative coding: {d['strict_s6'].mean():.0%}.", "",
           "## Agreement by source of the proposed code", "", by("topic_source"), "",
           "## Agreement by the coder's confidence", "", by("coder_confidence"), "",
           "## Agreement by review status", "", by("review_status"), "",
           "## Agreement by proposed topic", "", md(per_topic), "",
           "## Disagreement pairs (proposed -> coder)", "", md(pairs), "",
           "## All disagreements", "", md(dis)]
    (ROOT / "outputs" / "tables" / "validation_results.md").write_text("\n".join(out), encoding="utf-8")
    d.drop(columns=["question_text"]).to_csv(ROOT / "outputs" / "tables" / "validation_scored.csv",
                                             index=False, encoding="utf-8-sig")
    print("\n".join(out[:12]))


if __name__ == "__main__":
    main()
