"""Regenerates notebooks/project.ipynb from this file (cell texts and code only, no outputs).

The notebook is the readable front end of the pipeline; the analysis code lives in src/.
Edit the cells here (or directly in the notebook) and then rebuild and execute:

    .venv/Scripts/python notebooks/build_notebook.py
    .venv/Scripts/jupyter nbconvert --to notebook --execute --inplace notebooks/project.ipynb --ExecutePreprocessor.timeout=3600

Rebuilding overwrites notebooks/project.ipynb and drops its saved outputs, so always execute it
afterwards. Requires nbformat (requirements.txt).
"""
import nbformat as nbf
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

cells = []
def md(s): cells.append(nbf.v4.new_markdown_cell(s.strip("\n")))
def code(s): cells.append(nbf.v4.new_code_cell(s.strip("\n")))

# ============================================================ 1
md(r"""
# Party attention in *Questions au Gouvernement* (16th legislature, 2022–2024)

**Data for Public Policy — final project.** This notebook runs the complete, reproducible workflow from the official open data to the final results. It calls the project's scripts in `src/` in order, displays their main outputs, and explains each methodological step. The scripts hold the code; the notebook shows what they do and what they find.

## 1. Research questions and hypotheses

**RQ1 (exploratory).** Do smaller parliamentary groups have lower topic entropy in their QAG than larger groups?
- **H1.** Smaller groups concentrate their questions on fewer policy topics, so their topic entropy is lower than that of larger groups.

**RQ2.** Does the distribution of QAG topics differ across parliamentary groups?
- **H2a.** Topic distributions differ significantly across groups.
- **H2b.** Groups give a larger share of their questions to the issues they own (11 owner–topic pairs, fixed in advance).
- **H2c.** The average topic distance between left-wing groups (LFI, SOC, ECOLO, GDR) is smaller than the average distance between left-wing and other groups.

**Primary versus exploratory.**

| Part | Status |
|---|---|
| CAP-based topic classification of the official rubriques (§6) and every test of H1–H2c on it (§7–§8) | **Primary specification** (approved before any result was computed) |
| Sensitivity analyses S1–S6 and the topic-12 diagnostic | Pre-specified robustness checks (descriptive) |
| LDA topic model (§9) and the CAP–LDA comparison (§10) | **Supplementary and exploratory**: an alternative measure of attention; it does not replace the primary results |

Hypotheses, topic definitions, owner–topic pairs and test procedures were fixed before the group-by-topic results were computed and have not been changed since. All decisions are logged in `docs/decisions_log.md`.

### How to run this notebook
- Run it from inside the project folder (any sub-folder). All paths are relative to the project root, which the first code cell finds automatically.
- **Runtime:** about 3–4 minutes with cached LDA models; about 15 minutes with `REPRODUCE_LDA = True`. The first run on a new computer also downloads about 20 MB.
- **Kernel:** the project's own environment (`.venv`), installed from `requirements.txt`. See `README.md`.
""")

# ============================================================ 2
md(r"""
## 2. Environment and setup

The cell below:
1. finds the project root and makes it the working directory, so every path is relative;
2. checks that the kernel runs the project's Python environment;
3. defines `run()`, which executes a script in a fresh Python process (exactly as from the command line) and stops the notebook if the script fails;
4. **takes a snapshot of the existing result tables**, so §11 can verify that this run reproduces them.

**Option.** `REPRODUCE_LDA = False` reuses the cached LDA fits in `outputs/lda/` (selection grid of 25 models, about 10 minutes). Set it to `True` to refit everything from scratch. All other steps are always recomputed.
""")
code(r"""
REPRODUCE_LDA = False   # True: refit all LDA models (src/13 and src/15, ~10-12 min extra)

import os, sys, time, subprocess, importlib, platform
from pathlib import Path
import numpy as np
import pandas as pd
from IPython.display import display, Markdown, Image

# 1. project root = the folder that contains src/10_rq1_entropy.py
ROOT = Path.cwd().resolve()
while not (ROOT / "src" / "10_rq1_entropy.py").exists():
    if ROOT.parent == ROOT:
        raise FileNotFoundError("Open this notebook from inside the project folder.")
    ROOT = ROOT.parent
os.chdir(ROOT)
sys.path.insert(0, str(ROOT / "src"))

# 2. environment check
in_project_env = ".venv" in Path(sys.executable).parts or os.environ.get("VIRTUAL_ENV")
print(f"Project root : {ROOT.name}/  (working directory set)")
print(f"Python       : {platform.python_version()}  ({'project .venv' if in_project_env else 'WARNING: not the project .venv'})")
import sklearn, scipy, matplotlib, spacy
print("Packages     : pandas", pd.__version__, "| numpy", np.__version__, "| scipy", scipy.__version__,
      "| scikit-learn", sklearn.__version__, "| matplotlib", matplotlib.__version__, "| spaCy", spacy.__version__)

pd.set_option("display.max_columns", 40)
pd.set_option("display.width", 200)
pd.set_option("display.max_colwidth", 120)

# 3. run a project script as a separate process
def run(script: str) -> str:
    t0 = time.time()
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
    r = subprocess.run([sys.executable, str(Path("src") / script)], cwd=ROOT, env=env,
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        print(r.stdout[-3000:]); print(r.stderr[-3000:])
        raise RuntimeError(f"{script} failed")
    print(f"src/{script}: done in {time.time() - t0:.0f} s")
    return r.stdout

def module(name: str):
    "Import a project script (file names start with a digit) to reuse its functions."
    return importlib.import_module(name)

def fig(name: str, width: int = 800):
    display(Image(filename=str(Path("outputs/figures") / name), width=width))

def show(path, n=None, round_=3, ret=False, **kw):
    "Display a result table (rounded for reading); return it only if ret=True."
    df = pd.read_csv(path, **kw)
    display(df.head(n).round(round_) if n else df.round(round_))
    return df if ret else None

# 4. snapshot of the existing results, compared with this run in section 11
SNAPSHOT_GLOBS = ["data/processed/*.csv", "classification/validation/validation_key_DO_NOT_OPEN.csv",
                  "outputs/tables/*.csv", "outputs/lda/*.csv"]
snapshot = {p.as_posix(): pd.read_csv(p, dtype=str, keep_default_na=False)
            for g in SNAPSHOT_GLOBS for p in sorted(Path().glob(g))}
print(f"Snapshot     : {len(snapshot)} existing result tables kept in memory for the final check")
""")

