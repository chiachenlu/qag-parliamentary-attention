# Topic classification (revised after review)

**Status:** the general approach is approved. This revision makes the coding rules explicit, applies them consistently, clarifies the scope of topic 21, and adds the blind validation sample. **No group × topic result has been computed.** `src/06_apply_topic_mapping.py` reports topic counts for the whole corpus only.

## Files

| File | Content |
|---|---|
| `topic_scheme.csv` | 22 detailed codes → **20 analysis codes** (16 and 18 merged into 19). Scope and CAP deviations are in the `note` column |
| `rubrique_to_topic_proposal.csv` | One row per rubrique: `code`, `alt_code` (alternative, used in S6), `rule` (R1/R2/R3), `confidence`, `note` |
| `question_level_recodes_proposal.csv` | Rule R3: 109 *outre-mer* questions and 12 without a rubrique, each with a secondary code where mixed (used in S2). Group not shown |
| `validation/` | Blind 100-question validation sample and instructions |
| `rubrique_inventory.csv` | Each rubrique with its count and example **transcript titles** |
| `issue_ownership_proposal.md` | H2b pairs, French evidence, test procedure |

## Coding rules (applied in this order; later rules override earlier ones)

| Rule | Applies to | Coding | Questions |
|---|---|---|---|
| **R1 label** | rubriques whose label names a **policy domain** (e.g. *industrie*, *climat*) | the CAP master-codebook placement of that domain | 1,624 |
| **R2 modal substance** | rubriques whose label names a **population or actor** (*femmes, jeunes, enfants, élus, étrangers, personnes âgées, …*), since the label alone has no policy content | the CAP placement of the **most common policy substance** among the rubrique's question titles | 181 |
| **R3 question level** | the rubrique *outre-mer* (a place, not a policy) and missing rubriques | each question coded by substance from its title, and from its text when the title is vague | 121 |
| **R4 territorial status** | **every** question, by a fixed title rule: a named territory *and* a status term (avenir constitutionnel/institutionnel, autonomie, statut, relations entre l'État et …, communauté d'archipel, dévolution) | 21 (CAP 2105, "territorial and dependency issues and **devolution**") | 6 matches: 3 Corsica, 3 already coded 21 |

**Individual records are never corrected by hand** (your point 5). Where a rubrique is obviously misindexed, its questions keep the rubrique's code. The validation sample measures how much error this leaves.

## Documented deviations from the CAP master codebook
| ID | Deviation | Why | Sensitivity |
|---|---|---|---|
| D1 | CAP 1 Macroeconomics split into **1A** (economy, industry, cost of living) and **1B** (public finances, taxation) | needed to test LR – public finances | S6 does not merge them |
| D2 | **16 Defence (9 questions) and 18 Foreign trade (5) merged into 19** for analysis | too rare to estimate | detailed codes kept in `topic_detailed` |
| D3 | **Sport** (CAP 1526, Domestic Commerce) and **broadcasting and press** (CAP 1707, Technology) kept together in **23 Culture, media & sport** | one recognisable culture-media-sport field; keeps the approved 20-topic structure | S6 uses the CAP placements (15, 17) |
| D4 | **Water resources** (CAP 2104, Public Lands) placed in **7 Environment** | keeps 21 a territorial-status category | S6 uses 21 |

CAP placements were checked against the online master codebook (comparativeagendas.net, version 1.1):
- industrial policy is 108 (1);
- family issues **including domestic violence and child welfare** are 1208 (12);
- child abuse is 1207 (12);
- childcare is 1308 (13);
- unemployment insurance is 503 (5);
- abortion is 208 (2);
- disaster relief is 1523 (15);
- devolution is 2105 (21);
- youth organisations are 1305 (13).

## Point 3: scope of topic 21 and Corsica
- **Topic 21, "Territorial status & devolution", covers questions about the constitutional or institutional status, autonomy or devolution of a named territory, overseas or metropolitan.** CAP 2105 explicitly includes devolution, so Corsica's autonomy process belongs here as much as New Caledonia's electoral reform. Within the *outre-mer* rubrique (R3), 21 is also used for general overseas policy.
- Topic 21 is never assigned through a rubrique. It is assigned only through R3 and R4.
- **Corsica:** the three status questions (876 "Relations entre l'État et la Corse", 1539 "Avenir constitutionnel de la Corse", 1806 "Projet d'autonomie de la Corse") are coded 21 by R4. Other Corsica questions are coded by substance through their rubrique: hospital funding (3), a shipwreck off the coast (7).
- Topic 21 now has **23 questions**: 20 overseas and 3 Corsica.

