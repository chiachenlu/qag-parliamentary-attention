"""Step 02 - Parse the raw JSON files into flat CSV tables (no cleaning decisions yet).

Inputs  (from src/01_download_data.py):
    data/raw/qag/extracted/json/*.json            one file per question
    data/raw/amo/extracted/json/acteur/*.json      one file per person
    data/raw/amo/extracted/json/organe/*.json      one file per organ (groups, ministries, ...)

Outputs (data/interim/):
    qag_parsed.csv          one row per question, all fields we may need, raw HTML text kept
    mps.csv                 one row per person who holds a 16th-legislature deputy mandate
    group_memberships.csv   one row per parliamentary-group (GP) mandate, 16th legislature
    groups.csv              one row per parliamentary group (GP organ), 16th legislature

Why a separate parsing step: the JSON is nested and some fields can be either a dict or a
list. Flattening once, without dropping anything, makes every later decision visible in
the cleaning scripts rather than hidden in the parser.
"""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
QAG_DIR = ROOT / "data" / "raw" / "qag" / "extracted" / "json"
AMO_DIR = ROOT / "data" / "raw" / "amo" / "extracted" / "json"
OUT = ROOT / "data" / "interim"


def as_list(x):
    """AN JSON stores a single child as a dict and several as a list: always return a list."""
    if x is None:
        return []
    return x if isinstance(x, list) else [x]


def text_uid(x):
    """Some 'uid' fields are {'#text': 'PA123', '@xsi:type': ...} rather than a plain string."""
    return x["#text"] if isinstance(x, dict) else x


def parse_qag() -> pd.DataFrame:
    rows = []
    for path in sorted(QAG_DIR.glob("*.json")):
        q = json.loads(path.read_text(encoding="utf-8"))["question"]
        idx = q.get("indexationAN") or {}
        analyses = [a for a in as_list((idx.get("analyses") or {}).get("analyse")) if a]
        auteur = q["auteur"]
        reponses = as_list((q.get("textesReponse") or {}).get("texteReponse"))
        rep = reponses[0] if reponses else {}
        rows.append(
            {
                "qag_uid": q["uid"],
                "numero": int(q["identifiant"]["numero"]),
                "legislature": q["identifiant"]["legislature"],
                "date_jo": (rep.get("infoJO") or {}).get("dateJO"),
                "rubrique": idx.get("rubrique"),
                "tete_analyse": idx.get("teteAnalyse"),
                "analyse": " | ".join(analyses) if analyses else None,
                "acteur_ref": auteur["identite"]["acteurRef"],
                "mandat_ref": auteur["identite"]["mandatRef"],
                "group_ref_qag": auteur["groupe"]["organeRef"],
                "group_abbr_qag": auteur["groupe"]["abrege"],
                "ministry_ref": (q.get("minInt") or {}).get("organeRef"),
                "ministry_abbr": (q.get("minInt") or {}).get("abrege"),
                "n_text_reponse": len(reponses),
                "has_texte_question": q.get("textesQuestion") is not None,
                "cloture_code": (q.get("cloture") or {}).get("codeCloture"),
                "texte_html": rep.get("texte"),
            }
        )
    return pd.DataFrame(rows).sort_values("numero").reset_index(drop=True)


def parse_amo():
    mps, memberships = [], []
    for path in AMO_DIR.glob("acteur/*.json"):
        a = json.loads(path.read_text(encoding="utf-8"))["acteur"]
        uid = text_uid(a["uid"])
        mandats = as_list(a["mandats"]["mandat"])
        deputy16 = [m for m in mandats if m["typeOrgane"] == "ASSEMBLEE" and m.get("legislature") == "16"]
        if not deputy16:
            continue  # not a deputy in the 16th legislature (senators, ministers only, etc.)
        ident = a["etatCivil"]["ident"]
        mps.append(
            {
                "acteur_ref": uid,
                "civ": ident.get("civ"),
                "prenom": ident.get("prenom"),
                "nom": ident.get("nom"),
                "first_deputy_start": min(m["dateDebut"] for m in deputy16),
                "last_deputy_end": max((m.get("dateFin") or "9999-12-31") for m in deputy16),
            }
        )
        for m in mandats:
            if m["typeOrgane"] == "GP" and m.get("legislature") == "16":
                memberships.append(
                    {
                        "acteur_ref": uid,
                        "mandat_uid": m["uid"],
                        "group_ref": m["organes"]["organeRef"],
                        "date_debut": m["dateDebut"],
                        "date_fin": m.get("dateFin"),
                        "qualite": (m.get("infosQualite") or {}).get("codeQualite"),
                    }
                )

    groups = []
    for path in AMO_DIR.glob("organe/*.json"):
        o = json.loads(path.read_text(encoding="utf-8"))["organe"]
        if o["codeType"] == "GP" and o.get("legislature") == "16":
            groups.append(
                {
                    "group_ref": text_uid(o["uid"]),
                    "group_abbr": o.get("libelleAbrev"),
                    "group_name": o.get("libelle"),
                    "date_debut": o["viMoDe"].get("dateDebut"),
                    "date_fin": o["viMoDe"].get("dateFin"),
                    "position_politique": o.get("positionPolitique"),
                }
            )
    return pd.DataFrame(mps), pd.DataFrame(memberships), pd.DataFrame(groups)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    qag = parse_qag()
    mps, memberships, groups = parse_amo()
    qag.to_csv(OUT / "qag_parsed.csv", index=False, encoding="utf-8")
    mps.to_csv(OUT / "mps.csv", index=False, encoding="utf-8")
    memberships.to_csv(OUT / "group_memberships.csv", index=False, encoding="utf-8")
    groups.sort_values("date_debut").to_csv(OUT / "groups.csv", index=False, encoding="utf-8")
    print(f"qag_parsed: {len(qag)} | mps: {len(mps)} | GP memberships: {len(memberships)} | groups: {len(groups)}")


if __name__ == "__main__":
    main()