# ============================================================ 3
md(r"""
## 3. Data acquisition and sources

All data are public. `src/01_download_data.py` downloads only the files that are missing (so a second run is fast) and unpacks the two Assemblée nationale archives.

| Source | Content | Used for |
|---|---|---|
| Assemblée nationale open data, **Questions au Gouvernement**, 16th legislature (one JSON file per question) — https://data.assemblee-nationale.fr/travaux-parlementaires/questions/questions-au-gouvernement | rubrique, author, recorded group, date, full transcript of the exchange | topics, groups, question texts |
| Assemblée nationale open data, **AMO30** (all actors, mandates and organs, history) — https://data.assemblee-nationale.fr/acteurs/historique-des-deputes | MPs, group memberships with dates, group names and status | group size, author and group checks |
| **Chapel Hill Expert Survey 2019** (France) — https://www.chesdata.eu | party emphasis (salience) and positions, before the legislature | evidence for the ownership pairs |
| **Ipsos-Sopra Steria for France Inter**, January 2022; **Ipsos / CEVIPOF Enquête électorale 2022, wave 12**, June 2022 | "most credible candidate" per issue; NUPES vs government; top concerns by vote | evidence for the ownership pairs |

The raw files go to `data/raw/` (not version-controlled; re-downloadable).
""")
code(r"""
log = run("01_download_data.py")
# report the SHA-256 check against data/source_manifest.csv (warns if a source file has changed)
print("\n".join(l for l in log.splitlines() if "checksum" in l.lower() or "WARNING" in l or l.startswith("    data/")))
raw = Path("data/raw")
inventory = pd.DataFrame([
    {"source": "QAG questions (JSON files)", "files": len(list((raw / "qag/extracted").rglob("*.json")))},
    {"source": "AMO actors (JSON files)", "files": len(list((raw / "amo/extracted").rglob("acteur/*.json")))},
    {"source": "AMO organs (JSON files)", "files": len(list((raw / "amo/extracted").rglob("organe/*.json")))},
    {"source": "CHES 2019 + codebook", "files": len(list((raw / "ches").glob("*")))},
    {"source": "survey reports (PDF)", "files": len(list((raw / "surveys").glob("*.pdf")))},
])
display(inventory)
""")

# ============================================================ 4
md(r"""
## 4. Parsing, cleaning and merging

| Script | What it does |
|---|---|
| `02_parse_raw.py` | Flattens the JSON files into tables: one row per question (`data/interim/qag_parsed.csv`), per MP, per group membership and per group. Merge keys: `acteurRef` (PA…) for MPs and `organeRef` (PO…) for groups. |
| `03_extract_question_text.py` | Extracts the **MP's own words** from the transcript. The questioner is the person the chair names in "La parole est à M./Mme X"; the question runs until the floor passes to a minister. Heckling and ministers' interjections are separate turns and are dropped; stage directions ("(Applaudissements…)", "(M. X s'exclame.)") are removed by their wording. |
| `04_build_analysis_table.py` | Applies the cleaning decisions and writes the analysis table `data/processed/qag_clean.csv`. |

**Cleaning decisions (approved):**
- the group is the one **recorded in each question**; SOC and SOC-A are merged; non-attached MPs (NI) are excluded;
- two recorded authors are corrected with documented evidence (`data/manual/author_corrections.csv`);
- group size = seats (members + apparentés + president) on **29 June 2022**; "small" = below the median size (39.5 seats);
- left bloc = LFI, SOC, ECOLO, GDR (LIOT is not counted as left).

**Two data-quality findings fixed by general rules, not by hand:**
- the official HTML sometimes leaves an italic tag unclosed or misplaced, so stage directions are found by their wording, not by italics (this recovered, for example, 223 words of the Rwanda question QG1778);
- the official `analyse` subject line is unreliable (see §5), so it is never used.
""")
code(r"""
run("02_parse_raw.py")
run("03_extract_question_text.py")
run("04_build_analysis_table.py")

parsed = pd.read_csv("data/interim/qag_parsed.csv", dtype=str)
text = pd.read_csv("data/interim/qag_text.csv", dtype=str)
clean = pd.read_csv("data/processed/qag_clean.csv", dtype=str)
print(f"Questions parsed: {len(parsed)} | analysed after exclusions: {len(clean)}")
display(Markdown("**Extraction of the MP's question** (method and check of the author against the register)"))
display(pd.concat([text["extraction_method"].value_counts(), text["author_check"].value_counts()], axis=1).fillna(0).astype(int))
display(text["n_words"].astype(int).describe().round(0).to_frame("words per question").T)
""")
code(r"""
display(Markdown("**Documented author corrections**"))
show("data/manual/author_corrections.csv")
display(Markdown("**Exclusions** (non-attached MPs) and the four NI-recorded questions by MPs who had a group that day (reassigned only in sensitivity analysis S5)"))
show("data/processed/exclusions_log.csv")
display(Markdown("**Groups: size at the start of the legislature and number of questions**"))
groups = show("data/processed/groups.csv", ret=True)
""")
code(r"""
ex = clean.loc[clean["numero"] == "1778", ["numero", "title", "group", "n_words", "question_text"]]
display(Markdown("**Example of an extracted question** (QG1778, the case that revealed the unclosed-italics problem)"))
display(ex)
""")

