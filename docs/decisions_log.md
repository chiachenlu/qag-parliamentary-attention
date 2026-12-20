# Methodological decisions and data exclusions

Status: **[A]** approved by you · **[P]** proposed, awaiting approval · **[I]** implementation detail.
Every decision below was taken **before** any group × topic result was computed.

## Design
| ID | Decision | Status |
|---|---|---|
| R1 | RQ1 at group level, **exploratory** (10 groups) | [A] |
| R2 | RQ3 dropped; BERTopic dropped | [A] |
| R3 | Official rubriques are the primary topic source; LDA is supplementary | [A] |
| R4 | No formal tests until the classification, the validation and the ownership pairs are approved; hypotheses and topic definitions are not changed in response to results | [A] |

## Data sources (`src/01`)
| ID | Decision | Status |
|---|---|---|
| S1 | 16th-legislature snapshots of QAG and AMO30 (frozen mid-2024) | [I] |
| S2 | CHES 2019 (`CHES2019V3.csv`) for prior party emphasis; the 2019 wave predates the legislature. The 2024 wave is **not** used because it was measured during the legislature | [P] |
| S3 | Survey reports: Ipsos for France Inter (January 2022) and Ipsos/CEVIPOF wave 12 (June 2022), stored as PDFs and parsed by `src/09` with built-in consistency checks. A Fondapol report (April 2022) was downloaded but is not used (no ownership items) | [P] |

## Cleaning and merging (`src/04`)
| ID | Decision | Status |
|---|---|---|
| D1 | Two recorded authors corrected, with evidence (`data/manual/author_corrections.csv`) | [P] |
| D2 | Group = the group recorded in the question; SOC and SOC-A merged | [A] |
| D4 | 14 NI questions excluded | [A] |
| D4b | **Open:** 4 NI-recorded questions by MPs whose group is known (Dordain RE, Vallaud SOC, Potier SOC, Larsonneur HOR). Excluded from the primary analysis; reassigned to that group in sensitivity check S5 | [A] |
| D5–D8 | Group size on 2022-06-29; small = below the median 39.5; left = LFI, SOC, ECOLO, GDR; status from AMO | [A] |
| D9 | `date_jo` is the publication date of the debates record; it is used for ISO-week strata (a Tuesday or Wednesday sitting is published on Wednesday or Thursday of the same week) | [I] |

## Text extraction (`src/03`)
T1–T5 as before: the questioner is identified from the chair's "La parole est à …"; the question runs until the floor is handed to the government; stage directions are removed. All 1,940 texts were extracted.

| ID | Decision | Status |
|---|---|---|
| T6 | **Stage directions are found by their wording, not by italic tags.** Found while checking V067 (QG1778): the source HTML left an `<i>` tag unclosed, so the old rule deleted 223 words, including the MP's actual question. The source also opens and closes italics in the wrong place elsewhere. Effect: 288 of 1,940 texts change, mostly by a few words (italic speech such as newspaper titles and Latin phrases kept; leftover stage directions removed); 12 truncated questions recover 30–223 words. Topics, groups and the author check are unchanged; 16 validation texts changed, and none of the recovered text contradicts a code | [I] |

## Data quality
| ID | Finding | Handling |
|---|---|---|
| Q1 | The official `analyse` field holds the same placeholder ("gardes champêtres territoriaux") in **all 27 records published 2023-06-21**; no transcript mentions it; the rubriques match the titles | `analyse` is not used anywhere; the inventory now shows transcript titles |
| Q2 | Some rare rubriques are obviously misindexed (e.g. "décorations, insignes et emblèmes" for an attack in Dublin) | **Not corrected by hand.** Quantified by the blind validation sample |

