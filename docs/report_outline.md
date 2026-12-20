# Final report outline (ACM format, 4–5 pages)

**Format assumption.** `acmart` two-column `sigconf` template. One page holds about 900–1,000 words of text without floats. Budget: **about 3,000 words, 3 figures, 2 tables**. If references count towards the limit, shorten §2.

**Working title.** *A Shared Agenda, Selectively Emphasised: Issue Attention in French Questions au Gouvernement, and Why Measurement Matters*

**Central argument, stated in one sentence (abstract, introduction and conclusion all repeat it).**
Parliamentary groups in the 16th legislature share a large common agenda and differentiate themselves through selective attention to a few issues. Conclusions about issue ownership and ideological agenda similarity depend partly on how attention is measured and on how finely topics are defined.

---

## Abstract (≈150 words)
- **Context:** QAG is the most visible arena of parliamentary agenda-setting; 1,926 questions, 10 groups, 2022–2024.
- **Approach:** official rubriques mapped to the CAP scheme (validation κ = 0.85); rarefied entropy, permutation tests within weeks, Jensen–Shannon distances; LDA as an alternative measure.
- **Findings:**
  - no evidence that small groups concentrate their attention more;
  - topic distributions differ, but modestly;
  - clear emphasis by issue owners on a few issues (RN immigration, ECOLO environment, the left on pensions);
  - left-bloc agenda similarity appears only with the text-based measure.
- **Contribution:** a substantive contribution and a methodological one, as stated above.

**CCS concepts / keywords.** Applied computing → Law, social and behavioral sciences. Keywords: parliamentary questions, issue ownership, agenda-setting, topic models, measurement.

---

## 1 Introduction (≈0.4 pages)
- **Puzzle:** QAG gives every group a weekly national stage. Do groups use it to spread attention widely or to specialise, and do they differentiate on the issues they own?
- **RQ1 and RQ2:** stated with H1 and H2a–c, unchanged (one line each).
- **The two contributions,** stated explicitly as above.
- **Road map:** one sentence.