## Point 4: review of the ambiguous rubriques (titles read in full; groups not shown)
| Rubrique (n) | Rule | Composition of titles | Code (was) | Alternative (S6) |
|---|---|---|---|---|
| sécurité des biens et des personnes (57) | R1 | crime, insecurity, public order ≈ 44; civil protection, firefighters, wildfires ≈ 11; 1 health | **12** (12), now *clear* | — |
| jeunes (14) | R2 | national service (SNU) 5, youth precarity 3, screens and education 3, other 3; no clear mode. CAP has no national-service code; youth organisations are 1305 | **13** (13) | 6 |
| élus (13) | R2 | violence and threats against elected officials 10 | **12** (20) | 20 |
| religions et cultes (3) | R1 | all 3 about fighting radical Islamism; R1 codes the label (religion, CAP 207) | **2** (2) | 12 |
| industrie (42) | R1 | reindustrialisation and sovereignty ≈ 18, plant closures and rescues ≈ 15, energy costs 3; CAP 108 Industrial Policy confirmed | **1A** (1A), now *clear* | — |
| femmes (22) | R2 | violence against women and femicides 11, gender equality ≈ 6, other 5; CAP 1208 places domestic violence under 12 | **12** (2) | 2 |

**Knock-on changes from applying the same rules consistently:**
- *enfants* (25) moves 13 → **12**. Child protection and child abuse are the modal substance (12 of 25), and CAP places child welfare in 1208 and child abuse in 1207.
- *famille* (2) moves 13 → **12**. CAP 1208 Family Issues.

These moves, all decided on codebook grounds and with no group results, take **topic 12 from 216 to 278 questions**. Topic 12 is part of two RN and LR ownership pairs. **Sensitivity S6 reverses every judgement code** (12 → 206 questions), so you can see whether the H2b conclusions for those pairs depend on these choices.

## Data-quality finding: the "gardes champêtres" subject line
- **The data, not the extraction.** In the **official raw JSON**, all **27 questions published on 21 June 2023** (QG978–QG1005, one sitting) have the same `analyse` value: "Tenue et l'équipement des gardes champêtres territoriaux - police rurale".
- **None of their transcripts mentions "champêtre".** No question on rural police exists anywhere in the dataset.
- **The rubrique is fine.** Each record's `rubrique` matches its transcript title (e.g. "catastrophes naturelles" ↔ "TREMBLEMENT DE TERRE DANS L'OUEST"; "sports" ↔ "DIFFUSION TÉLÉVISÉE DES MATCHS DE LA COUPE DU MONDE DE FOOTBALL FÉMININ").
- **Conclusion:** this is a copy-paste error in the official *subject-line* field for that sitting. The title extraction (`src/03`) reads the transcript itself, separately from `analyse`. The text appeared under six rubriques in the old inventory only because that file showed `analyse` examples. **The inventory now shows transcript titles**, and `analyse` is not used anywhere in the analysis.

## Sensitivity codings produced by `src/06` (`data/interim/qag_topics_proposal.csv`)
| Column | Coding | Questions that change |
|---|---|---|
| `topic` | primary (analysis codes) | — |
| `topic_detailed` | primary before merging 16 and 18 | — |
| `topic_s1_overseas` | S1: all *outre-mer* questions = 21 | 89 |
| `topic_s2_secondary` | S2: secondary codes of the question-level recodes | 53 |
| `topic_s6_alt` | S6: alternative codes for all 33 judgement rubriques | 241 |
| `is_pension` | S3: flag (title mentions "retraite" or rubrique "retraites …") | 115 flagged |

## Validation results
Manual blind coding by the researcher (single coder; an AI-generated coding was explored but not used; decisions log C11): strict agreement **86%** (95% CI 79–92%), lenient 91%, Cohen's κ **0.85** (0.77–0.91). Full table: `outputs/tables/validation_results.md`. The scheme was not changed in response.

## Point 5 in your review: blind validation
See `validation/README.md`. 100 questions drawn with seed 20240609 (95 rubrique-coded, 5 question-level). Rubrique, proposed topic and group are hidden, and party names in the texts are masked.
