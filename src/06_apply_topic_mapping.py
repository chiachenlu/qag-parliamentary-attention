"""Step 06 - Validate and apply the topic classification (rules R1-R4).

STATUS: the classification files are PROPOSALS awaiting final approval. This script checks
them and reports topic counts for the WHOLE corpus only. It deliberately prints NO
group x topic table.

Coding rules (see classification/README.md):
  R1  rubrique whose label names a policy domain -> the CAP topic of that domain
  R2  rubrique whose label names a population or actor (femmes, jeunes, élus, ...) -> the
      CAP topic of the modal policy substance of its questions' titles
  R3  question-level coding for the rubrique 'outre-mer' and for missing rubriques
      (classification/question_level_recodes_proposal.csv)
  R4  territorial-status rule, applied to ALL questions: a title about the constitutional or
      institutional status, autonomy or devolution of a named territory -> 21 (CAP 2105)
Rules are applied in that order; R4 overrides R1-R3.

Outputs: data/interim/qag_topics_proposal.csv
           topic_detailed   primary code before merging rare topics (keeps 16 and 18)
           topic            analysis code (16 and 18 merged into 19)            <- primary
           topic_source     rubrique / question_level / territorial_rule
           topic_s1_overseas    S1: every 'outre-mer' question coded 21
           topic_s2_secondary   S2: question-level secondary codes used where given
           topic_s6_alt         S6: alternative codes for 'judgement' rubriques
           is_pension           S3 flag: title mentions 'retraite' or rubrique starts 'retraites'
         outputs/tables/topic_marginals_proposal.csv
         outputs/tables/territorial_rule_matches.csv
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLASS = ROOT / "classification"
TABLES = ROOT / "outputs" / "tables"

R4_TERRITORY = (r"(?:CORSE|NOUVELLE-CALÉDONIE|GUYANE|POLYNÉSIE|MARTINIQUE|GUADELOUPE|MAYOTTE|RÉUNION|WALLIS|"
                r"MARQUISES|SAINT-PIERRE|SAINT-MARTIN|SAINT-BARTH|ALSACE|BRETAGNE|PAYS BASQUE|OUTRE-MER|ULTRAMARIN)")
R4_STATUS = (r"(?:AVENIR (?:CONSTITUTIONNEL|INSTITUTIONNEL)|AUTONOMIE|STATUT|RELATIONS ENTRE L.ÉTAT ET|"
             r"COMMUNAUTÉ D.ARCHIPEL|ÉVOLUTION INSTITUTIONNELLE|DÉVOLUTION|COLLECTIVITÉ EUROPÉENNE)")


def validate(q, scheme, rmap, recode):
    valid = set(scheme["code"])
    problems = []
    keys = set(q["rubrique_key"])
    if keys - set(rmap["rubrique"]):
        problems.append(f"rubriques without a mapping: {sorted(keys - set(rmap['rubrique']))}")
    if set(rmap["rubrique"]) - keys:
        problems.append(f"mapping rows matching no rubrique (typo?): {sorted(set(rmap['rubrique']) - keys)}")
    used = set(rmap["code"]) | set(rmap["alt_code"]) | set(recode["code"]) | set(recode["secondary_code"].dropna())
    if used - valid - {"RECODE"}:
        problems.append(f"codes not in topic_scheme.csv: {sorted(used - valid - {'RECODE'})}")
    if rmap["rubrique"].duplicated().any() or recode["qag_num"].duplicated().any():
        problems.append("duplicated rows in a mapping file")
    need = set(q.loc[q["rubrique_key"].isin(rmap.loc[rmap.code == "RECODE", "rubrique"]), "numero"].astype(str))
    if need != set(recode["qag_num"]):
        problems.append(f"question-level recodes missing {sorted(need - set(recode['qag_num']))}, "
                        f"extra {sorted(set(recode['qag_num']) - need)}")
    if problems:
        raise SystemExit("CLASSIFICATION INVALID:\n- " + "\n- ".join(problems))


def main() -> None:
    q = pd.read_csv(ROOT / "data" / "processed" / "qag_clean.csv")
    scheme = pd.read_csv(CLASS / "topic_scheme.csv", dtype=str)
    rmap = pd.read_csv(CLASS / "rubrique_to_topic_proposal.csv", dtype=str, keep_default_na=False)
    recode = pd.read_csv(CLASS / "question_level_recodes_proposal.csv", dtype=str)
    q["rubrique_key"] = q["rubrique"].fillna("(missing)")
    validate(q, scheme, rmap, recode)

    to_analysis = scheme.set_index("code")["analysis_code"]
    rm = rmap.set_index("rubrique")
    rc = recode.assign(numero=recode["qag_num"].astype(int)).set_index("numero")

    # R1 / R2: rubrique level
    q["topic_detailed"] = q["rubrique_key"].map(rm["code"])
    # S6 uses the alternative code only for rubriques marked 'judgement'
    alt = rm["alt_code"].where(rm["confidence"] == "judgement", rm["code"])
    q["alt_detailed"] = q["rubrique_key"].map(alt)
    q["topic_source"] = "rubrique"
    # R3: question level
    is_rc = q["topic_detailed"] == "RECODE"
    q.loc[is_rc, "topic_detailed"] = q.loc[is_rc, "numero"].map(rc["code"])
    q.loc[is_rc, "alt_detailed"] = q.loc[is_rc, "topic_detailed"]
    q.loc[is_rc, "topic_source"] = "question_level"
    secondary = q["numero"].map(rc["secondary_code"])
    # R4: territorial-status rule on every title
    r4 = (q["title"].str.contains(R4_TERRITORY, regex=True, na=False)
          & q["title"].str.contains(R4_STATUS, regex=True, na=False))
    q.loc[r4, ["topic_detailed", "alt_detailed"]] = "21"
    q.loc[r4 & (q["topic_source"] == "rubrique"), "topic_source"] = "territorial_rule"
    q.loc[r4, ["numero", "rubrique", "title"]].to_csv(TABLES / "territorial_rule_matches.csv", index=False, encoding="utf-8")

    # analysis codes and sensitivity codings (all in analysis codes)
    q["topic"] = q["topic_detailed"].map(to_analysis)
    q["topic_s1_overseas"] = q["topic"].where(q["rubrique"] != "outre-mer", "21")
    q["topic_s2_secondary"] = secondary.fillna(q["topic_detailed"]).map(to_analysis)
    q["topic_s6_alt"] = q["alt_detailed"].map(to_analysis)
    q["is_pension"] = (q["title"].str.contains("RETRAITE", case=False, na=False)
                       | q["rubrique"].str.startswith("retraites", na=False))

    cols = ["qag_uid", "rubrique", "topic_detailed", "topic", "topic_source",
            "topic_s1_overseas", "topic_s2_secondary", "topic_s6_alt", "is_pension"]
    q[cols].to_csv(ROOT / "data" / "interim" / "qag_topics_proposal.csv", index=False, encoding="utf-8")

    labels = scheme.drop_duplicates("analysis_code").set_index("analysis_code")["label"]
    labels["19"] = "International affairs, EU, defence & trade"
    marg = pd.DataFrame({c: q[c].value_counts() for c in
                         ["topic", "topic_s1_overseas", "topic_s2_secondary", "topic_s6_alt"]}).fillna(0).astype(int)
    marg.insert(0, "label", labels)
    marg = marg.sort_values("topic", ascending=False).rename_axis("analysis_code")
    marg.to_csv(TABLES / "topic_marginals_proposal.csv", encoding="utf-8")

    print("Classification valid. Coded:", q["topic"].notna().sum(), "/", len(q))
    print("Source:", q["topic_source"].value_counts().to_dict())
    print("Territorial rule R4 matches:", int(r4.sum()), "| pension flag:", int(q["is_pension"].sum()))
    print("Questions whose topic differs under S1/S2/S6:",
          {c: int((q[c] != q["topic"]).sum()) for c in ["topic_s1_overseas", "topic_s2_secondary", "topic_s6_alt"]})
    print(marg.to_string())


if __name__ == "__main__":
    main()