# ============================================================ 5
md(r"""
## 5. Exploratory data analysis and data-quality checks

`05_quality_checks.py` checks coverage, duplicates, groups and authors, and writes the rubrique inventory used for the topic mapping. The table and chart below show the two facts that matter most for the analysis:
- **questions per seat differ a lot between groups**: QAG speaking turns are allocated among groups, and small groups get more questions per seat, which matters for interpreting RQ1;
- the sittings follow a **weekly rhythm** (about 28 questions per week), which motivates the within-week permutation design of RQ2.
""")
code(r"""
run("05_quality_checks.py")
q = clean.copy()
q["n_words"] = q["n_words"].astype(int)
per_group = (q.groupby("group").agg(questions=("qag_uid", "size"), MPs_asking=("acteur_ref", "nunique"),
                                    median_words=("n_words", "median"))
             .join(groups.set_index("group")[["size_start", "size_class", "position_politique"]]))
per_group["questions_per_seat"] = (per_group["questions"] / per_group["size_start"]).round(2)
display(per_group.sort_values("size_start", ascending=False))

iso = pd.to_datetime(q["date_jo"]).dt.isocalendar()
weeks = (iso["year"] * 100 + iso["week"])
wk = pd.DataFrame({"week": weeks, "group": q["group"]})
print(f"ISO weeks with sittings: {weeks.nunique()} | questions per week: median {weeks.value_counts().median():.0f}, "
      f"min {weeks.value_counts().min()}, max {weeks.value_counts().max()} | "
      f"weeks in which all 10 groups ask: {(wk.groupby('week')['group'].nunique() == 10).sum()}")
""")
code(r"""
import matplotlib.pyplot as plt
monthly = pd.to_datetime(q["date_jo"]).dt.to_period("M").value_counts().sort_index()
monthly = monthly.reindex(pd.period_range(monthly.index.min(), monthly.index.max(), freq="M"), fill_value=0)
fig_, ax = plt.subplots(figsize=(8, 2.6), dpi=110)
ax.plot(monthly.index.to_timestamp(), monthly.values, color="#257de0", linewidth=2)
for s in ["top", "right"]: ax.spines[s].set_visible(False)
ax.grid(axis="y", color="#e6e6e6"); ax.set_axisbelow(True)
ax.set_ylabel("Questions per month", fontsize=9); ax.tick_params(labelsize=8, colors="#666666")
ax.set_title("QAG over the legislature (zeros = parliamentary recesses; ends with the June 2024 dissolution)",
             fontsize=9, loc="left")
plt.tight_layout(); plt.show()
""")
md(r"""
**Data-quality check: the official subject line (`analyse`).** In the raw JSON, all 27 questions published on 21 June 2023 carry the same subject line ("gardes champêtres territoriaux"), although none of their transcripts mentions it and their rubriques match their titles. It is a copy-paste error in the official field, not an extraction problem. The analysis therefore never uses `analyse`; the rubrique inventory shows transcript titles instead.
""")
code(r"""
gc = parsed[parsed["analyse"].str.contains("champêtres", case=False, na=False)]
print(f"Questions with the 'gardes champêtres' subject line: {len(gc)} | publication dates: {sorted(gc['date_jo'].unique())} "
      f"| distinct rubriques among them: {gc['rubrique'].nunique()}")
mentions = text.loc[text["qag_uid"].isin(gc["qag_uid"]), "question_text"].str.contains("champêtre", case=False).sum()
print(f"Of these, transcripts that mention 'champêtre': {mentions}")
""")

