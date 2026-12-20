# Supplement to the policy report

The policy report (`report/policy_report.tex`) keeps to the instructor's structure and page budget. This file collects the methodological details, supplementary tables and sensitivity results that were moved out of it. Every number here is copied from the result files named in each section; the full detailed draft is kept in `report/main.tex` (ACM version) and `report/report_draft.md` (first Markdown draft).

## S1. Data cleaning and exclusions (`src/02`–`src/05`; `outputs/tables/quality_report.md`)

| Step | Count | Handling |
|---|---:|---|
| Questions in the official QAG file, 16th legislature | 1,940 | debates published 13 July 2022 – 6 June 2024 |
| Duplicate question identifiers | 0 | checked |
| Duplicate question texts | 0 | checked |
| Questions by non-attached members (NI) | 14 | **excluded** (not a parliamentary group). Four of them were recorded as NI although the MP belonged to a group that day (Dordain RE, Vallaud SOC, Potier SOC, Larsonneur HOR); they are reassigned in sensitivity check S5 |
| **Questions analysed** | **1,926** | 573 MPs, 10 groups |
| Recorded author contradicted by the transcript | 2 | corrected with evidence (`data/manual/author_corrections.csv`) |
| Questioner found from the chair's "La parole est à …" | 1,921 | the other 5 have no such line and use the registered author (`registered_name_fallback`) |
| Recorded group differs from AMO membership on the question date (retained questions) | 0 | the recorded group is used (decision D2); SOC and SOC-A merged |
| MPs appearing under more than one group | 3 | each question keeps the group recorded on its date |
| Missing rubrique | 12 | coded by substance from title and text under rule R3 (none left without a topic) |
| Missing text, group or date | 0 | checked |
| Official summary field (`analyse`) with a placeholder | 27 (all published 21 June 2023) | field not used anywhere |
| Transcripts affected by unbalanced formatting tags | 288 texts changed; 12 truncated questions recovered 30–223 words | stage directions identified by wording, not italics (decision T6); no topic code changed |
| Questions under 80 words | 5 | checked manually: genuine short questions |

Words per question: median 307 (min 30, max 496). Questions per MP: 1 to 15.

Source of topic codes: 1,802 from the rubrique mapping (R1/R2), 121 coded at question level (R3: *outre-mer* and missing rubriques), 3 by the territorial title rule (R4). 156 distinct rubriques.

## S2. Classification rules and CAP deviations (`classification/README.md`)

Rules R1–R4, applied in order: R1 rubrique label; R2 modal substance for ambiguous rubriques; R3 question-level coding for *outre-mer* and missing rubriques; R4 territorial-status title rule (topic 21). Deviations from CAP: 1A/1B split; defence and foreign trade merged into 19; sport and media kept in 23; water kept in 7. Reviewed rubriques: *élus* and *femmes* 12 (modal substance), *enfants* and *famille* 12 (CAP 1207/1208), so topic 12 grows from 216 to 278 questions.

## S3. Validation details (`outputs/tables/validation_results.md`)

Manual blind coding by the researcher (single coder): 100 random questions (seed 20240609), coder blind to rubrique, proposed topic and group, party names masked; a code, optional secondary code and confidence level per question. The researcher then re-reviewed the 34 medium- or low-confidence codes and changed one (V087: 6 → 3). An AI-generated coding was explored but not used. (Corrected 20 Dec 2026; see decisions log C11.)

| Measure | Value |
|---|---|
| Strict agreement | 86% (95% bootstrap CI 79–92%) |
| Lenient agreement | 91% (85–96%) |
| Cohen's κ | 0.85 (0.77–0.91) |
| Agreement, high-confidence codes (n = 66) | 95% |
| Agreement, medium-confidence codes (n = 33) | 67% |
| Agreement, proposed topic 12 (n = 16) | 10 of 16 (62%) |
| Agreement with the S6 alternative coding (diagnostic) | 84% |

The full list of disagreements is in `validation_results.md`.

## S4. Issue-ownership evidence and grades (`classification/issue_ownership_proposal.md`, `outputs/tables/ownership_evidence_*.csv`)

