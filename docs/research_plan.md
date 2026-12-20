# Research plan (revision 2)

Party attention in *Questions au Gouvernement* (QAG), 16th legislature (July 2022 – June 2024).

## 1. Research questions and hypotheses (unchanged)

**RQ1 (exploratory).** Do smaller parliamentary groups have lower topic entropy in their QAG than larger groups?
- **H1.** Smaller groups concentrate their questions on fewer policy topics, so their topic entropy is lower than that of larger groups.

**RQ2.** Does the distribution of QAG topics differ across parliamentary groups?
- **H2a.** Topic distributions differ significantly across groups.
- **H2b.** Groups give a larger share of their questions to the issues they own. There are 11 pre-specified owner–topic pairs: `classification/issue_ownership_proposal.md`.
- **H2c.** The average topic distance between left-wing groups (LFI, SOC, ECOLO, GDR) is smaller than the average distance between left-wing and other groups.

**Concepts.** H2b concerns **issue emphasis** in QAG (the outcome) given prior **issue ownership** (voters' perceptions, measured before the legislature). **Issue salience** (public concern) is context only. The three are kept apart throughout (§2 of the ownership file).

**Rules for the analysis.** Hypotheses, topic definitions, owner–topic pairs and test procedures are fixed before any group × topic result is computed. They will not be changed in response to the results.

## 2. Data
Data: 1,926 questions, 573 MPs and 10 groups. Topics: 20 analysis codes from the official rubriques, following the CAP rules R1–R4 (`classification/README.md`). Group sizes on 2022-06-29: RE 172, RN 89, LFI 75, LR 62, DEM 48 / SOC 31, HOR 30, ECOLO 23, GDR 22, LIOT 16 (median 39.5). Context: RE majority; DEM and HOR government partners; the rest opposition.

## 3. Workflow

| Step | Script | Status |
|---|---|---|
| 01 | `01_download_data.py`: QAG, AMO, CHES 2019, survey reports | done |
| 02–05 | parse, extract question text, build tables, quality checks | done |
| 06 | `06_apply_topic_mapping.py`: rules R1–R4 and sensitivity codings | done; classification awaiting your final sign-off |
| 07 | `07_validation_sample.py`: 100-question blind sample | done |
| 08 | `08_score_validation.py`: agreement, kappa, bootstrap intervals, disagreements | done: 86% strict, 91% lenient, κ = 0.85 |
| 09 | `09_ownership_evidence.py`: CHES and survey evidence for H2b | done |
| 10 | `10_rq1_entropy.py` | **done**: H1 not supported in the primary specification (see `outputs/tables/rq1_results.md`) |
| 11 | `11_rq2_distribution.py`: H2a, H2b | **done**, awaiting your review (`outputs/tables/rq2_h2ab_results.md`) |
| 12 | `12_rq2_distances.py`: H2c | **done**, awaiting your review (`outputs/tables/rq2_h2c_results.md`) |
| 14–15 | `14_lda_robustness.py`, `15_lda_model_sensitivity.py`: robustness to an LDA-based measure | done |
| 13 | `13_lda_supplementary.py` | **done** (exploratory): K = 15, NMI with CAP 0.44 (`outputs/tables/lda_results.md`) |

## 4. Methods

### 4.1 RQ1: topic entropy (exploratory)
- **Measure:** Shannon entropy H = −Σ p_k log₂ p_k over the 20 analysis topics. The maximum is log₂20 = 4.32. Normalised H / log₂20 is also reported.
- **Rarefaction:** for each group, draw *k* = 100 questions without replacement, R = 2,000 times with a fixed seed. Report the mean and the 2.5–97.5 percentile range. Equal-sized samples remove the downward bias of plug-in entropy for groups that ask fewer questions. Sensitivity: *k* = 50 and 130.
- **Description, not inference:**
  - an exact permutation of the "small" label over all 252 ways to split the 10 groups 5/5, with a one-sided p-value;
  - Spearman's ρ between seats and entropy (n = 10), with an exact permutation p-value.
- **Framing:** the results are **exploratory**. There are 10 groups, so power is low. Group size is confounded with other traits: three of the five small groups are left-wing, HOR is a government partner, LIOT is heterogeneous, and small groups ask more questions per seat. No causal claim is made.

### 4.2 H2a: do topic distributions differ?
- Table: 10 groups × 20 topics.
- **Statistic:** Pearson χ².
- **Primary p-value:** a **within-week permutation**. Group labels are shuffled among questions of the same ISO week (71 weeks, typically 28 questions per week, all groups present in every week but one), B = 10,000. This keeps each group's weekly number of questions and each week's topic mix (shared news), so it addresses sparse cells and time dependence together.
- **Reported for comparison:** the unrestricted permutation and the asymptotic p-values.
- **Effect size:** Cramér's V.

### 4.3 H2b: issue ownership
- **Baseline:** the expected count under independence, E = n_g · n_t / N. That is what group g would ask on topic t if it followed the **pooled corpus distribution**, which is weighted by each group's question count and includes group g. It is **not** an unweighted average across groups.
- **Descriptive statistic:** the adjusted standardised residual r (Haberman 1973).
- **Inference for each of the 11 pre-specified pairs:**
  - statistic O_gt; within-week permutation as in 4.2; one-sided p = (1 + #{O* ≥ O}) / (1 + B), B = 10,000;
  - **Holm correction** across the 11 pairs, with a family-wise α of 0.05.
- **Reported per pair:** the group's share, the pooled share, r, the raw p, the Holm p, and the prior-evidence grade fixed in advance.
- **Limitation:** several questions by the same MP aren't independent, and the permutation doesn't model that.

### 4.4 H2c: left-bloc proximity
- **Distances:** Jensen–Shannon distance (base 2) between group topic distributions.
- **Statistic:** D = mean(24 left–other distances) − mean(6 left–left distances).
- **Test:** an exact permutation over all C(10,4) = 210 four-group sets. Is the real left bloc tighter than an arbitrary set of four groups?
- **Uncertainty:** a bootstrap of questions within groups (2,000 resamples).
- **Robustness:** distances recomputed on equal-sized samples (*k* = 130).
- **Figures:** a heatmap and a metric MDS map.

### 4.5 Context
Figures order and colour the groups by status (majority, government partner, opposition). Status is not modelled.

### 4.6 Supplementary LDA
`docs/lda_preprocessing_proposal.md`. spaCy 3.8 with `fr_core_news_sm` 3.8.0 is installed in `.venv`.

### 4.7 Validation of the classification (reported in §2 of the report)
Manual blind coding of 100 random questions by the researcher, who then re-reviewed the 34 medium- or low-confidence cases: strict agreement 86% (95% CI 79–92%), lenient 91%, κ = 0.85 (0.77–0.91). With a single coder this is not inter-coder reliability. (Corrected 20 Dec 2026, decisions log C11; earlier wording: "AI-assisted blind coding … not independent human coding".) It also states that topic 12 is the least reliable category in the sample, so the conclusions for the RN–12 and LR–12 pairs are checked against S6.

## 5. Sensitivity analyses (one appendix table: does each conclusion hold?)

| | Change | Column / setting |
|---|---|---|
| S1 | *Outre-mer* as a single territorial category | `topic_s1_overseas` |
| S2 | Secondary codes of the question-level recodes | `topic_s2_secondary` |
| S3 | Pension questions excluded (115 flagged) | `is_pension` |
| S4 | Rarefaction *k* = 50 and *k* = 130 (RQ1, H2c) | parameter |
| S5 | the 4 questions recorded as NI by MPs who had a group that day, reassigned to that group | decision D4b |
| S6 | Alternative codes for all 33 judgement rubriques | `topic_s6_alt` |

## 6. Report outline (4–5 pages)
1. Introduction and hypotheses (½ page).
2. Data, classification and validation (¾ page).
3. RQ1, exploratory (½ page).
4. RQ2: H2a, H2b with its evidence grades, H2c (1¾ pages).
5. Discussion and policy implications (1 page).
6. Limitations (¼ page).