# ============================================================ 6
md(r"""
## 6. CAP-based topic classification (primary) and its validation

**Why rubriques, mapped to CAP.** Every question carries an official rubrique (157 distinct values). Rubriques are too many and too uneven to compare groups, so they are mapped to **20 analysis topics** based on the Comparative Agendas Project (CAP) master codebook. The mapping is a fixed table (`classification/rubrique_to_topic_proposal.csv`), so every question with the same rubrique gets the same code.

**Coding rules, applied in order (later rules override earlier ones):**

| Rule | Applies to | Coding |
|---|---|---|
| R1 label | rubriques naming a policy domain | the CAP placement of that domain |
| R2 modal substance | rubriques naming a population or actor (*femmes, jeunes, enfants, élus…*) | the CAP placement of the most common substance among their questions' titles |
| R3 question level | the rubrique *outre-mer* and the 12 questions without a rubrique | each question coded by its substance (`question_level_recodes_proposal.csv`) |
| R4 territorial status | every question whose title names a territory **and** a status term (autonomie, statut, avenir institutionnel…) | 21 Territorial status & devolution (CAP 2105) |

**Documented deviations from CAP:**
- D1: CAP 1 split into 1A (economy) and 1B (public finances);
- D2: defence and foreign trade merged into 19;
- D3: sport and media kept in 23;
- D4: water kept in 7.

**Sensitivity codings** (columns of `data/interim/qag_topics_proposal.csv`):
- S1: every overseas question coded 21;
- S2: secondary codes of the question-level recodes;
- S3: flag for pension questions;
- S6: alternative codes for the 33 rubriques coded by judgement.
""")
code(r"""
run("06_apply_topic_mapping.py")
scheme = pd.read_csv("classification/topic_scheme.csv", dtype=str)
rmap = pd.read_csv("classification/rubrique_to_topic_proposal.csv", dtype=str, keep_default_na=False)
topics = pd.read_csv("data/interim/qag_topics_proposal.csv", dtype=str)
display(Markdown("**The 20 analysis topics** (detailed codes 16 and 18 are merged into 19)"))
display(scheme[["code", "analysis_code", "label", "cap_major"]])
print("Rubriques by rule:", rmap["rule"].value_counts().to_dict(), "| by confidence:", rmap["confidence"].value_counts().to_dict())
print("Questions by source of the code:", topics["topic_source"].value_counts().to_dict())
""")
code(r"""
display(Markdown("**Number of questions per topic (whole corpus, primary coding)**"))
marg = topics["topic"].value_counts().rename("questions").to_frame()
marg["label"] = marg.index.map(scheme.drop_duplicates("analysis_code").set_index("analysis_code")["label"])
display(marg.T)
changes = {"S1 overseas = 21": (topics["topic"] != topics["topic_s1_overseas"]).sum(),
           "S2 secondary codes": (topics["topic"] != topics["topic_s2_secondary"]).sum(),
           "S6 alternative codes": (topics["topic"] != topics["topic_s6_alt"]).sum(),
           "S3 pension questions (flag)": (topics["is_pension"] == "True").sum()}
display(Markdown("**Questions affected by each sensitivity coding**"))
display(pd.Series(changes, name="questions").to_frame().T)
display(Markdown("**Rule R4 (territorial status) matches**"))
show("outputs/tables/territorial_rule_matches.csv")
""")
md(r"""
### Validation of the classification

A random sample of **100 questions** (seed 20240609; `07_validation_sample.py`) was coded blind: the coder saw only the title and the text (party names masked), never the rubrique, the proposed topic or the group.

**The coding was AI-assisted with researcher review, not independent human coding.** An AI model proposed a code and a confidence level for each question; the researcher reviewed all 34 medium- or low-confidence cases and changed one. The 66 high-confidence codes were accepted without individual review. The final codes are in `classification/validation/validation_sample_coded.csv` (a manual input). `08_score_validation.py` compares them with the proposed classification. The coding scheme was **not** changed in response.
""")
code(r"""
run("07_validation_sample.py")
run("08_score_validation.py")
vtext = Path("outputs/tables/validation_results.md").read_text(encoding="utf-8")
display(Markdown(vtext.split("## Agreement by source")[0]))
vs = pd.read_csv("outputs/tables/validation_scored.csv", dtype=str)
display(Markdown("**Agreement by proposed topic** (topic 12, law & crime, is the least reliable category)"))
per = vs.assign(strict=vs["strict"] == "True").groupby("topic")["strict"].agg(["size", "mean"]).round(2)
display(per.sort_values("mean").T)
display(Markdown("**Disagreements**"))
display(vs.loc[vs["strict"] == "False", ["val_id", "title", "rubrique", "topic", "coder_topic", "coder_secondary", "coder_note"]])
""")

