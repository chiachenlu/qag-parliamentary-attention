"""Download the raw data used in the project.

Sources:
- Questions au Gouvernement (QAG), 16th legislature snapshot, one JSON file per question
  https://data.assemblee-nationale.fr/travaux-parlementaires/questions/questions-au-gouvernement
- AMO30: all actors, mandates and organs (history), 16th legislature snapshot
  https://data.assemblee-nationale.fr/acteurs/historique-des-deputes
- Chapel Hill Expert Survey 2019 (party-level means) and its codebook: https://www.chesdata.eu
- Survey reports used as issue-ownership evidence (src/09):
    Ipsos-Sopra Steria for France Inter, January 2022
    Ipsos / CEVIPOF / Fondation Jean-Jaurès / Le Monde, Enquête électorale 2022, wave 12 (June 2022)

Files that already exist are not downloaded again.

Source manifest: data/source_manifest.csv records, for every downloaded file, its source URL,
SHA-256 checksum, size, download date (UTC; the file's modification time when first recorded)
and licence status. On every run the checksums are recomputed and compared with the manifest:
a mismatch means the source file has changed since the analysis was run, and is reported loudly.
The manifest is written only if it does not exist yet, or with --update-manifest.

Run from the project root:  python src/01_download_data.py [--update-manifest]
"""

import csv
import hashlib
import sys
import time
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
AN = "https://data.assemblee-nationale.fr/static/openData/repository/16"
CHES = "https://github.com/chesdata/chesdata.github.io/releases/download/ches-europe"

ZIPPED = {  # folder: (url, local file name) -> extracted into <folder>/extracted
    "qag": (f"{AN}/questions/questions_gouvernement/Questions_gouvernement.json.zip",
            "Questions_gouvernement.json.zip"),
    "amo": (f"{AN}/amo/tous_acteurs_mandats_organes_xi_legislature/"
            "AMO30_tous_acteurs_tous_mandats_tous_organes_historique.json.zip",
            "AMO30_historique_leg16.json.zip"),
}
FILES = {  # local path: url
    "ches/CHES2019V3.csv": f"{CHES}/CHES2019V3.csv",
    "ches/2019_CHES_codebook.pdf": f"{CHES}/2019_CHES_codebook.pdf",
    "surveys/ipsos_franceinter_enjeux_janvier2022.pdf":
        "https://www.ipsos.com/sites/default/files/ct/news/documents/2022-01/"
        "Enquete%20Ipsos-France%20Inter%20-%20Thematiques%20de%20campagne%20-%20Janvier%202022.pdf",
    "surveys/ipsos_cevipof_enef2022_vague12_juin2022.pdf":
        "https://www.sciencespo.fr/cevipof/sites/sciencespo.fr.cevipof/files/"
        "Enque%CC%82te%20e%CC%81lectorale%202022%20vague%2012%20-%20juin%202022.pdf",
}


MANIFEST = ROOT / "data" / "source_manifest.csv"
AN_LICENCE = ("Licence Ouverte / Open Licence (Etalab); redistribution allowed with attribution",
              "yes (with attribution: Assemblée nationale)")
