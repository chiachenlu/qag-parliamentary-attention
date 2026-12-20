"""Step 07 - Draw the 100-question validation sample for blind manual coding.

Purpose: estimate how reliable the rubrique-based classification is. A human coder (you)
codes 100 randomly drawn questions from their title and text, WITHOUT seeing the official
rubrique, the proposed topic or the asking group. Agreement with the proposed coding is then
computed by src/08_score_validation.py (percentage agreement and Cohen's kappa).

Design choices:
  - Simple random sample of 100 of the 1,926 retained questions, fixed seed (SEED below),
    so the sample can be redrawn identically. A simple random sample gives an unbiased
    estimate of overall agreement; with n = 100 the 95% margin is about +/- 8 points.
  - Blinding: the review files contain only an anonymous id, the transcript title and the
    MP's question text. Party and group names in the text are replaced by [GROUPE] so that
    the coder is not cued by the asking group. (Masking can also hide a substantive mention
    of a party; this is accepted.)
  - The key linking ids to rubrique / proposed topic / group is written to a separate file
    that the coder should not open before finishing.

Inputs:  data/processed/qag_clean.csv, data/interim/qag_topics_proposal.csv (from src/06)
Outputs: classification/validation/validation_sample_review.csv   <- fill in coder_* columns
         classification/validation/validation_sample_texts.md     <- same texts, easier to read
         classification/validation/validation_key_DO_NOT_OPEN.csv
"""

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "classification" / "validation"
SEED = 20240609  # date of the dissolution; any fixed number works, it only has to stay fixed
N = 100

# party / group names to mask (case-sensitive where the word is also common French)
MASK = re.compile(
    r"\b(?:LFI|NUPES|RN|LR|LIOT|GDR|HOR|SOC|Dem|Écolo|Ecolo)(?:-NUPES)?\b"
    r"|France insoumise|[Ii]nsoumis(?:es?)?\b|Rassemblement national|Républicains|Renaissance"
    r"|Horizons|MoDem|Démocrates?\b|Socialistes?\b|Écologistes?\b|Gauche démocrate et républicaine"
    r"|[Cc]ommunistes?\b|Libertés,? [Ii]ndépendants,? [Oo]utre-mer et [Tt]erritoires"
)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    q = pd.read_csv(ROOT / "data" / "processed" / "qag_clean.csv")
    t = pd.read_csv(ROOT / "data" / "interim" / "qag_topics_proposal.csv", dtype={"topic": str, "topic_detailed": str})
    q = q.merge(t[["qag_uid", "topic", "topic_detailed", "topic_source"]], on="qag_uid", validate="one_to_one")

    s = q.sample(n=N, random_state=SEED).reset_index(drop=True)
    s["val_id"] = [f"V{i:03d}" for i in range(1, N + 1)]
    s["text_masked"] = s["question_text"].str.replace(MASK, "[GROUPE]", regex=True)
    s["title_masked"] = s["title"].fillna("").str.replace(MASK, "[GROUPE]", regex=True)
    n_masked = s["text_masked"].str.count(r"\[GROUPE\]").sum()

    review = s[["val_id", "title_masked", "text_masked"]].rename(
        columns={"title_masked": "title", "text_masked": "question_text"})
    for c in ["coder_topic", "coder_secondary", "coder_confidence", "coder_note"]:
        review[c] = ""
    # utf-8-sig so that Excel displays French accents correctly
    review.to_csv(OUT / "validation_sample_review.csv", index=False, encoding="utf-8-sig")

    md = ["# Validation sample: question texts", "",
          "Read here, enter codes in `validation_sample_review.csv`. Party and group names are masked as [GROUPE].", ""]
    for r in review.itertuples():
        md += [f"## {r.val_id}: {r.title}", "", r.question_text, ""]
    (OUT / "validation_sample_texts.md").write_text("\n".join(md), encoding="utf-8")

    s[["val_id", "qag_uid", "numero", "rubrique", "topic_detailed", "topic", "topic_source", "group"]].to_csv(
        OUT / "validation_key_DO_NOT_OPEN.csv", index=False, encoding="utf-8")

    print(f"Sample of {N} drawn with seed {SEED}; {n_masked} party/group mentions masked.")
    print("Source of proposed codes in the sample:", s["topic_source"].value_counts().to_dict())


if __name__ == "__main__":
    main()
