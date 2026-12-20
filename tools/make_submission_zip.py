"""Build the submission archive dist/ChiachenLu_QAG_Parliamentary_Attention.zip (no wrapper folder).

Naming convention set by the instructor: group_projecttitle.zip (individual project, so the author's name
stands in for the group).

Contents, all at the archive root:
- report.pdf: the compiled final report (report/build/report_revised.pdf, built with Tectonic from
  report/report_revised.tex; the build folder is git-ignored);
- video.mp4: the presentation video, which is never committed to Git;
- every file of the current commit (HEAD), taken from `git archive HEAD` so the bytes are exactly those of
  the repository, except the earlier report drafts in DRAFTS;
- the two Assemblée nationale raw archives, which the Licence Ouverte / Open Licence allows to be
  redistributed with attribution, plus data/raw/ATTRIBUTION.md.

Never included: the CHES and survey files, the derived survey tables, the virtual environment, the Note of
Intent, dist/ (backups, older archives) or any other git-ignored file. The tool refuses to build if
tracked files have uncommitted changes, if the report PDF is older than its source, or if anything
restricted would be added. Run from anywhere:  python tools/make_submission_zip.py
"""
import csv
import hashlib
import io
import subprocess
import tarfile
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "ChiachenLu_QAG_Parliamentary_Attention.zip"
REPORT_PDF = ROOT / "report" / "build" / "report_revised.pdf"
REPORT_SOURCES = [ROOT / "report" / "report_revised.tex", ROOT / "report" / "references.bib"]
VIDEO = ROOT / "video.mp4"
AN_FILES = ["data/raw/qag/Questions_gouvernement.json.zip", "data/raw/amo/AMO30_historique_leg16.json.zip"]
# earlier report versions: kept in the repository, left out of the submission
DRAFTS = {"report/main.tex", "report/report_draft.md", "report/policy_report.tex", "report/report_revised.md",
          "docs/report_outline.md"}
NEVER = ("data/raw/ches/", "data/raw/surveys/", ".venv/", "dist/", "Note of Intent",
         "outputs/tables/ownership_evidence_", "notebooks/project_full_outputs")
STORED = (".zip", ".mp4", ".pdf", ".png", ".joblib")  # already compressed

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


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True).stdout


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    dirty = git("status", "--porcelain", "--untracked-files=no").decode("utf-8").strip()
    if dirty:
        raise SystemExit(f"Refusing to build: tracked files have uncommitted changes:\n{dirty}")
    head = git("rev-parse", "HEAD").decode().strip()

    if not REPORT_PDF.exists():
        raise SystemExit("report/build/report_revised.pdf is missing: compile report/report_revised.tex first")
    if any(REPORT_PDF.stat().st_mtime < s.stat().st_mtime for s in REPORT_SOURCES):
        raise SystemExit("report/build/report_revised.pdf is older than its source: recompile it first")
    if not VIDEO.exists():
        raise SystemExit("video.mp4 is missing from the project root")
    if git("ls-files", "video.mp4").strip():
        raise SystemExit("video.mp4 is tracked by Git: it must not be in the repository")

    with open(ROOT / "data" / "source_manifest.csv", encoding="utf-8") as f:
        manifest = {r["file"]: r for r in csv.DictReader(f)}
    for rel in AN_FILES:
        p = ROOT / rel
        if not p.exists():
            raise SystemExit(f"{rel} is missing: run python src/01_download_data.py first")
        if sha256(p) != manifest[rel]["sha256"]:
            raise SystemExit(f"{rel} does not match the checksum in data/source_manifest.csv")

    # core.autocrlf=false: keep the exact repository bytes (no CRLF conversion on Windows)
    tar = tarfile.open(fileobj=io.BytesIO(git("-c", "core.autocrlf=false", "archive", "--format=tar", "HEAD")))
    members = [m for m in tar.getmembers() if m.isfile()]
    names = {m.name for m in members}
    missing = DRAFTS - names
    if missing:
        raise SystemExit(f"Draft paths not found in HEAD (check DRAFTS): {sorted(missing)}")
    members = [m for m in members if m.name not in DRAFTS]
    bad = [m.name for m in members if m.name.startswith(NEVER) or m.name in ("report.pdf", "video.mp4")]
    if bad:
        raise SystemExit(f"Refusing to build: files that must not be redistributed are committed: {bad}")

    rows = "\n".join(f"| `{Path(r).name}` | {manifest[r]['url']} |" for r in AN_FILES)
    OUT.parent.mkdir(exist_ok=True)
    tmp = OUT.with_suffix(".zip.part")

    def method(name: str) -> int:
        return zipfile.ZIP_STORED if name.lower().endswith(STORED) else zipfile.ZIP_DEFLATED

    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(REPORT_PDF, "report.pdf", compress_type=zipfile.ZIP_STORED)
        zf.write(VIDEO, "video.mp4", compress_type=zipfile.ZIP_STORED)
        for m in members:
            info = zipfile.ZipInfo(m.name, date_time=time.localtime(m.mtime)[:6])
            info.external_attr = 0o644 << 16
            zf.writestr(info, tar.extractfile(m).read(), compress_type=method(m.name))
        for rel in AN_FILES:
            zf.write(ROOT / rel, rel, compress_type=zipfile.ZIP_STORED)
        zf.writestr("data/raw/ATTRIBUTION.md", ATTRIBUTION.format(rows=rows))
    tmp.replace(OUT)
    size = OUT.stat().st_size / 1e6
    print(f"Wrote {OUT.relative_to(ROOT)} from commit {head[:7]}: report.pdf, video.mp4, {len(members)} "
          f"repository files ({len(DRAFTS)} drafts left out), {len(AN_FILES)} Assemblée nationale archives "
          f"+ attribution; {size:.1f} MB")


if __name__ == "__main__":
    main()