## Topic classification (`classification/`, `src/06`)
| ID | Decision | Status |
|---|---|---|
| C1 | 20 analysis topics; 1A/1B split (D1); 16 and 18 merged into 19 (D2) | [A] |
| C2 | Policy-substance coding of *outre-mer* (R3) | [A] |
| C3 | **Explicit rules R1–R4**, applied in order, with no hand corrections of individual records | [P] |
| C4 | **Scope of 21:** the constitutional or institutional status, autonomy or devolution of a named territory, overseas or metropolitan (CAP 2105 includes devolution). Assigned only via R3 and the title rule R4. **The 3 Corsica status questions are coded 21 by R4** | [P] |
| C5 | Reviewed rubriques: *élus* 20 → 12 and *femmes* 2 → 12 (R2, modal substance); *industrie* 1A confirmed (CAP 108); *sécurité des biens…* stays 12; *jeunes* stays 13; *religions et cultes* stays 2 (R1). For consistency, *enfants* 13 → 12 and *famille* 13 → 12 (CAP 1207/1208). Topic 12 grows from 216 to 278 | [P] |
| C6 | CAP deviations kept and documented: D3 sport and media in 23; D4 water in 7 | [P] |
| C7 | Detailed codes (`topic_detailed`), alternative codes (`alt_code` → S6) and secondary codes (S2) are all retained | [A] |
| C8 | Blind 100-question validation sample, seed 20240609, simple random sample; rubrique, topic and group hidden; party names masked | [A] |
| C9 | **[Superseded by C11, 20 Dec 2026; kept for the audit trail]** **Validation procedure: AI-assisted coding with researcher review, not independent human coding.** An AI model proposed codes and confidence levels for all 100; the researcher reviewed the 34 medium- and low-confidence cases, retained 33 and changed 1 (V087: 6 → 3, secondary 6); V067 was retained after its transcript was re-extracted in full (T6). The 66 high-confidence codes were accepted without individual review. Final file: `classification/validation/validation_sample_coded.csv` | [A] |
| C10 | **Validation results** (`outputs/tables/validation_results.md`): strict agreement 86% (95% CI 79–92%), lenient 91% (85–96%), Cohen's κ = 0.85 (0.77–0.91). **The coding scheme is not changed in response to these results.** Weakest topic: 12 (10 of 16 proposed-12 questions agreed); this is reported as a limitation and covered by sensitivity analysis S6 | [I] |
| C11 | **Validation procedure, corrected on the researcher's clarification (20 Dec 2026).** The researcher coded the 100 questions manually (primary code, secondary code, confidence high/medium/low) in the review spreadsheet, submitted on 19 Dec as `inspect validation_sample_review_draft.csv`, kept with its content unchanged as `classification/validation/validation_sample_original_coding.csv` (renamed and added to the repository on 20 Dec 2026). An AI-generated coding (ChatGPT) was explored but not submitted or used. The researcher then re-reviewed the 34 medium- or low-confidence cases and changed one (V087: 6 → 3, secondary 6); `validation_sample_coded.csv` is that spreadsheet plus these decisions. **Provenance of the superseded C9:** C9 rested on the researcher's message of 19 Dec ("I have completed an AI-assisted blind coding of the 100-question validation sample") and the instruction to "document the validation process as AI-assisted coding with researcher review, rather than independent human coding". The statements that an AI model proposed the codes and that the 66 high-confidence codes were "accepted without individual review", and the `review_status` labels ("AI code, …"), were added by Claude, inferred from that message and the confidence column; no file records who produced the codes. The labels were renamed to describe confidence and re-review only. Statistics are unchanged (C10). Remaining limitation: one coder, who also approved the coding scheme, so this is not inter-coder reliability | [A] |

## Issue ownership (`classification/issue_ownership_proposal.md`, `src/09`)
| ID | Decision | Status |
|---|---|---|
| O1 | 11 owner–topic pairs unchanged | [A] provisional |
| O2 | Salience, emphasis and ownership kept apart: CHES 2019 = party emphasis; Ipsos January 2022 and CEVIPOF June 2022 competence items = ownership; CEVIPOF concerns = public salience | [P] |
| O3 | **Prior-evidence grade per pair, fixed now:** strong = RN–9, RN–12, ECOLO–7; moderate = LFI–13, GDR–13, LR–1B; weak to moderate = SOC–13; weak = LFI–5, GDR–5, SOC–5, LR–12. Used for interpretation only | [P] |
| O4 | All 11 pairs form the confirmatory family, with a Holm correction; the report gives each pair's evidence grade and separates strongly from weakly supported expectations | [A] |
| O5 | No manifesto analysis: the literature, CHES, Ipsos and CEVIPOF are enough given the page limit | [A] |