# ============================================================ 7
md(r"""
## 7. RQ1 — topic entropy and group size (primary, exploratory)

**Measure.** Shannon entropy H = −Σ p log₂ p over the 20 topics: 0 if a group asks about one topic only, log₂ 20 = 4.32 bits if it spreads evenly. 2^H is the *effective number of topics*.

**Rarefaction.** Plug-in entropy grows with the number of questions (groups ask 134 to 346), so each group is compared on **equal-sized random samples**: k = 100 questions drawn without replacement, R = 2,000 times; we report the mean and the 2.5–97.5 percentiles (variability within the observed questions, not a confidence interval).

**Tests (exact, one-sided in the direction of H1).**
- *Split test:* T = mean H (5 large groups) − mean H (5 small groups), compared with all 252 ways of labelling five groups "small".
- *Spearman's ρ* between seats and entropy, compared with all 10! orderings.

With 10 groups the smallest attainable p is 1/252 = 0.004 and power is low. RQ1 is therefore **exploratory**: a non-significant result means *no evidence of a size effect*, not evidence that there is none.
""")
code(r"""
run("10_rq1_entropy.py")
rq1 = module("10_rq1_entropy")
ent = pd.read_csv("outputs/tables/rq1_entropy_groups.csv")
display(ent[["group", "size_start", "size_class", "n_questions", "questions_per_seat", "H_rarefied", "H_p2.5",
             "H_p97.5", "effective_topics", "H_normalised"]].round(3))
fig("rq1_entropy_vs_size.png", 640)
""")
code(r"""
sens1 = show("outputs/tables/rq1_sensitivity.csv", ret=True)
fig("rq1_sensitivity.png", 760)
display(Markdown("**Monte Carlo stability** (primary specification, five other seeds)"))
show("outputs/tables/rq1_seed_stability.csv")

# transparency check: recompute the primary split test from the group table with the script's own functions
h = ent.set_index("group")["H_rarefied"]
small = sorted(ent.loc[ent["size_class"] == "small", "group"])
T, p = rq1.split_test(h, small)
print(f"Recomputed in the notebook: T = {T:.4f} bits, exact p = {p:.3f} (table: "
      f"{sens1.loc[0, 'T_large_minus_small']:.4f}, {sens1.loc[0, 'p_split']:.3f})")
""")
md(r"""
**Interpretation.**
- **H1 is not supported in the primary specification.** Large groups exceed small ones by only 0.02 bits (exact p = 0.31), and ρ is about zero. ρ is unstable across random draws because seven groups lie within about 0.05 bits of each other.
- Every group spreads its questions over 12–15 effective topics. The two most concentrated groups are ECOLO (small) and RN (large).
- The result holds in S2–S6. **S1 is the exception.** When all overseas questions count as one category, small groups with many overseas MPs (GDR 29%, LIOT 16%, SOC 12% of their questions) look concentrated. That is **territorial** concentration, not concentration on fewer **policy topics**.
- A plausible reason for the null result: QAG turns are allocated among groups, so small groups get **more questions per seat** (4.4–8.4, against 2.0–3.7 for large groups). The attention constraint behind H1 may not bind.
""")

