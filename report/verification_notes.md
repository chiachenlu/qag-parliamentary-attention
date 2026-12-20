# Verification notes for the report (before the final version)

This file records what was checked for the LaTeX version of the report (`report/main.tex`, `report/references.bib`) and what was changed relative to the first Markdown draft (`report/report_draft.md`, kept unchanged). No research result or approved methodological decision was changed.

## 1. Allocation of QAG: primary sources

| Rule | Primary source | Exact wording |
|---|---|---|
| At least one sitting a week for questions | Constitution, art. 48, last paragraph (text read in the Assemblée nationale's edition of the Constitution, PDF from `assemblee-nationale.fr/dyn/16/divers/texte_reference/01_constitution`) | « Une séance par semaine au moins, y compris pendant les sessions extraordinaires prévues à l'article 29, est réservée par priorité aux questions des membres du Parlement et aux réponses du Gouvernement. » |
| The Conférence des présidents sets the question sittings | Règlement de l'Assemblée nationale, art. 133, al. 1 | « La Conférence des présidents fixe la ou les séances hebdomadaires consacrées […] aux questions des députés et aux réponses du Gouvernement, y compris pendant les sessions extraordinaires. » |
| At least half of the questions to the opposition | art. 133, al. 2 (amended by resolution n° 281 of 4 June 2019) | « Chaque semaine, la moitié au moins des questions prévues […] est posée par des députés membres d'un groupe d'opposition. » |
| Every group at least one question per sitting | art. 133, al. 3 | « Au cours de chacune de ces séances, chaque groupe pose au moins une question. » |
| First question to the opposition | art. 133, al. 4 | « La première question posée est de droit attribuée à un groupe d'opposition ou minoritaire ou à un député n'appartenant à aucun groupe. » |
| Non-attached members | art. 133, al. 5 | « La Conférence des présidents fixe les conditions dans lesquelles les députés n'appartenant à aucun groupe peuvent poser des questions. » |
| QAG are spontaneous | Instruction générale du Bureau, art. 15, II | « Les questions au Gouvernement ont un caractère spontané ; elles ne sont ni déposées, ni notifiées, ni publiées. » |

The Règlement was read in the edition published for the 17th legislature (`assemblee-nationale.fr/dyn/17/divers/texte_reference/02_reglement_assemblee_nationale.pdf`); its notes show that art. 133 was last amended on 4 June 2019, so the same text applied throughout the 16th legislature.

**Practice in the 16th legislature** (Assemblée nationale, *Fiche de synthèse n° 63 : Les questions*, updated July 2024, `assemblee-nationale.fr/dyn/synthese/fonctionnement-assemblee-nationale/evaluation-politiques-publiques-controle-gouvernement/les-questions`):
- 28 questions a week, « dont les deux tiers étaient posées par les groupes d'opposition »;
- a single two-hour sitting on Tuesday afternoon, then, on an experimental basis from 21 November 2023 (Conférence des présidents of 14 November 2023), two sittings, Tuesday and Wednesday, « sans modifier le nombre, ni la répartition, ni la durée des questions »;
- two minutes per question including the reply; non-attached members « pouvaient poser une question par session ordinaire »;
- the sittings are televised (« du fait de leur retransmission télévisée »); the fiche does not name the channel.

**Consistency with our data** (`data/processed/qag_clean.csv`): median 28 analysed questions per ISO week (71 weeks); 67.9% of the analysed questions were asked by groups declared as opposition (all except RE, *majoritaire*, and DEM and HOR, *minoritaires*). The 14 NI questions match the rule of one question per ordinary session for non-attached members.

**Not found.** The Conférence des présidents decision fixing the number of questions per group in the 16th legislature. The report therefore does not state a per-group formula. It describes the allocation as set by the Conférence des présidents under the constraints of art. 133, and notes that the six groups with 48 seats or fewer asked almost the same number of questions (134–138).

**Changes in the report.** "Broadcast live" → "televised" (the primary source does not say live or name a channel). The sentence "the number of questions is shared out among groups in advance" is replaced by the verified rules above. The discussion of questions per seat now cites art. 133 and is worded as consistent with, not caused by, the allocation.

## 2. References

Checked against Crossref (DOI metadata), OpenAlex, the publisher or journal site, or a library catalogue. "Claim" is what the report cites the work for; "Support" is whether the source supports it, judged from the abstract or the text read.

| Reference | Verified details | Source used | Claim in the report | Support |
|---|---|---|---|---|
| Petrocik 1996 | *AJPS* 40(3), 825–850, doi:10.2307/2111797 | Crossref, OpenAlex (abstract) | Ownership as a reputation for competence; parties emphasise issues on which they are advantaged | Yes (abstract) |
| Budge & Farlie 1983 | *Explaining and Predicting Elections: Issue Effects and Party Strategies in Twenty-Three Democracies*, London: Allen & Unwin, 226 pp., ISBN 0043240089 | Open Library edition record | Selective emphasis (saliency theory) | Standard attribution; the argument itself was not read here |
| Walgrave, Lefevere & Tresch 2012 | *Public Opinion Quarterly* 76(4), 771–782, doi:10.1093/poq/nfs023 | Crossref, OpenAlex (abstract) | Ownership has a competence and an associative dimension | Yes; the report now says our survey items measure the competence dimension |
| Green-Pedersen 2007 | *Political Studies* 55(3), 607–628, doi:10.1111/j.1467-9248.2007.00686.x | Crossref, OpenAlex (abstract) | Party competition as issue competition over the agenda | Yes. **Changed:** the draft cited it for "limited attention"; it is now cited for issue competition only |
| Green-Pedersen & Mortensen 2010 | *EJPR* 49(2), 257–281, doi:10.1111/j.1475-6765.2009.01897.x | Crossref, OpenAlex (abstract) | Issue competition in parliament; opposition parties freer to focus on their own issues | Yes (abstract) |
| Vliegenthart & Walgrave 2011 | *Comparative Political Studies* 44(8), 1031–1059, doi:10.1177/0010414011405168 | Crossref, OpenAlex (abstract) | Parliamentary questions reflect the issues parties care about and identify with | Yes (abstract: "MPs ask more questions … about issues their party cares about and identifies with") |
| Meguid 2005 | *APSR* 99(3), 347–359, doi:10.1017/S0003055405051701 | Crossref, OpenAlex (abstract) | Niche parties compete on issues outside the traditional dimension | Yes for niche parties. **Changed:** the draft implied the literature makes the claim about *small* parties; the report now says that extending it to group size is the paper's own assumption |
| Wagner 2012 | *Party Politics* 18(6), 845–864, doi:10.1177/1354068810393267 | Crossref, OpenAlex (abstract) | Niche parties compete primarily on a small number of non-economic issues | Yes (abstract); same change as above |
| Boydstun, Bevan & Thomas 2014 | *Policy Studies Journal* 42(2), 173–196, doi:10.1111/psj.12055 | Crossref, OpenAlex (abstract) | Attention diversity as a variable; how to measure it (entropy) | Yes for attention diversity. **Added** (not in the draft) |
| Baumgartner, Breunig & Grossman (eds.) 2019 | *Comparative Policy Agendas: Theory, Tools, Data*, Oxford University Press, doi:10.1093/oso/9780198835332.001.0001 | Crossref | The CAP coding scheme | Yes |
| Jolly et al. 2022 | *Electoral Studies* 75, 102420, doi:10.1016/j.electstud.2021.102420 | Crossref | CHES data | Yes |
| Cohen 1960 | *Educational and Psychological Measurement* 20(1), 37–46, doi:10.1177/001316446002000104 | Crossref | Cohen's κ | Yes. Now cited in the text |
| Haberman 1973 | *Biometrics* 29(1), 205–220, doi:10.2307/2529686 | Crossref, OpenAlex | Adjusted residuals | Yes (abstract: residuals for frequency tables). Last page from the standard citation; Crossref gives the first page only |
| Holm 1979 | *Scandinavian Journal of Statistics* 6(2), 65–70 | OpenAlex (vol. 6, pp. 65–70); JSTOR page blocked | Holm correction | Yes. The issue number (2) was not shown by OpenAlex |
| Lin 1991 | *IEEE Trans. Information Theory* 37(1), 145–151, doi:10.1109/18.61115 | Crossref | Jensen–Shannon divergence | Yes |
| Endres & Schindelin 2003 | *IEEE Trans. Information Theory* 49(7), 1858–1860, doi:10.1109/TIT.2003.813506 | Crossref | The square root of the JS divergence is a metric (the JS *distance* we use) | Yes (title and known result). **Added** |
| Blei, Ng & Jordan 2003 | *JMLR* 3, 993–1022 | jmlr.org paper page | LDA | Yes |
| Bouma 2009 | "Normalized (pointwise) mutual information in collocation extraction", *Proceedings of the Biennial GSCL Conference*, 31–40 | Title, author and content from the author's PDF; venue and pages from the citation in Lau et al. 2014 (secondary). Publisher not confirmed | NPMI | Yes (the paper introduces NPMI) |
| Lau, Newman & Baldwin 2014 | *Proceedings of EACL 2014*, 530–539, Gothenburg, ACL, doi:10.3115/v1/E14-1056 | ACL Anthology (bib + PDF) | NPMI as a topic-coherence measure | Yes: the paper uses NPMI for observed coherence. **Added**; Bouma alone does not cover topic coherence |
| Grimmer & Stewart 2013 | *Political Analysis* 21(3), 267–297, doi:10.1093/pan/mps028 | Crossref, OpenAlex (abstract) | Automated text methods require problem-specific validation | Yes (abstract). Now cited in the text (it was listed but not cited in the draft) |

## 3. The Ipsos survey date

The report's own technical note (« Fiche technique », p. 2 of `data/raw/surveys/ipsos_franceinter_enjeux_janvier2022.pdf`) states:
- sample: « 1 067 personnes, constituant un échantillon national représentatif de la population française âgée de 18 ans et plus »;
- fieldwork: « Les 18 et 19 janvier 2022 »;
- method: online, Ipsos Access Panel, quotas (sex, age, occupation, area, region).

The PDF was created on 21 January 2022 (file metadata), and every page footer reads « Janvier 2022 ». The year 2021 was reported (in the earlier licence check) on the Ipsos web article that links to the PDF; it was not re-read for this note. The primary document is unambiguous, so 2021 is an error on that page; **the fieldwork dates are 18–19 January 2022**, as already used in `src/09` and `classification/issue_ownership_proposal.md`. Cover title: *Le regard des Français sur les enjeux de la campagne électorale*, Ipsos for France Inter, January 2022.

Open point: the project files call the survey "Ipsos-Sopra Steria"; the PDF's text does not name Sopra Steria (the « Enquête réalisée pour » field has no text, presumably a logo), so the report cites it as "Ipsos for France Inter".

CEVIPOF report, same check: fieldwork 3–6 June 2022, n = 10,826 registered voters aged 18 and over, online quota sample (« Fiche technique », p. 2).

## 4. Review for overinterpretation and consistency

| Where (draft) | Problem | Change in `main.tex` |
|---|---|---|
| §5.2 "Emphasis in QAG follows ownership where ownership is well established" | A general claim from a descriptive pattern across 11 pairs | Worded as a pattern: the pairs that hold are concentrated among those with stronger prior evidence; not a test |
| §5.2, Abstract "the left's emphasis is specific to the 2023 pension reform" | Rests on S3 and LDA, both exploratory | "The welfare emphasis of GDR and SOC is driven by pension questions"; the LDA evidence is labelled exploratory |
| §5.2 "The RN emphasises policing and public order" | Rests on the diagnostic, S6 and LDA (exploratory), on the least reliable topic | "Suggest"; the confirmatory result (not significant) is stated first |
| §6 "Three mechanisms account for the divergence; each has direct evidence" | Mechanism 3 cannot be tested; the evidence for 1–2 is descriptive | "Three mechanisms are consistent with the divergence"; evidence status stated for each |
| §7 "Small groups … have room to cover many topics" | Causal reading of a correlation | "Consistent with" the allocation rules of art. 133; no causal claim |
| §2 small parties ↔ niche parties | The literature concerns niche parties, not small groups | Extension to group size stated as the paper's own assumption |
| §5.1 "Small groups are concentrated on a territory" | Exploratory sensitivity result | "Suggests" |
| §1 "broadcast live", "shared out in advance" | Not supported as worded by primary sources | Replaced by the verified rules |
| Abstract "appears with the text-based measure" | Mixed confirmatory and exploratory evidence | "(exploratory)" added; the CAP result is given first |
| Table 1 status column | "Government partner" is not an official status | Official declared status (majority, minority, opposition) |
| §5.2 "environment is split across LDA topics that are not specific to the environment" | Imprecise | "No LDA topic has at least half of its dominant questions in the CAP environment topic, the correspondence rule fixed in advance" |

Consistency between the main results and the robustness analyses was checked number by number against `outputs/tables/*.md`; no inconsistency was found. The one apparent tension, H2c not supported with CAP but supported with LDA, is reported as a measurement result, with the CAP test as the confirmatory one.

## 5. Figure fix found during the review

Figure 1 (`outputs/figures/rq2_residual_heatmap.png`) says "boxes = 11 ownership pairs", but the boxes were invisible: the white cell grid was drawn on top of them. `src/11_rq2_distribution.py` now draws the boxes above the grid (`zorder=3`). This is a display fix only: all 12 `rq2_*` tables were byte-identical before and after, and the re-executed notebook reproduces 40 of 40 tables. The change to `src/11`, the figure and the notebook is not yet committed.

## 6. Compilation (Tectonic 0.17.0, XeTeX engine)

`report/build/main.pdf`, 8 pages, compiled from `report/main.tex` and `report/references.bib`. Fixes made during compilation (formatting only; no text or number changed):
- citation keys renamed without underscores (`anConstitution`, `anReglement`, `anFiche63`, `anOpenData`): the ACM style printed the key of entries without a year, and the underscore broke LaTeX;
- year added to the Constitution (1958) and to Règlement art. 133 (2019, the year of the version cited); the Constitution entry's author changed to "République française", so it cites as [République française 1958];
- Figure 2 made full width (it was illegible at column width); Table 1 headings put on two lines; Table 2 columns set ragged-right;
- `\emergencystretch` set to avoid lines running into the margin. Two overfull lines under 3 pt remain (invisible in print).
- The unverified Bouma (2009) venue is printed in red in the bibliography, like the other author notes.

## 7. Revised policy report (`report/policy_report.tex`, 20 December 2026)

**Structure.** Rewritten to the instructor's structure (title and abstract; introduction; data and method; results as three findings; limitations; policy takeaway). The standalone theory section was removed; its essential justification is in the introduction. No hypothesis, methodological decision or result was changed. `report/main.tex` and `report/report_draft.md` are kept unchanged as the detailed drafts; the moved material is in `docs/report_supplement.md`.

**Numbers.** Every number in the new report and the supplement was checked against the files in `outputs/` (rq1_results.md, rq2_h2ab_results.md, rq2_h2c.csv, lda_robustness.csv/.md, lda_robustness_h2b.csv, lda/model_selection.csv, validation_results.md, quality_report.md). Points found while checking:
- The exact LDA H2a permutation p is not saved (the output reports "< 0.001"), so the report gives p < 0.001 for LDA, not 0.0001.
- Topic 12 (law and crime, 10 of 16) is the weakest validated topic only among topics with at least five sample questions (topic 2 has 1 of 2); the wording says so.
- CAP D without pension questions (S3) is 0.019513; written as 0.020 (three decimals).
- The LDA Holm p-values printed as "< 0.001" are 0.0006 (Holm over 6 of the smallest attainable permutation p, 1/10,001).

**H2c components verified separately** (`src/16_report_figures.py`, which asserts that D, p and rank equal those in `rq2_h2c.csv` and `lda_robustness.csv`; written to `outputs/tables/report_h2c_measures.csv`): CAP primary left–left 0.2868, left–other 0.3235, D = 0.0367, p = 0.124, rank 26; CAP S3 0.3017, 0.3212, D = 0.0195, p = 0.281, rank 59; LDA dominant 0.2558, 0.3174, D = 0.0616, p = 0.024, rank 5; LDA probabilities 0.1758, 0.2378, D = 0.0620, p = 0.005, rank 1.

**Software references added to `references.bib`** (checked on 20 December 2026):
| Key | Checked against | Note |
|---|---|---|
| harris2020 (NumPy) | Crossref, doi 10.1038/s41586-020-2649-2 | Nature 585(7825):357–362 |
| virtanen2020 (SciPy) | Crossref, doi 10.1038/s41592-019-0686-2 | Nature Methods 17(3):261–272 |
| pedregosa2011 (scikit-learn) | JMLR paper page | 12(85):2825–2830, 2011 |
| hunter2007 (Matplotlib) | Crossref, doi 10.1109/MCSE.2007.55 | CiSE 9(3):90–95 |
| mckinney2010 (pandas) | Crossref, doi 10.25080/Majora-92bf1922-00a | SciPy 2010 proceedings, 56–61 |
| kluyver2016 (Jupyter) | Crossref, doi 10.3233/978-1-61499-649-1-87; OpenAlex | pages 87–90 (confirmed in OpenAlex, §10) |
| honnibal2020 (spaCy) | DataCite, concept doi 10.5281/zenodo.1212303 | year 2020 follows spaCy's own recommended citation; the DataCite concept record currently shows a later version title. Version 3.8.21 used |
| pypdf | GitHub repository; PyPI release date of 7.4.2 (19 Dec 2026) | software citation; year = release year of the version used |

**Figure 1 title** changed to "Small groups spread their questions about as widely as large groups" (the difference is not significant; "as widely" alone would overstate equality).

## 8. Author-reviewed version (`report/report_revised.tex`, from `report/report_revised.md`)

**Validation procedure: unresolved conflict.** The author's text says the researcher coded the 100-question sample independently, and that the AI-generated draft was not used. The project records show otherwise:
- `classification/validation/validation_sample_coded.csv` (the only coded file; the one `src/08` scores) has `review_status` "AI code, not reviewed individually" for 66 rows and "AI code, reviewed by researcher" for 34.
- It is identical to the AI draft (`inspect validation_sample_review_draft.csv`) except V087 (6 → 3).
- The blank template `validation_sample_review.csv` has no codes. No other coded file exists in the project.
- Decisions log C9 records the AI-assisted procedure.

The 86% / κ = 0.85 figures therefore belong to the AI-assisted coding with researcher review, not to an independent manual coding. `src/08` was not rerun, because no different final file exists. The report keeps the record-based description and marks the conflict in red. If a manual coding exists, save it as `validation_sample_coded.csv` (same columns), rerun `src/08_score_validation.py` and update the text.

**Numbers in the author's text** were checked against the outputs; all match.
- The bootstrap for D resamples questions within groups (`src/12`).
- "LDA topics correspond closely to CAP immigration and health": purity 0.79 and 0.73 (`lda_results.md`).

**Edits to the author's text:**
- Validation paragraph, limitations ("manual validation") and AI declaration: see above.
- Software citations were added to the implementation sentence.
- Author–year citations were mapped to bibliography keys: Assemblée nationale 2019 = anReglement, 2024a = anFiche63, 2024b = anOpenData; Ipsos et al. 2022 = enef2022; CHES 2019 is cited as ches2019 together with jolly2022.
- Figure titles from the text were used as captions.
- Figures 1–3 are full width (0.74\textwidth).

## 9. Correction to §8: provenance of the validation coding (20 December 2026)

**§8 was wrong in part.** It treated the content and labels of `validation_sample_coded.csv` as evidence that the codes were AI-generated. They are not evidence of that:
- the file matching the spreadsheet the researcher submitted on 19 Dec (`inspect validation_sample_review_draft.csv`) is expected, because it is that spreadsheet plus the V087 decision;
- §8 called that spreadsheet "the AI draft", an assumption with no support in the file;
- the `review_status` labels ("AI code, …") and the statement that 66 codes were "accepted without individual review" were written by Claude on 19 Dec, inferred from the confidence column and from the researcher's message;
- neither the filename nor the file's content records who produced the codes.

**What the AI-assisted description actually rested on** (conversation transcript, 19 Dec):
- the researcher's message "I have completed an AI-assisted blind coding of the 100-question validation sample";
- the researcher's instruction, given twice, to "document the validation process as AI-assisted coding with researcher review, rather than independent human coding".

**Researcher's clarification (20 Dec):** the submitted spreadsheet was completed manually by the researcher; an AI-generated coding (ChatGPT) was explored but not submitted or used.

**Records corrected:**
- decisions log: C9 marked superseded and kept; C11 added;
- `review_status` labels renamed to describe confidence and re-review only; the earlier labels remain in git history (commit 87ff5fe);
- `src/08` wording updated and the script rerun: every agreement statistic is unchanged, and only the `review_status` column of `validation_scored.csv` changed;
- wording corrected in `classification/README.md`, `docs/research_plan.md`, `docs/report_outline.md`, `docs/report_supplement.md`, `data/processed/data_dictionary.md`, `notebooks/build_notebook.py` and `notebooks/project.ipynb` (two Markdown cells and the stored output of cell 18, set to exactly what that cell displays from the new `validation_results.md`; the notebook was not re-executed);
- `report/report_revised.tex` now uses the author's validation wording.

**Left unchanged as earlier versions:** `report/main.tex`, `report/report_draft.md` and `report/policy_report.tex` still contain the superseded "AI-assisted" description.

**The original spreadsheet** `inspect validation_sample_review_draft.csv` is unchanged. It is git-ignored, so it is not in the repository.

## 10. Final check of `report/report_revised.tex` (20 December 2026)

- **Numbers:** every number in the text, captions and Table 1 was checked against `outputs/`. This includes the LDA pension shares (left groups 8.8–17.5%, others 0.7–7.5%) and the 25-fit counts (H2c p < 0.05 in 16 of 25 fits with dominant topics and 24 of 25 with probabilities, from `lda_model_sensitivity.csv`). No statistical model was rerun.
- **Jupyter (kluyver2016):** pages 87–90 are now confirmed in OpenAlex (`biblio.first_page`/`last_page`), resolving the §7 note.
- **Bouma 2009:** the author's own PDF confirms the title and author but gives no venue or pages, and OpenAlex lists no venue. The GSCL 2009 venue and pages 31–40 remain as cited by Lau et al. (2014). This is still unverified.
- **Original validation spreadsheet:** `classification/validation/inspect validation_sample_review_draft.csv` is no longer git-ignored. It is documented in `classification/validation/README.md` and `data/processed/data_dictionary.md`. SHA-256: 8a21c20d68d7d9bfb3df499843b217454d323cad47bb6bab05825c7a500f4610. Its content is unchanged.
- **Compilation:** Tectonic 0.17.0, acmart sigconf. 6 pages: the main text runs from page 1 to page 5, and the references start halfway down page 5 and end on page 6. No overfull boxes and no undefined citations or references.

## 11. Final changes before the local commit (20 December 2026)

- **Original coding spreadsheet renamed** to `classification/validation/validation_sample_original_coding.csv`, on the researcher's instruction. Its content is unchanged (SHA-256 8a21c20d68d7d9bfb3df499843b217454d323cad47bb6bab05825c7a500f4610, identical before and after). Sections 8–10 above keep the old name `inspect validation_sample_review_draft.csv` as the historical record.
- **Bouma 2009 verified** against the scanned table of contents of the proceedings, held by the Deutsche Nationalbibliothek (https://d-nb.info/994608144/04; record found by ISBN 978-3-8233-6511-2 through DNB SRU). The paper starts on p. 31 and the next paper on p. 41, so the pages are 31–40. Volume details are from the same record and Open Library: *Von der Form zur Bedeutung: Texte automatisch verarbeiten / From Form to Meaning: Processing Texts Automatically*, Proceedings of the Biennial GSCL Conference 2009, ed. Chiarcos, Eckart de Castilho and Stede, Gunter Narr, Tübingen. The red note was removed and the publisher, place, editors and ISBN were added.
- **AI declaration**, on the researcher's instruction: the models are now named, Claude Code (Claude Opus 5.5) and ChatGPT (GPT-6.2), and "verification of official sources" and "assessment of data redistribution licences" were added to the list of assisted activities. The red note on model versions was removed. No other wording was changed.
- **Still a placeholder:** the GitHub URL.

## 12. AI declaration wording (20 December 2026)

On the researcher's instruction, the sentence about the unused AI-generated validation draft was replaced in `report/report_revised.tex` with: "The author manually coded the 100-question validation sample without access to the proposed topic assignments." The full record, including the unused draft, remains in decisions log C11. No other report content was changed.

## 13. Repository URL (20 December 2026)

The repository was published at https://github.com/chiachenlu/qag-parliamentary-attention. Its URL replaced the `[GitHub URL]` placeholder in `report/report_revised.tex`; no other report content changed. The PDF recompiles with the same layout (6 pages; the references start on page 5). The earlier drafts (`main.tex`, `policy_report.tex`, `report_draft.md`) and the author's source text (`report_revised.md`) keep their placeholders as historical versions.