NO_TERMS = "no licence stated by the publisher", "no: download with src/01 instead"
META = {  # file relative to data/raw -> (used by, licence as found, include raw file in submission?)
    "qag/Questions_gouvernement.json.zip": ("src/02-04 (questions)",) + AN_LICENCE,
    "amo/AMO30_historique_leg16.json.zip": ("src/02-04 (MPs, groups)",) + AN_LICENCE,
    "ches/CHES2019V3.csv": ("src/09 (ownership evidence)",) + NO_TERMS,
    "ches/2019_CHES_codebook.pdf": ("documentation",) + NO_TERMS,
    "surveys/ipsos_franceinter_enjeux_janvier2022.pdf": (
        "src/09 (ownership evidence)",
        "Ipsos legal notice: poll results reusable with attribution, but a general clause forbids reproduction",
        "no: cite and link; download with src/01"),
    "surveys/ipsos_cevipof_enef2022_vague12_juin2022.pdf": (
        "src/09 (ownership evidence)", "terms not found (Sciences Po pages unreachable)",
        "no: cite and link; download with src/01"),
}
# downloaded by hand during exploration, not used by any script; recorded for completeness
UNUSED = {"surveys/fondapol_presidentielle_de_crises_avril2022.pdf": (
    "https://www.fondapol.org/app/uploads/2022/04/fondapol-enquete-2022-presidentielle-de-crises-04-2022.pdf",
    "not used", "Fondapol legal notice: all rights reserved", "no")}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def manifest_rows(urls: dict) -> list[dict]:
    rows = []
    for rel, url in urls.items():
        p = RAW / rel
        used, lic, redis = META[rel]
        rows.append({"file": f"data/raw/{rel}", "url": url, "sha256": sha256(p), "size_bytes": p.stat().st_size,
                     "downloaded_utc": datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).strftime("%Y-%m-%d %H:%M"),
                     "used_by": used, "licence": lic, "redistribute_raw_file": redis})
    for rel, (url, used, lic, redis) in UNUSED.items():
        p = RAW / rel
        if p.exists():
            rows.append({"file": f"data/raw/{rel}", "url": url, "sha256": sha256(p), "size_bytes": p.stat().st_size,
                         "downloaded_utc": datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).strftime("%Y-%m-%d %H:%M"),
                         "used_by": used, "licence": lic, "redistribute_raw_file": redis})
    return rows


def check_manifest(urls: dict, update: bool) -> None:
    rows = manifest_rows(urls)
    if update or not MANIFEST.exists():
        with open(MANIFEST, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"Source manifest written: {MANIFEST.relative_to(ROOT)} ({len(rows)} files)")
        return
    with open(MANIFEST, encoding="utf-8") as f:
        recorded = {r["file"]: r["sha256"] for r in csv.DictReader(f)}
    bad = [r["file"] for r in rows if r["file"] in recorded and recorded[r["file"]] != r["sha256"]]
    new = [r["file"] for r in rows if r["file"] not in recorded]
    if bad:
        print("WARNING: these source files differ from the versions the analysis used "
              "(checksums in data/source_manifest.csv); results may not be reproduced exactly:")
        for b in bad:
            print("   ", b)
    else:
        print(f"Source checksums: all {len(rows) - len(new)} files match data/source_manifest.csv")
    if new:
        print("Files not in the manifest (run with --update-manifest to record them):", new)


def fetch(url: str, target: Path, attempts: int = 3) -> None:
    """Download url to target unless target already exists and is not empty.

    The file is written to target.part and renamed only when complete, so an interrupted
    download never leaves a truncated file that later runs would mistake for a finished one."""
    if target.exists() and target.stat().st_size > 0:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_name(target.name + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research data download)"})
    for attempt in range(1, attempts + 1):
        print(f"Downloading {url}" + (f" (attempt {attempt})" if attempt > 1 else ""))
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
                expected = r.headers.get("Content-Length")
            if not data or (expected and int(expected) != len(data)):
                raise IOError(f"incomplete download: {len(data)} of {expected} bytes")
            tmp.write_bytes(data)
            tmp.replace(target)
            return
        except Exception as err:  # network errors, timeouts, incomplete bodies
            tmp.unlink(missing_ok=True)
            print(f"    failed: {err}")
            if attempt == attempts:
                raise
            time.sleep(5 * attempt)


def main() -> None:
    urls = {}
    for folder, (url, filename) in ZIPPED.items():
        urls[f"{folder}/{filename}"] = url
        zip_path = RAW / folder / filename
        fetch(url, zip_path)
        with zipfile.ZipFile(zip_path) as zf:
            zf.extractall(RAW / folder / "extracted")
            print(f"{folder}: {len(zf.namelist())} files extracted")
    for rel, url in FILES.items():
        fetch(url, RAW / rel)
        urls[rel] = url
        print(f"{rel}: ok")
    check_manifest(urls, update="--update-manifest" in sys.argv)


if __name__ == "__main__":
    main()
