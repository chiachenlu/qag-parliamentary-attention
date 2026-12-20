"""Step 09 - French evidence for the issue-ownership expectations (H2b), all measured
BEFORE or AT THE START of the 16th legislature. Nothing here uses QAG data.

Three sources, three different concepts (see classification/issue_ownership_proposal.md):
  A. PARTY EMPHASIS (expert-judged salience of an issue in each party's public stance):
     Chapel Hill Expert Survey 2019 (CHES), French parties.
  B. ISSUE OWNERSHIP, competence dimension (voters' judgement of who is most credible):
     Ipsos-Sopra Steria for France Inter, 18-19 January 2022, n = 1,067:
     "Lequel de ces candidats à l'élection présidentielle est selon vous le plus crédible sur
     chacun des enjeux suivants ?"
     + Ipsos/CEVIPOF/Fondation Jean-Jaurès/Le Monde, Enquête électorale 2022 wave 12,
     3-6 June 2022, n = 10,826: would the NUPES do better or worse than the government?
  C. PUBLIC ISSUE SALIENCE (what voters find most worrying), by legislative vote intention:
     same CEVIPOF wave 12: "Parmi les enjeux suivants, quels sont les trois qui vous
     préoccupent le plus quand vous pensez à la situation du pays ?"

Numbers are read programmatically from the stored files (data/raw/ches, data/raw/surveys)
and checked (shares per issue must sum to ~100), so the transcription is reproducible.

Outputs: outputs/tables/ownership_evidence_{ches2019,ipsos_jan2022,cevipof_june2022}.csv
"""

import re
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
TABLES = ROOT / "outputs" / "tables"

# CHES party -> 16th-legislature group (GDR's core is the PCF; HOR and LIOT did not exist / are not parties)
CHES_GROUP = {"FI": "LFI", "PS": "SOC", "PCF": "GDR", "EELV": "ECOLO", "LR": "LR", "RN": "RN",
              "LREM": "RE", "MoDem": "DEM"}


def ches() -> pd.DataFrame:
    d = pd.read_csv(RAW / "ches" / "CHES2019V3.csv")
    f = d[d["country"] == 6].copy()  # 6 = France (CHES 2019 codebook)
    f = f[f["party"].isin(CHES_GROUP)]
    f.insert(1, "group_16th", f["party"].map(CHES_GROUP))
    cols = ["party", "group_16th",
            # salience 0-10 ("relative salience ... in the party's public stance in 2019")
            "immigrate_salience", "redist_salience", "enviro_salience", "lrecon_salience", "galtan_salience",
            # positions 0-10 (no salience item exists for these dimensions in CHES 2019)
            "civlib_laworder", "spendvtax", "immigrate_policy", "redistribution", "environment"]
    return f[cols].round(2).sort_values("group_16th")


def pdf_page(path: Path, page: int) -> str:
    return " ".join((PdfReader(path).pages[page - 1].extract_text() or "").split())


def ipsos_jan2022() -> pd.DataFrame:
    """Page 9: national sample, 9 answer series x 12 issues, printed series by series."""
    text = pdf_page(RAW / "surveys" / "ipsos_franceinter_enjeux_janvier2022.pdf", 9)
    body = text.split("(base: Ensemble de l’échantillon)")[1]
    nums = [int(x) for x in re.findall(r"\b\d+\b", body.split("L’épidémie")[0])][:-1]  # last = page number
    issues = ["Covid-19", "Système de santé", "Système scolaire", "Déficits publics et dette", "Retraites",
              "Chômage", "Environnement", "Inégalités sociales", "Pouvoir d'achat", "Terrorisme",
              "Délinquance", "Immigration"]
    series = ["Mélenchon (LFI)", "Hidalgo (PS)", "Taubira", "Jadot (EELV)", "Macron (LREM)",
              "Pécresse (LR)", "Le Pen (RN)", "Zemmour (Reconquête)", "Aucun"]
    assert len(nums) == len(issues) * len(series), f"unexpected number count {len(nums)}"
    t = pd.DataFrame([nums[i * 12:(i + 1) * 12] for i in range(9)], index=series, columns=issues).T
    assert t.sum(axis=1).between(97, 103).all(), "shares do not sum to ~100: decoding error"
    return t


def cevipof_june2022() -> tuple[pd.DataFrame, pd.DataFrame]:
    path = RAW / "surveys" / "ipsos_cevipof_enef2022_vague12_juin2022.pdf"
    # page 6: concerns by 1st-round legislative vote intention
    p6 = pdf_page(path, 6)
    rows = re.findall(r"([A-ZÉL][^\d]+?) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+)", p6.split("Reconquête !")[1])
    sal = pd.DataFrame([[n.strip(), *map(int, v)] for n, *v in rows],
                       columns=["issue", "all", "NUPES", "Ensemble", "LR-UDI-DVD", "RN", "Reconquête"])
    # page 37: NUPES vs government, % better / % worse (first two numbers = whole sample)
    p37 = pdf_page(path, 37).split("Reconquête !")[1]
    rows = re.findall(r"([A-ZÉL][^\d]+?) ((?:\d+ ){11}\d+)", p37)
    nup = pd.DataFrame([[n.strip(), *map(int, v.split()[:2])] for n, v in rows],
                       columns=["domain", "nupes_better", "nupes_worse"])
    nup["net"] = nup["nupes_better"] - nup["nupes_worse"]
    return sal, nup.sort_values("net", ascending=False)


def main() -> None:
    c = ches()
    c.to_csv(TABLES / "ownership_evidence_ches2019.csv", index=False, encoding="utf-8")
    i = ipsos_jan2022()
    i.to_csv(TABLES / "ownership_evidence_ipsos_jan2022.csv", encoding="utf-8")
    sal, nup = cevipof_june2022()
    sal.to_csv(TABLES / "ownership_evidence_cevipof_june2022_salience.csv", index=False, encoding="utf-8")
    nup.to_csv(TABLES / "ownership_evidence_cevipof_june2022_nupes.csv", index=False, encoding="utf-8")
    pd.set_option("display.width", 200)
    print("A. CHES 2019 (0-10)\n", c.to_string(index=False), "\n")
    print("B1. Ipsos Jan 2022, most credible candidate (%)\n", i.to_string(), "\n")
    print("B2. CEVIPOF June 2022, NUPES vs government (%)\n", nup.to_string(index=False), "\n")
    print("C. CEVIPOF June 2022, top-3 concerns by vote intention (%)\n", sal.to_string(index=False))


if __name__ == "__main__":
    main()
