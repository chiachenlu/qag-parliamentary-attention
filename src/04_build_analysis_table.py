"""Step 04 - Clean, merge and build the analysis-ready tables.

Inputs:  data/interim/{qag_parsed, qag_text, mps, group_memberships, groups}.csv
         data/manual/author_corrections.csv   (2 documented recording errors)
Outputs: data/processed/qag_clean.csv         one row per retained question (no HTML)
         data/processed/groups.csv            one row per analysed parliamentary group
         data/processed/exclusions_log.csv    every dropped question and why
         data/processed/group_discrepancies.csv  questions whose recorded group differs
                                                 from AMO membership on the question date

Decisions applied here (see docs/decisions_log.md for the justification of each):
  D1  Author corrections from data/manual/author_corrections.csv.
  D2  The group is the one recorded IN THE QUESTION (group at the time of asking).
  D3  SOC (PO800496, until 2023-10-18) and SOC-A (PO830170, from 2023-10-19) are merged
      into one Socialist group: same group, re-registered when it left the NUPES label.
  D4  Questions by non-attached MPs (NI) are excluded: NI is not a group.
  D5  Group size = number of deputies (members + apparentés + president) in the group on
      2022-06-29, the first day the groups of the 16th legislature existed.
  D6  Left bloc = LFI, SOC, ECOLO, GDR. LIOT is not left.
  D7  Questions without a rubrique are kept here (flagged); how they are classified is
      decided in the rubrique mapping (classification/), not in this script.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INTERIM = ROOT / "data" / "interim"
MANUAL = ROOT / "data" / "manual"
OUT = ROOT / "data" / "processed"

SIZE_DATE = "2022-06-29"
SOC_REFS = {"PO800496": "PO800496", "PO830170": "PO800496"}  # D3: SOC-A -> SOC
NI_REF = "PO793087"
LABELS = {  # short, stable labels for tables and figures
    "PO800538": "RE", "PO800520": "RN", "PO800490": "LFI", "PO800508": "LR",
    "PO800484": "DEM", "PO800496": "SOC", "PO800514": "HOR", "PO800526": "ECOLO",
    "PO800502": "GDR", "PO800532": "LIOT", NI_REF: "NI",
}
LEFT = {"LFI", "SOC", "ECOLO", "GDR"}  # D6


def active_on(memberships: pd.DataFrame, date: str) -> pd.Series:
    end = memberships["date_fin"].fillna("9999-12-31")
    return (memberships["date_debut"] <= date) & (end >= date)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    qag = pd.read_csv(INTERIM / "qag_parsed.csv")
    text = pd.read_csv(INTERIM / "qag_text.csv")
    mps = pd.read_csv(INTERIM / "mps.csv")
    mem = pd.read_csv(INTERIM / "group_memberships.csv")
    groups = pd.read_csv(INTERIM / "groups.csv")
    corr = pd.read_csv(MANUAL / "author_corrections.csv")

    df = qag.merge(text, on="qag_uid", how="left", validate="one_to_one")

    # D1 - author corrections
    df["author_corrected"] = df["qag_uid"].isin(corr["qag_uid"])
    c = corr.set_index("qag_uid")
    for uid in c.index:
        df.loc[df.qag_uid == uid, "acteur_ref"] = c.loc[uid, "corrected_acteur_ref"]
        df.loc[df.qag_uid == uid, "group_ref_qag"] = c.loc[uid, "corrected_group_ref"]

    # D2 - documentation of the recorded group vs AMO membership on the question date
    m = df[["qag_uid", "acteur_ref", "date_jo", "group_ref_qag"]].merge(mem, on="acteur_ref")
    m = m[(m["date_debut"] <= m["date_jo"]) & (m["date_fin"].fillna("9999-12-31") >= m["date_jo"])]
    amo_groups = m.groupby("qag_uid")["group_ref"].agg(lambda s: "|".join(sorted(set(s))))
    df["group_ref_amo"] = df["qag_uid"].map(amo_groups)
    df["group_matches_amo"] = [
        isinstance(a, str) and g in a.split("|") for g, a in zip(df["group_ref_qag"], df["group_ref_amo"])
    ]
    df[~df["group_matches_amo"]][
        ["qag_uid", "date_jo", "acteur_ref", "group_ref_qag", "group_abbr_qag", "group_ref_amo"]
    ].to_csv(OUT / "group_discrepancies.csv", index=False, encoding="utf-8")

    # D3 - harmonised group id and label
    df["group_ref"] = df["group_ref_qag"].replace(SOC_REFS)
    df["group"] = df["group_ref"].map(LABELS)

    # D4 - exclusions (logged, with the AMO group on that date so discrepancies stay visible)
    excl = df[df["group"] == "NI"].assign(reason="non-attached MP (NI): not a parliamentary group")
    excl = excl.merge(mps[["acteur_ref", "prenom", "nom"]], on="acteur_ref", how="left")
    df = df[df["group"] != "NI"].copy()

    # D5 - group size at the start of the legislature + D6 left bloc + political position
    start = mem[active_on(mem, SIZE_DATE)].drop_duplicates("acteur_ref")
    start = start.assign(group_ref=start["group_ref"].replace(SOC_REFS))
    size = start.groupby("group_ref")["acteur_ref"].nunique().rename("size_start")
    g = groups[groups["group_ref"].isin(LABELS) & (groups["group_ref"] != "PO830170")].copy()
    g["group"] = g["group_ref"].map(LABELS)
    g = g[g["group"] != "NI"].merge(size, left_on="group_ref", right_index=True, how="left")
    g["left_bloc"] = g["group"].isin(LEFT)
    median_size = g["size_start"].median()
    g["size_class"] = (g["size_start"] < median_size).map({True: "small", False: "large"})
    g["n_questions"] = g["group"].map(df["group"].value_counts())
    g = g[["group", "group_ref", "group_name", "position_politique", "left_bloc",
           "size_start", "size_class", "n_questions"]].sort_values("size_start", ascending=False)
    g.to_csv(OUT / "groups.csv", index=False, encoding="utf-8")

    df = df.merge(g[["group", "position_politique", "left_bloc", "size_start", "size_class"]], on="group")
    df = df.merge(mps[["acteur_ref", "civ", "prenom", "nom"]], on="acteur_ref", how="left", validate="many_to_one")
    df["has_rubrique"] = df["rubrique"].notna()  # D7
    df["year"] = df["date_jo"].str[:4].astype(int)

    cols = [
        "qag_uid", "numero", "date_jo", "year", "acteur_ref", "civ", "prenom", "nom",
        "group", "group_ref", "position_politique", "left_bloc", "size_start", "size_class",
        "rubrique", "has_rubrique", "analyse", "title", "ministry_abbr",
        "question_text", "n_words", "extraction_method", "author_check", "author_corrected",
        "group_abbr_qag", "group_ref_amo", "group_matches_amo",
    ]
    df[cols].sort_values("numero").to_csv(OUT / "qag_clean.csv", index=False, encoding="utf-8")
    excl["amo_group_on_date"] = excl["group_ref_amo"].map(lambda r: LABELS.get(r, r))
    excl[["qag_uid", "date_jo", "acteur_ref", "prenom", "nom", "group_abbr_qag", "amo_group_on_date",
          "rubrique", "reason"]].merge(mps[["acteur_ref"]], on="acteur_ref").to_csv(
        OUT / "exclusions_log.csv", index=False, encoding="utf-8"
    )

    print(f"retained: {len(df)} | excluded: {len(excl)} | corrected authors: {df['author_corrected'].sum()}")
    print(f"recorded group differs from AMO on question date: retained {(~df['group_matches_amo']).sum()}, "
          f"excluded {(~excl['group_matches_amo']).sum()} (see exclusions_log.csv)")
    print(f"median group size (start): {median_size}")
    print(g.to_string(index=False))


if __name__ == "__main__":
    main()