# ============================================================ 8
md(r"""
## 8. RQ2 — topic distributions, issue ownership and agenda distances (primary)

### 8.1 Issue-ownership pairs, fixed in advance

H2b concerns **issue emphasis** in QAG (the outcome) given prior **issue ownership** (voters' perceptions). It does not concern public **salience**. The 11 pairs and their prior-evidence grades were fixed before any group × topic result was computed. `09_ownership_evidence.py` extracts the French evidence measured before the legislature:
- CHES 2019: party emphasis;
- Ipsos, January 2022: the most credible candidate on each issue;
- CEVIPOF, June 2022: whether the NUPES would do better than the government, and voters' top concerns.
""")
code(r"""
run("09_ownership_evidence.py")
rq2 = module("11_rq2_distribution")
pairs_def = pd.DataFrame(rq2.PAIRS, columns=["group", "topic", "prior_evidence_grade"])
pairs_def["topic_label"] = pairs_def["topic"].map(rq2.SHORT)
display(pairs_def)
display(Markdown("**CHES 2019, France** (salience = emphasis in the party's public stance, 0–10)"))
show("outputs/tables/ownership_evidence_ches2019.csv")
display(Markdown("**Ipsos, January 2022:** % naming each candidate the most credible on an issue"))
show("outputs/tables/ownership_evidence_ipsos_jan2022.csv")
""")
md(r"""
### 8.2 H2a and H2b

**Table.** 10 groups × 20 topics (1,926 questions).

**Within-week permutation (primary inference).**
- Group labels are shuffled only among questions asked in the same ISO week (B = 10,000).
- Each group keeps its weekly number of questions, and each week keeps its topic mix, i.e. the shared news agenda.
- This handles the sparse table (31% of cells have an expected count below 5) and the time dependence, without large-sample approximations.

**H2a.** Pearson χ² plus Cramér's V. V is reported together with its mean under the null, because sparse tables inflate V.

**H2b.**
- *Expected count:* E = n_group × n_topic / N, i.e. what the group would ask if it followed the **pooled, question-weighted corpus distribution** (which includes the group itself). It is **not** an unweighted average across groups.
- *Residual:* adjusted standardised residual r = (O − E) / √(E(1 − n_g/N)(1 − n_t/N)).
- *Inference:* one-sided within-week permutation p for each pair, with a **Holm correction across the 11 pairs**.
- *Substantive size:* the group's share minus the pooled share, in percentage points.
""")
code(r"""
run("11_rq2_distribution.py")
display(Markdown("**H2a: chi-square test by specification**"))
show("outputs/tables/rq2_h2a.csv", round_=4)
fig("rq2_residual_heatmap.png", 900)
""")
code(r"""
display(Markdown("**H2b: the 11 pairs (primary coding)**"))
pairs = pd.read_csv("outputs/tables/rq2_h2b_pairs.csv", dtype={"topic": str})
display(pairs[["group", "topic_label", "evidence_grade", "O", "E", "share_group", "share_pooled", "diff_pp", "ratio",
               "adj_residual", "p_perm_week", "p_holm", "holm_significant"]].round(3))
fig("rq2_ownership_pairs.png", 900)

# transparency check: recompute RN-immigration from the published count table with the script's functions
counts = pd.read_csv("outputs/tables/rq2_group_topic_counts.csv", index_col=0)
o = counts.to_numpy(); e = rq2.expected(o); r = rq2.adj_resid(o, e)
i, j = rq2.GROUP_ORDER.index("RN"), rq2.TOPIC_ORDER.index("9")
print(f"Recomputed in the notebook: RN-immigration O = {o[i, j]}, E = {e[i, j]:.2f}, r = {r[i, j]:.2f}")
""")
code(r"""
sens2 = pd.read_csv("outputs/tables/rq2_h2b_sensitivity.csv", dtype={"topic": str})
display(Markdown("**H2b sensitivity: Holm-adjusted p by specification** (the confirmatory test is the `Primary` column)"))
display(sens2.pivot_table(index=["group", "topic"], columns="specification", values="p_holm", sort=False).round(3))
display(Markdown("**Composition of topic 12 by rubrique:** why the RN and LR pairs depend on the classification of topic 12"))
show("outputs/tables/rq2_topic12_composition.csv", n=10)
""")
md(r"""
**Interpretation.**
- **H2a is supported but modest.** χ² = 464 (within-week p < 0.001). V = 0.16, against 0.10 expected with no association. Groups share most of their agenda, and the differences concentrate in a few cells.
- **H2b.** Four of the 11 pairs hold after Holm: ECOLO–environment (+13.5 points), RN–immigration (+7.6), GDR–welfare (+7.7) and SOC–welfare (+7.1). The prior-evidence grades track the results: 2 of the 3 strong pairs hold, against none of the 4 weak ones.
- **Narrow emphasis versus ownership of a broad domain.**
  - The GDR and SOC welfare results disappear when pension questions are excluded (S3). Their emphasis is on the 2023 pension reform, not on welfare as a whole.
  - RN–law & crime is not significant for the broad topic (Holm p = 0.10). It becomes significant when topic 12 is defined more narrowly (S6 and the topic-12 diagnostic), because RN asks few of the questions on violence against women, children and elected officials that the codebook places in topic 12.
""")
md(r"""
### 8.3 H2c — agenda distance between left-wing groups

**Distance.** The Jensen–Shannon distance (base 2) between two groups' topic distributions: 0 = identical, 1 = no topic in common.

**Statistic.** D = mean of the 24 left–other distances − mean of the 6 left–left distances; H2c predicts D > 0.

**Test.** The exact one-sided p compares the real left bloc with all 210 possible sets of four groups. Uncertainty comes from bootstrapping questions within groups. S4 recomputes the distances on equal-sized samples of 130 questions, because sampling noise inflates distances for small groups.
""")
code(r"""
run("12_rq2_distances.py")
show("outputs/tables/rq2_h2c.csv")
c1, c2 = "rq2_jsd_heatmap.png", "rq2_jsd_mds.png"
fig(c1, 520); fig(c2, 480)
""")
md(r"""
**Interpretation.**
- **H2c is not supported with the CAP measure.** D = 0.037, p = 0.12; the left bloc ranks 26th of the 210 possible four-group sets, and the bootstrap interval includes 0.
- LFI, GDR and SOC are fairly close to each other, but ECOLO, with its strong environmental focus, is far from GDR and SOC. LFI's nearest group is RE, and SOC's is LR.
- The MDS map captures only 49% of the variation in two dimensions, so it is only a rough picture.
""")