Sources measured before the legislature: CHES 2019 (party emphasis); Ipsos for France Inter, 18–19 January 2022, n = 1,067 (most credible candidate per issue); Ipsos/CEVIPOF/Fondation Jean-Jaurès/*Le Monde* ENEF 2022 wave 12, 3–6 June 2022, n = 10,826 (NUPES competence; public salience). Grades fixed before testing: strong RN–9, RN–12, ECOLO–7; moderate LFI–13, GDR–13, LR–1B; weak to moderate SOC–13; weak LFI–5, GDR–5, SOC–5, LR–12.

## S5. Sensitivity analyses (descriptive; not corrected across specifications)

**RQ1** (`outputs/tables/rq1_results.md`): T (large − small, bits) and exact split p.

| Specification | T | p |
|---|---:|---:|
| Primary (k = 100) | 0.023 | 0.313 |
| S1 overseas = 21 | 0.173 | 0.008 |
| S2 secondary codes | 0.042 | 0.171 |
| S3 pensions excluded | −0.022 | 0.655 |
| S4 k = 50 / k = 130 | 0.023 / 0.026 | 0.337 / 0.306 |
| S5 NI reassigned | 0.027 | 0.306 |
| S6 alternative codes | 0.004 | 0.472 |

Five other Monte Carlo seeds: T = 0.025–0.027, p = 0.298–0.321. MP level (supplementary): ρ = −0.49, p = 0.93.

**H2a** (`outputs/tables/rq2_h2ab_results.md`): within-week permutation p = 0.0001 (the smallest attainable with B = 10,000) in all seven specifications; Cramér's V 0.155–0.195 against null means 0.097–0.101.

**H2b**, Holm-adjusted p by specification:

| Pair | Primary | S1 | S2 | S3 | S5 | S6 | T12 diag. |
|---|---:|---:|---:|---:|---:|---:|---:|
| RN – immigration | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 |
| RN – law & crime | 0.097 | 0.143 | 0.148 | 0.150 | 0.104 | 0.001 | 0.012 |
| ECOLO – environment | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 |
| LFI – social welfare | 1.0 | 0.768 | 1.0 | 1.0 | 1.0 | 0.650 | 1.0 |
| LFI – labour | 0.377 | 0.367 | 0.432 | 0.480 | 0.373 | 0.767 | 0.371 |
| GDR – social welfare | 0.017 | 0.318 | 0.001 | 1.0 | 0.011 | 0.110 | 0.017 |
| GDR – labour | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| LR – law & crime | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| LR – public finances | 1.0 | 0.865 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| SOC – social welfare | 0.030 | 0.038 | 0.044 | 1.0 | 0.030 | 0.110 | 0.029 |
| SOC – labour | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |

**H2c** (`outputs/tables/rq2_h2c_results.md`): D, exact p, rank of 210.

| Specification | D | p | rank |
|---|---:|---:|---:|
| Primary | 0.037 | 0.124 | 26 |
| S4 equal samples (k = 130) | 0.038 | 0.071 | 15 |
| S1 overseas = 21 | 0.013 | 0.386 | 81 |
| S2 secondary codes | 0.032 | 0.152 | 32 |
| S3 pensions excluded | 0.020 | 0.281 | 59 |
| S5 NI reassigned | 0.037 | 0.119 | 25 |
| S6 alternative codes | 0.046 | 0.100 | 21 |
| T12 diagnostic | 0.042 | 0.095 | 20 |

## S6. H2c distance components by measure (`outputs/tables/report_h2c_measures.csv`, written by `src/16`)

| Measure | Mean left–left | Mean left–other | D | Exact p | Rank of 210 | Mean of all 45 pairs |
|---|---:|---:|---:|---:|---:|---:|
| CAP, primary | 0.2868 | 0.3235 | 0.0367 | 0.124 | 26 | 0.3102 |
| CAP, pensions excluded (S3) | 0.3017 | 0.3212 | 0.0195 | 0.281 | 59 | 0.3138 |
| LDA, dominant topics | 0.2558 | 0.3174 | 0.0616 | 0.024 | 5 | 0.3035 |
| LDA, topic probabilities | 0.1758 | 0.2378 | 0.0620 | 0.005 | 1 | 0.2231 |

The two LDA values of D agree to three decimals by coincidence: the components differ, and distances based on mean topic probabilities are smaller overall (mean of all pairs 0.223 against 0.304), so the same D is a larger relative gap. `src/16` checks the four rows against `rq2_h2c.csv` (src/12) and `lda_robustness.csv` (src/14).

## S7. LDA: evaluation and full results (`outputs/tables/lda_results.md`, `outputs/tables/lda_model_sensitivity.md`)

Model selection (5 seeds per K; rule fixed in advance: best mean rank of coherence and stability):

| K | NPMI coherence | Stability | Diversity | Selected |
|---|---:|---:|---:|---|
| 10 | 0.140 | 0.728 | 0.686 | |
| 15 | 0.152 | 0.667 | 0.650 | yes (seed 4) |
| 20 | 0.145 | 0.633 | 0.620 | |
| 25 | 0.140 | 0.636 | 0.610 | |
| 30 | 0.141 | 0.606 | 0.578 | |

External validation against CAP: NMI 0.437 (0.027 with shuffled CAP codes), ARI 0.302. Topic table with labels, top words, purity and example questions: `lda_results.md`. All 25 refits: H2c p < 0.05 in 24 of 25 (probabilities) and 16 of 25 (dominant topics); H1 p < 0.05 in 3 of 25.

LDA H2b pairs (exploratory, Holm over 6; `lda_robustness_h2b.csv`): RN–immigration r = 7.94, +5.8 pts, Holm 0.0006; RN–policing r = 3.60, +5.7 pts, 0.002; LR–policing r = −0.07, −0.1 pts, 0.571; LFI–pensions r = 2.93, +4.0 pts, 0.008; GDR–pensions r = 5.48, +11.1 pts, 0.0006; SOC–pensions r = 2.99, +6.1 pts, 0.008. The smallest attainable permutation p is 1/10,001 ≈ 0.0001, so the smallest Holm-adjusted p is 0.0011 over 11 pairs (CAP) and 0.0006 over 6 pairs (LDA).

## S8. Figures not used in the policy report

`outputs/figures/`: `rq1_entropy_vs_size.png`, `rq1_sensitivity.png`, `rq2_residual_heatmap.png`, `rq2_ownership_pairs.png` (with sensitivity specifications), `rq2_jsd_heatmap.png`, `rq2_jsd_mds.png`, `lda_model_selection.png`, `lda_vs_cap_heatmap.png`, `lda_robustness_entropy.png`. The report's three figures are in `outputs/figures/report/` (`src/16`).

## S9. Main results under CAP and LDA (summary table; Table 2 of `report/policy_report.tex`, not included in `report/report_revised.tex`)

| Hypothesis | CAP topics (primary) | LDA topics (exploratory) | Conclusion |
|---|---|---|---|
| H1 small groups less diverse | T = 0.023 bits, p = 0.31 | normalised T = 0.003, p = 0.42 (dominant); 0.004, p = 0.28 (probabilities) | Not supported |
| H2a distributions differ | V = 0.16 (null 0.10), p = 0.0001 | V = 0.17 (null 0.08), p < 0.001 | Supported; modest |
| H2b ECOLO – environment | +13.5 pts, Holm p = 0.001 | no corresponding LDA topic | Supported |
| H2b RN – immigration | +7.6 pts, Holm p = 0.001 | +5.8 pts, Holm p < 0.001 | Supported |
| H2b RN – law & crime / policing | +4.3 pts, Holm p = 0.097 | +5.7 pts, Holm p = 0.002 | Not supported (CAP); narrow issue |
| H2b GDR, SOC – welfare / pensions | +7.7, +7.1 pts; Holm p = 0.017, 0.030 | +11.1, +6.1 pts; Holm p < 0.001, 0.008 | Supported; pension-driven |
| H2b LFI – welfare / pensions | +1.3 pts, Holm p = 1.0 | +4.0 pts, Holm p = 0.008 | Not supported (CAP) |
| H2c left bloc closer | D = 0.037, rank 26/210, p = 0.12 | D = 0.062: rank 5, p = 0.024 (dominant); rank 1, p = 0.005 (probabilities) | Not supported (CAP); depends on measure |