## 2 Background and expectations (≈0.4 pages)
- **Attention constraints and niche parties:** small groups have fewer MPs to cover many portfolios, which motivates H1 (Green-Pedersen 2007; Meguid 2005; Wagner 2012).
- **Issue ownership:** three concepts, one sentence each — salience (public), emphasis (party behaviour, our dependent variable), ownership (voters' perceptions) (Petrocik 1996; Walgrave et al. 2012). Parliamentary questions as emphasis (Green-Pedersen & Mortensen 2010; Vliegenthart & Walgrave 2011).
- **The 11 pairs:** fixed before analysis from CHES 2019, Ipsos (January 2022) and CEVIPOF (June 2022), and graded strong, moderate or weak. The full table goes in the appendix or repository; the text names only the grades.
- **H2c:** NUPES ran a joint programme in 2022, so we expect a left bloc close in agenda.

## 3 Data and measurement (≈0.7 pages)
- **Data:** Assemblée nationale open data (QAG and AMO).
  - 1,940 questions; 14 from non-attached MPs excluded; 1,926 analysed.
  - Group recorded in each question; SOC and SOC-A merged; size = seats on 29 June 2022.
  - The MP's own words are extracted from the transcript.
  - Data-quality notes (one sentence each): a placeholder subject line in the official data, and corrected transcript markup.
- **Primary measure, CAP:**
  - rubriques mapped to 20 CAP-based topics with explicit rules R1–R4;
  - overseas questions coded by substance;
  - territorial status as topic 21.
- **Validation:** 100 random questions coded blind. The coding was done **manually by the researcher** (single coder; corrected 20 Dec 2026, decisions log C11, which supersedes the earlier "AI-assisted" wording). Results: 86% agreement, κ = 0.85 (0.77–0.91). Law & crime is the least reliable category.
- **Alternative measure, LDA:**
  - spaCy lemmas, nouns and adjectives only, with parliamentary formulas removed;
  - K = 15, chosen by a coherence and stability rule fixed in advance;
  - agreement with CAP: NMI 0.44, ARI 0.30.
  - Its role is to say what the text groups together, not to replace CAP.
- **Table 1 (single column), the groups:** seats, questions, questions per seat, rarefied entropy (CAP and LDA, normalised) and bloc or status. This table also carries the RQ1 result.

## 4 Methods (≈0.4 pages)
- **RQ1:** Shannon entropy on 100-question samples (2,000 draws); exact split test over 252 splits and exact Spearman's ρ; exploratory.
- **H2a:** χ² with group labels shuffled **within ISO weeks** (B = 10,000), keeping the weekly news agenda fixed; Cramér's V compared with its value under the null.
- **H2b:**
  - adjusted residuals measured against the **pooled corpus distribution**, not an average across groups;
  - one-sided permutation p-values for each pair; Holm correction across the 11 pairs;
  - substantive size reported as percentage-point differences.
- **H2c:** Jensen–Shannon distance; D = mean left–other distance minus mean left–left distance; exact test over the 210 four-group sets.
- **Sensitivity checks:** S1 overseas, S3 pensions, S6 alternative codes; topic-12 diagnostic. One sentence; details in the appendix or repository.
- **LDA robustness:** the same procedures; H2b only for 6 pairs whose LDA counterpart was defined in advance.

## 5 Results (≈1.3 pages): organised around the argument, not around every test

### 5.1 A shared agenda (RQ1 and H2a)
- **Spread of attention:** every group spreads its questions over 12–15 effective topics, and normalised entropy is close for all groups (0.84–0.90).
- **H1 not supported:** large minus small groups = 0.02 bits, p = 0.31; the same with LDA.
  - **Wording:** "no evidence of a size effect", **not** "no relationship". There are only 10 groups, the smallest attainable p is 0.004 and power is low; an effect of moderate size cannot be ruled out.
- **H2a supported, but modest:** V = 0.16, against 0.10 expected without any association. Most of the table is shared ground, and the differences concentrate in a few cells.
- **Figure 1 (full width), residual heatmap:** groups × topics, with the 11 ownership pairs boxed. It shows the shared ground (pale cells) and selective emphasis (a few dark cells) at a glance.

### 5.2 Selective emphasis (H2b)
- **Confirmatory result:** 4 of the 11 pairs hold after Holm — ECOLO–environment (+13.5 pts), RN–immigration (+7.6), GDR–welfare (+7.7) and SOC–welfare (+7.1).
- **The evidence grades track the results:** 2 of 3 strong pairs hold, against 0 of 4 weak ones.
- **Figure 2 (single column), the ownership-pairs plot:** percentage-point difference and residual; grey dots for the sensitivity checks.
- **Narrow emphasis versus ownership of a broad domain** (the key interpretive move):
  - The **GDR and SOC welfare results disappear when pension questions are excluded** (S3), and LFI stands out only on the LDA pension topic. The left's emphasis is specific to the 2023 pension reform, not ownership of welfare as a whole.
  - **RN on crime:** not significant for the broad CAP topic (Holm p = 0.10). It is significant for a narrower definition: the CAP diagnostic and S6, and the LDA policing and justice topic. RN emphasises policing and order, not the wider domain that also includes violence against women and children or against elected officials.
- **No equivalent LDA topic is not contradictory evidence.** Five pairs, including ECOLO–environment, have no clear LDA counterpart; they are unassessable, not refuted.

### 5.3 Agenda similarity of the left (H2c)
- **CAP: not supported.** D = 0.037, p = 0.12, ranked 26th of 210 sets.
- **LDA: supported.** p = 0.024 with dominant topics and 0.005 with full probabilities.
- **Table 2 (single column), the robustness table:** about 8 rows comparing CAP and LDA for H1, H2a, the key H2b pairs and H2c.

## 6 Robustness and measurement (≈0.5 pages): the methodological contribution
- **Why H2c diverges:** three mechanisms, each with its evidence.
  1. **Pension reform as its own topic.** The four left groups put 9–18% of their questions on the LDA pension topic, against 1–8% for the others. CAP folds pensions into welfare. CAP points the same way: excluding pensions shrinks D from 0.037 to 0.020.
  2. **Environment as a broader topic in LDA.** ECOLO's main LDA topic (ecological transition & transport) is also prominent for RE and DEM, so ECOLO's CAP distinctiveness, which drives the left–left distances apart, is diluted.
  3. **Shared political vocabulary.** LDA groups words, so the common NUPES rhetoric can make the left look closer. With these data it cannot be separated from a shared agenda (e.g. the "Republic, extremism & liberties" topic).
- **Model dependence, worded carefully:** H2c holds in most of the 25 LDA fits from the selection grid. These are **refits on the same texts and preprocessing, not independent replications**: they show the result is not a quirk of one fit, not that it is confirmed.
- **Lesson:** agenda similarity and ownership depend on topic granularity. A coarse, policy-area scheme (CAP) and a finer, event- and language-based scheme (LDA) answer slightly different questions.

## 7 Discussion and implications (≈0.5 pages)
- **Substantive:**
  - QAG works as a shared national agenda, with partisan differentiation at the margin.
  - Small groups do not specialise. One plausible reason: the QAG allocation gives them **more questions per seat** (4.4–8.4, against 2.0–3.7 for large groups), so the attention constraint behind H1 may not bind. [Check the allocation rule in the Règlement de l'Assemblée nationale and the Conférence des présidents before citing it.]
  - **Policy-topic versus territorial concentration (S1):** small groups representing overseas territories (GDR, LIOT) concentrate on a territory, not on fewer policy topics.
- **Policy relevance:**
  - Parliamentary monitoring tools and public dashboards that rely on official rubriques should document their topic granularity. Event-driven issues (pension reform) can dominate, or vanish, depending on the scheme.
  - Issue-ownership claims based on attention should specify whether they mean a narrow issue or a broad domain.

## 8 Limitations (≈0.25 pages, bullet-style paragraph)
- **Power:** only 10 groups, so RQ1 is exploratory.
- **Clustering:** repeated questions by the same MP aren't modelled.
- **Classification:** law & crime is the least reliable category, and the validation has a single coder (decisions log C11).
- **LDA:** wording and agenda are confounded.
- **Inference:** the sensitivity checks are descriptive (not corrected across specifications).
- **Scope:** one legislature, cut short by dissolution; the 2023 pension reform dominated it.

## 9 Conclusion (≈0.15 pages)
Restate the two contributions in two sentences. Add one sentence of future work: MP-level models, other legislatures, and validated dictionaries for narrow issues.

## Reproducibility statement (2 lines)
Public data, scripts 01–15, fixed seeds, pinned versions; every output is regenerated byte-identically.

## References (≈15–18; verify every entry against the course reading list)
- **Theory:** Petrocik 1996; Budge & Farlie 1983; Walgrave, Lefevere & Tresch 2012; Green-Pedersen 2007; Green-Pedersen & Mortensen 2010; Vliegenthart & Walgrave 2011; Meguid 2005; Wagner 2012.
- **Data:** CAP codebook (Jones et al.); CHES (Jolly et al. 2022); Ipsos (France Inter, 2022); Ipsos/CEVIPOF wave 12 (2022); Assemblée nationale open data.
- **Methods:** Haberman 1973 (residuals); Holm 1979; Lin 1991 (Jensen–Shannon divergence); Blei, Ng & Jordan 2003 (LDA); Bouma 2009 (NPMI); Grimmer & Stewart 2013 (text as data, validation).

---

## What is left out of the main text (repository or appendix only)
- the RQ1 figures (Table 1 carries the result);
- the full CHES and survey evidence tables;
- every sensitivity specification except S1, S3, S6 and the topic-12 diagnostic;
- the MDS map and the Jensen–Shannon distance heatmap;
- the LDA model-selection figure and the LDA × CAP heatmap;
- the MP-level entropy and the Monte Carlo seed checks;
- the full table of the 25 LDA models.

## Figures and tables still to produce
- **Table 2:** a compact robustness table (≈8 rows) drawn from `outputs/tables/lda_robustness.csv`.
- **Table 1:** the groups table (seats, questions, questions per seat, normalised entropy for CAP and LDA, status).
- **Optional figure:** D for CAP, CAP without pensions, LDA dominant and LDA probabilities, as a single-column dot chart for §5.3 and §6. It could replace part of Table 2 if space is tight.
- **Figure 1:** check that the heatmap is legible at full width in the ACM template (fonts of at least 7 pt when printed).