# ============================================================ 9
md(r"""
## 9. Supplementary LDA topic model (exploratory)

**Role.** An alternative, text-based measure of attention. It does **not** replace the CAP classification and is not used for the confirmatory tests.

**Preprocessing** (`docs/lda_preprocessing_proposal.md`; `src/13_lda_supplementary.py`):
- input: the MP's own words only (§4);
- spaCy `fr_core_news_sm` lemmatisation, keeping nouns, proper nouns and adjectives;
- spaCy's French stopwords plus a short list of parliamentary formulas (`src/stopwords_qag.txt`);
- `CountVectorizer(min_df=5, max_df=0.5)`.

**Choice of K, fixed before fitting and blind to groups and hypotheses.**
- Candidates K ∈ {10, 15, 20, 25, 30}, each fitted with 5 random seeds.
- *Coherence:* NPMI of each topic's top 10 words. *Stability:* similarity of topics matched across seeds.
- Rule: choose the K with the best mean rank on the two criteria; on a tie, the smaller K. Then keep the most typical seed and check interpretability.

**Cache.** Lemmatisation takes about 1.5 minutes, and the 25 fits about 5 minutes. With `REPRODUCE_LDA = False`, the notebook reuses `outputs/lda/` (and `data/interim/lda_tokens.csv`, if present).
""")
code(r"""
display(Markdown("**Parliamentary formulas removed** (`src/stopwords_qag.txt`)"))
words = [w for w in Path("src/stopwords_qag.txt").read_text(encoding="utf-8").splitlines() if w and not w.startswith("#")]
print(", ".join(words))

if REPRODUCE_LDA:
    run("13_lda_supplementary.py")
else:
    needed = ["model_selection.csv", "topics_selected.csv", "doc_topic_selected.csv", "crosstab_lda_cap.csv",
              "agreement_with_cap.csv"]
    missing = [f for f in needed if not (Path("outputs/lda") / f).exists()]
    if missing:
        print("Cached LDA outputs missing:", missing, "-> fitting from scratch")
        run("13_lda_supplementary.py")
    else:
        print("Reusing cached LDA outputs in outputs/lda/ (set REPRODUCE_LDA = True to refit).")
display(Markdown("**Model selection** (mean of 5 seeds per K)"))
show("outputs/lda/model_selection.csv")
fig("lda_model_selection.png", 820)
""")
code(r"""
display(Markdown("**Topics of the selected model (K = 15)**: labels written by the researcher after reading the top words (display only)"))
lt = pd.read_csv("outputs/lda/topics_selected.csv")
lt["prevalence_%"] = (100 * lt["prevalence"]).round(1)
display(lt[["lda_topic", "label", "prevalence_%", "coherence_npmi", "stability", "main_cap_topic", "purity", "top_words"]].round(2))
display(Markdown("**Example questions** (highest topic weight)"))
display(lt[["lda_topic", "label", "examples"]])
""")
code(r"""
display(Markdown("**Agreement with the CAP classification** (dominant LDA topic vs primary CAP topic)"))
show("outputs/lda/agreement_with_cap.csv")
fig("lda_vs_cap_heatmap.png", 900)
""")
md(r"""
**Interpretation.**
- LDA recovers the major policy areas: health, policing and justice, foreign affairs, immigration, agriculture, schools and pensions each have a high share (60–79%) of their questions in one CAP topic. Agreement is moderate (NMI 0.44 against 0.03 by chance; ARI 0.30).
- **Themes that cut across the rubriques:**
  - *cost of living and energy*: the 2022–23 inflation crisis appears as one problem;
  - *women, children and victims*: the same ambiguity met in coding topic 12;
  - *republic, extremism and liberties*: a framing around values rather than a policy area;
  - *local emergencies*: water, fires and storms.
- Pension reform forms a topic of its own, with procedural vocabulary (loi, texte, débat, majorité).
- *Government operations* has no textual counterpart.
""")

# ============================================================ 10
md(r"""
## 10. CAP–LDA robustness comparison (exploratory)

`14_lda_robustness.py` repeats H1, H2a and H2c with the **same procedures**, using two LDA-based measures:
- each question's **dominant** LDA topic (counts);
- the **full document–topic probabilities** (a group's attention = the mean distribution of its questions). This version applies only to entropy and distances, because χ² and residuals need counts.

Entropy is also **normalised**, H / log₂(number of topics), because CAP has 20 topics and LDA 15.

**H2b.** Only owner–topic pairs with a clear CAP–LDA counterpart are assessed. The counterpart was **defined before any group-level LDA result** (`classification/lda_cap_correspondence.csv`): an LDA topic with the same policy domain and at least 50% of its dominant questions in the CAP topic. Five pairs have no counterpart. They are *not assessable*, which is not evidence against them.

`15_lda_model_sensitivity.py` repeats H1 and H2c for all 25 models of the selection grid. These are **refits on the same texts and preprocessing, not independent replications**: they only show whether a result depends on one particular fit.
""")
code(r"""
display(Markdown("**CAP–LDA correspondence, fixed before group-level LDA results**"))
show("classification/lda_cap_correspondence.csv")
run("14_lda_robustness.py")
if REPRODUCE_LDA or not Path("outputs/tables/lda_model_sensitivity.csv").exists():
    run("15_lda_model_sensitivity.py")
else:
    print("Reusing cached outputs/tables/lda_model_sensitivity.csv (set REPRODUCE_LDA = True to refit the 25 models).")
display(Markdown("**Robustness table**"))
rob = pd.read_csv("outputs/tables/lda_robustness.csv")
display(rob)
""")
code(r"""
fig("lda_robustness_entropy.png", 700)
display(Markdown("**H2b (exploratory): the six corresponding pairs**, LDA versus CAP"))
show("outputs/tables/lda_robustness_h2b.csv")
ms = pd.read_csv("outputs/tables/lda_model_sensitivity.csv")
display(Markdown("**All 25 LDA fits** (share of fits with one-sided p < 0.05; refits, not independent replications)"))
display(pd.DataFrame({
    "H1 split test": [(ms["H1_p_split"] < .05).mean()],
    "H2c, dominant topics": [(ms["H2c_p_dominant"] < .05).mean()],
    "H2c, probabilities": [(ms["H2c_p_prob"] < .05).mean()]}, index=["share p < 0.05"]).round(2))
display(Markdown("**What drives H2c under LDA:** share of each group's questions on the LDA pension-reform topic (%)"))
sh = pd.read_csv("outputs/tables/lda_robustness_group_topic_shares_pct.csv", index_col=0)
display(sh[[c for c in sh.columns if c.startswith(("T14 ", "T8 "))]].T)
""")
md(r"""
**Interpretation.**
- **Robust to the measure:**
  - H1 is not supported under any measure;
  - H2a holds with a similar, modest effect size;
  - RN–immigration and the GDR and SOC pension emphasis hold.
- **Measurement-dependent:**
  - RN–crime is significant only for the narrower LDA policing-and-justice topic;
  - LFI stands out on the pension-reform topic but not on welfare as a whole;
  - **H2c is supported with LDA but not with CAP.**
- **Three reasons for the H2c divergence.** One cannot be separated from a shared agenda with these data.
  1. Pension reform is a topic of its own in LDA, and the four left groups give it 9–18% of their questions, against 1–8% for the others. CAP folds pensions into welfare, and CAP without pensions (S3) moves further away from H2c.
  2. Environment is broader in LDA. ECOLO's main topic is also prominent for RE and DEM, so ECOLO's distinctiveness, which pulls the CAP left bloc apart, is diluted.
  3. Shared political vocabulary can make the left look closer in a word-based measure.
""")

