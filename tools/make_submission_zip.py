"""Build the submission archive dist/finalproject_submission.zip.

Contents:
- every file Git tracks or would track (git ls-files --cached --others --exclude-standard), so nothing
  that .gitignore excludes (virtual environment, raw data, caches, credentials, the note of intent) is added;
- the two Assemblée nationale raw archives, which the Licence Ouverte / Open Licence allows to be
  redistributed with attribution, plus data/raw/ATTRIBUTION.md;
- never the CHES or survey files (no licence allowing redistribution; see README).

The two archives are checked against data/source_manifest.csv before they are added.
Run from anywhere:  python tools/make_submission_zip.py
"""
import csv
import hashlib
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "finalproject_submission.zip"
PREFIX = "finalproject/"
AN_FILES = ["data/raw/qag/Questions_gouvernement.json.zip", "data/raw/amo/AMO30_historique_leg16.json.zip"]
NEVER = ("data/raw/ches/", "data/raw/surveys/", ".venv/", "Note of Intent")

ATTRIBUTION = """# Attribution: Assemblée nationale open data

This folder contains two unmodified archives published by the Assemblée nationale:

| File | Source URL |
|---|---|
{rows}

Source: Assemblée nationale, data.assemblee-nationale.fr, open data of the 16th legislature,
downloaded on 19 December 2026 (UTC). Reused under the Licence Ouverte / Open Licence (Etalab).
The files are redistributed unchanged; their SHA-256 checksums are in data/source_manifest.csv.

The other raw files used by the project (CHES 2019 and two survey reports) are not included because no licence
allowing redistribution was found. Download them with `python src/01_download_data.py` (see README.md).
"""


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    listed = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
                            cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8").split("\0")
    files = sorted({f for f in listed if f and (ROOT / f).is_file()})
    bad = [f for f in files if f.startswith(NEVER)]
    if bad:
        raise SystemExit(f"Refusing to build: files that must not be redistributed are listed: {bad}")

    with open(ROOT / "data" / "source_manifest.csv", encoding="utf-8") as f:
        manifest = {r["file"]: r for r in csv.DictReader(f)}
    for rel in AN_FILES:
        p = ROOT / rel
        if not p.exists():
            raise SystemExit(f"{rel} is missing: run python src/01_download_data.py first")
        if sha256(p) != manifest[rel]["sha256"]:
            raise SystemExit(f"{rel} does not match the checksum in data/source_manifest.csv")

    rows = "\n".join(f"| `{Path(r).name}` | {manifest[r]['url']} |" for r in AN_FILES)
    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in files:
            zf.write(ROOT / rel, PREFIX + rel)
        for rel in AN_FILES:
            zf.write(ROOT / rel, PREFIX + rel)
        zf.writestr(PREFIX + "data/raw/ATTRIBUTION.md", ATTRIBUTION.format(rows=rows))
    size = OUT.stat().st_size / 1e6
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(files)} project files + {len(AN_FILES)} Assemblée nationale "
          f"archives + attribution, {size:.1f} MB")


if __name__ == "__main__":
    main()