## Inference
| ID | Decision | Status |
|---|---|---|
| A1 | RQ1: rarefied entropy; exact permutation (252 splits) and Spearman's ρ; **exploratory, with the small number of groups (10) acknowledged explicitly** | [A] |
| A2 | H2a: χ² with a **within-ISO-week permutation** p-value (primary); unrestricted and asymptotic p-values for comparison; Cramér's V | [P] |
| A3 | H2b: expected counts from the pooled corpus (not an unweighted average across groups); within-week permutation p for each pair; **Holm correction across the 11 pairs**; residuals reported descriptively | [A] |
| A4 | H2c: JSD; exact permutation over 210 four-group sets; bootstrap intervals | [P] |
| A5 | Sensitivity analyses S1 (overseas), S2 (secondary codes), S3 (pensions), S4 (*k*), S5 (NI reassigned), S6 (alternative codes, especially for the growth of topic 12) | [A] |
| A1b | RQ1 implementation: rarefied entropy as planned (k = 100, R = 2,000, seed 20240609); added a Monte Carlo stability check with 5 other seeds, because the groups' entropies are nearly tied. S5 questions coded with the same rubrique mapping (R1/R2; no R3 or R4 case). MP-level supplementary measure: MPs with at least 3 questions, each rarefied to 3. Nothing was changed after seeing the results | [I] |
| A2b | RQ2 implementation, fixed before the results were seen: B = 10,000, seed 20240609; ISO week of `date_jo`; the smallest attainable permutation p is 1/10,001, so the smallest Holm p is about 0.001. Cramér's V is reported together with its mean under the within-week null, because V is inflated in sparse tables (31% of cells have E < 5). **Topic-12 diagnostic** (announced before RQ2 was run): questions from *femmes*, *élus*, *enfants* and *famille* dropped. It is diagnostic only: the confirmatory H2b result is the primary coding with Holm correction | [I] |
| A4b | H2c implementation: JS distance on full counts (primary); S4 = distances on equal samples (k = 130, 500 draws); exact p over the 210 four-group sets; bootstrap interval for D (2,000 resamples within groups); classical MDS for the map | [I] |
| L1 | LDA (supplementary, exploratory): preprocessing as proposed; 3 formulas added to the custom list after inspecting token frequencies, before any model was fitted (*mme*, *groupe*, *apparenté*, the same categories as the approved list) | [I] |
| L2 | Choice of K fixed before fitting and blind to groups and hypotheses: K ∈ {10, 15, 20, 25, 30} × 5 seeds; best mean rank of NPMI coherence and cross-seed stability, ties → smaller K. Result: **K = 15** (best coherence, second-best stability); the most typical seed (4) is kept. No group-level LDA results were computed | [I] |
| L3 | LDA topic labels were written by the researcher after reading the top words and example questions (`classification/lda_topic_labels.csv`); they are used for display only | [I] |
| L4 | **LDA robustness check** (`src/14`): the CAP analysis stays primary. H1, H2a and H2c re-estimated with the same procedures on dominant LDA topics, and H1/H2c also on mean document-topic probabilities. **H2b: CAP–LDA correspondence fixed before any group-level LDA result** (`classification/lda_cap_correspondence.csv`): an LDA topic labelled with the same domain that has ≥ 50% of its dominant questions in the CAP topic. This gives 6 exploratory pairs (RN–immigration, RN/LR–policing and justice, LFI/GDR/SOC–pension reform), with Holm across the 6. ECOLO–environment, LR–public finances and the three labour pairs have no clear counterpart and are not assessed | [I] |
| L5 | LDA model sensitivity (`src/15`): H1 and H2c recomputed for all 25 models of the selection grid; all are reported, none is selected | [I] |
| A6 | Not modelled: dependence between questions by the same MP (stated as a limitation) | [I] |

## Exclusions summary
| Stage | Questions |
|---|---|
| Raw | 1,940 |
| Non-attached (NI) excluded | −14 |
| **Analysed** | **1,926** |