# ============================================================ 11
md(r"""
## 11. Reproducibility check: does this run match the existing outputs?

Every result table that existed before this run (§2 snapshot) is compared with the newly written version:
- numbers are compared with a relative tolerance of 1e-9, which allows the last-digit differences possible across operating systems;
- text is compared exactly.

Tables that this run did not rewrite (the cached LDA fits when `REPRODUCE_LDA = False`) are compared too: they must be unchanged.
On a fresh copy without earlier results there is nothing to compare, and the cell says so.
""")
code(r"""
def same(a: pd.DataFrame, b: pd.DataFrame) -> bool:
    if a.shape != b.shape or list(a.columns) != list(b.columns):
        return False
    for c in a.columns:
        x, y = a[c], b[c]
        xn, yn = pd.to_numeric(x, errors="coerce"), pd.to_numeric(y, errors="coerce")
        numeric = xn.notna() & yn.notna()
        if not (x[~numeric] == y[~numeric]).all():
            return False
        if numeric.any() and not np.allclose(xn[numeric], yn[numeric], rtol=1e-9, atol=1e-12):
            return False
    return True

rows = []
for path, before in snapshot.items():
    after = pd.read_csv(path, dtype=str, keep_default_na=False)
    rows.append({"table": path, "rows": len(after), "matches_previous_output": same(before, after)})
check = pd.DataFrame(rows, columns=["table", "rows", "matches_previous_output"])
new = sorted({p.as_posix() for g in SNAPSHOT_GLOBS for p in Path().glob(g)} - set(snapshot))
if check.empty:
    # fresh copy of the project: nothing to compare with
    print(f"No earlier result tables existed, so there is nothing to compare: this run created {len(new)} tables.")
    print("To check reproducibility, run the notebook a second time, or compare with the tables in the submitted project.")
else:
    print(f"{check['matches_previous_output'].sum()} of {len(check)} tables reproduced"
          + (f"; {len(new)} new tables (no earlier version to compare): {new}" if new else ""))
    display(check[~check["matches_previous_output"]] if (~check["matches_previous_output"]).any()
            else Markdown("**All result tables are reproduced.**"))
""")

md(r"""
## 12. Summary of findings and methodological limitations

### Findings
1. **A shared agenda.** All groups spread their questions over 12–15 effective topics. Group distributions differ significantly but modestly (V = 0.16 against 0.10 under the null).
2. **No evidence that small groups specialise (H1).** The result is robust to the topic measure but rests on only 10 groups, so it is not evidence that no relationship exists. Small groups get more questions per seat. Their only visible concentration is territorial (overseas), not concentration on fewer policy topics.
3. **Selective emphasis (H2b).** The clearest cases are ECOLO–environment and RN–immigration, which hold under every specification and measure. The left's welfare emphasis is specific to the 2023 pension reform. RN emphasises policing and order rather than the whole law-and-crime domain.
4. **Left-bloc similarity (H2c) depends on the measure.** Not supported with CAP; supported with LDA, mainly because of pension reform, the broader LDA environment topic and possibly shared vocabulary.
5. **Methodological contribution.** Conclusions about issue ownership and ideological agenda similarity depend partly on how attention is measured and how finely topics are defined.

### Limitations
- **Power:** only 10 groups, so RQ1 is exploratory and the exact tests have low power.
- **Clustering:** repeated questions by the same MP (up to 15) are not modelled; the within-week permutation handles only the shared weekly agenda.
- **Classification:** law & crime is the least reliable topic (62% agreement in validation), and the validation is AI-assisted with researcher review rather than independent human coding.
- **Baseline:** the pooled baseline for H2b gives RE, which asks 18% of all questions, the most weight.
- **Inference:** the sensitivity analyses are descriptive and not corrected across specifications. The LDA analyses are exploratory, and word-based topics mix agenda and wording.
- **Scope:** one legislature, cut short by the 2024 dissolution and dominated by the 2023 pension reform.
""")

nb = nbf.v4.new_notebook()
nb["cells"] = cells
nb["metadata"] = {"kernelspec": {"display_name": "Python 3 (project .venv)", "language": "python", "name": "python3"},
                  "language_info": {"name": "python"}}
(ROOT / "notebooks").mkdir(exist_ok=True)
nbf.write(nb, ROOT / "notebooks" / "project.ipynb")
print("written", len(cells), "cells")
