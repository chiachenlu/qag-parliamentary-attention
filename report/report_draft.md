# A Shared Agenda, Selectively Emphasised: Issue Attention in French *Questions au Gouvernement*, and Why Measurement Matters

*First draft, not yet shortened to the 4–5 page ACM limit. Every number comes from the result files in `outputs/`; the file is named in an HTML comment where a number first appears, so that it can be checked. Square-bracketed notes are for the author and must be removed before submission.*

<!-- Format: to be moved into the acmart sigconf template. Budget for the final version: ~3,000 words, 3 figures, 2 tables. -->

---

## Abstract

*Questions au Gouvernement* (QAG) give every parliamentary group in the French National Assembly a weekly, televised opportunity to set the political agenda. Do groups use this stage to spread their attention widely or to specialise, and do they emphasise the issues they are seen to own? We analyse all 1,926 QAG asked by the ten parliamentary groups of the 16th legislature (2022–2024). Our primary measure maps the Assembly's official subject headings (*rubriques*) to a classification based on the Comparative Agendas Project (CAP); a blind validation on 100 questions gives κ = 0.85. We use rarefied entropy, permutation tests within weeks, and Jensen–Shannon distances, and repeat the analyses with a topic model (LDA) as an alternative measure. We find no evidence that small groups concentrate their attention more than large ones (an exploratory analysis). Topic distributions differ across groups, but only modestly: most of the agenda is shared. Differentiation lies in selective emphasis on a few issues: the RN on immigration, the Ecologists on the environment, and two left groups on the 2023 pension reform. Agenda similarity within the left bloc is not supported with the CAP measure, but appears with the text-based measure. Parliamentary groups therefore share a large common agenda and differentiate themselves through selective attention to a few issues; conclusions about issue ownership and ideological agenda similarity depend partly on how attention is measured and on how finely topics are defined.

**CCS concepts.** Applied computing → Law, social and behavioral sciences.
**Keywords.** parliamentary questions, issue ownership, agenda-setting, topic models, measurement.

---

## 1 Introduction

Question time is the most visible arena of parliamentary agenda-setting in France. Every week the National Assembly holds sessions of *Questions au Gouvernement* (QAG), broadcast live, in which each parliamentary group puts questions to ministers. The number of questions is shared out among groups in advance, and each group decides which issues to raise. [Check the allocation rule and the broadcast arrangements against the Règlement de l'Assemblée nationale before submission.] QAG therefore show what groups *choose* to put on the national agenda when the government must answer in public.

This paper asks two questions about these choices in the 16th legislature (July 2022 to the dissolution of June 2024), a period with no absolute majority, ten parliamentary groups and a dominant controversy over the 2023 pension reform.

**RQ1 (exploratory).** Do smaller parliamentary groups have lower topic entropy in their QAG than larger groups?
- **H1.** Smaller groups concentrate their questions on fewer policy topics, so their topic entropy is lower than that of larger groups.

**RQ2.** Does the distribution of QAG topics differ across parliamentary groups?
- **H2a.** Topic distributions differ significantly across groups.
- **H2b.** Groups give a larger share of their questions to the issues they own (11 owner–topic pairs specified in advance).
- **H2c.** The average topic distance between left-wing groups (LFI, SOC, ECOLO, GDR) is smaller than the average distance between left-wing and other groups.

The paper makes two contributions. **Substantively**, it shows that parliamentary groups share a large common agenda and differentiate themselves through selective attention to a few issues, rather than through broad specialisation. **Methodologically**, it shows that conclusions about issue ownership and ideological agenda similarity depend partly on how attention is measured and on how finely topics are defined: a policy-area classification and a text-based topic model agree on most results but diverge on the agenda similarity of the left.

Section 2 sets out the expectations, Section 3 the data and measures, Section 4 the methods, Section 5 the results, Section 6 the robustness of the results to the measure, and Sections 7–9 discuss implications and limitations.

## 2 Background and expectations

**Attention constraints and small groups.** Parties have limited attention and must choose which issues to emphasise [Green-Pedersen 2007]. Small parties, and niche parties in particular, are often expected to compete on a narrow set of issues rather than across the full policy spectrum [Meguid 2005; Wagner 2012]. In parliament, a small group also has fewer members to follow many policy portfolios. This motivates H1: smaller groups should concentrate their questions on fewer topics.

**Salience, emphasis and ownership.** We keep three concepts apart. *Salience* is how important the public considers an issue. *Emphasis* is how much attention a party gives an issue; it is our dependent variable. *Ownership* is the voters' perception that a party is the most competent on an issue, or the party most associated with it [Petrocik 1996; Walgrave, Lefevere and Tresch 2012]. Issue-ownership theory expects parties to emphasise the issues they own [Budge and Farlie 1983; Petrocik 1996], and parliamentary questions are a standard measure of party emphasis [Green-Pedersen and Mortensen 2010; Vliegenthart and Walgrave 2011].

**The ownership pairs.** H2b tests 11 owner–topic pairs fixed before any group-level result was computed. Each pair was graded by the strength of prior evidence from sources measured *before* the legislature: party emphasis in the Chapel Hill Expert Survey 2019 [Jolly et al. 2022], and issue-competence items in two French surveys, Ipsos for France Inter (January 2022) and the Ipsos–CEVIPOF–Fondation Jean-Jaurès–*Le Monde* French Election Study (ENEF 2022), wave 12 (June 2022). The grades are: **strong** for RN–immigration, RN–law and crime, and ECOLO–environment; **moderate** for LFI–social welfare, GDR–social welfare and LR–public finances; **weak to moderate** for SOC–social welfare; and **weak** for LFI–labour, GDR–labour, SOC–labour and LR–law and crime. The grades are used for interpretation only. [The full evidence table is in `classification/issue_ownership_proposal.md` and `outputs/tables/ownership_evidence_*.csv`; give it as an appendix or a repository link.]

**The left bloc.** In 2022 the four left-wing parties ran on a joint programme and joint candidacies (NUPES). If a shared programme translates into a shared parliamentary agenda, the four left groups should be closer to each other in their topic distributions than to other groups (H2c).

## 3 Data and measurement

### 3.1 Data

We use the open data of the Assemblée nationale for the 16th legislature: the QAG file, which contains every question with its author, the author's group at the time of the question, the official subject heading (*rubrique*) and the transcript, and the AMO file of members, mandates and parliamentary bodies, which gives group memberships and group sizes. The two files are joined on the identifiers of members (PA…) and bodies (PO…); all 1,940 author identifiers match. <!-- data/processed/exclusions_log.csv; quality_report.md -->

Of the 1,940 questions published between 13 July 2022 and 6 June 2024, 14 were asked by non-attached members (NI) and are excluded, leaving **1,926 questions by 573 members of ten groups**. A question's group is the group recorded in the question; the Socialist group's two body identifiers in the data (SOC and SOC-A) are merged. Group size is the number of seats on 29 June 2022, at the start of the legislature. Groups are classed as small or large at the median size (39.5 seats): RE (172), RN (89), LFI (75), LR (62) and DEM (48) are large; SOC (31), HOR (30), ECOLO (23), GDR (22) and LIOT (16) are small. The left bloc is LFI, SOC, ECOLO and GDR. RE is the presidential group; DEM and HOR are its government partners; the other groups are in opposition.

The member's own words are extracted from the transcript, from the moment the chair gives the floor until the government answers, with stage directions removed. Two data-quality issues are documented. First, the official summary field holds the same placeholder text in all 27 records published on 21 June 2023; it is not used. Second, unbalanced formatting tags in the published transcripts truncated some questions when stage directions were identified by their typography; identifying them by their wording instead recovered 30 to 223 words in 12 questions, without changing any topic code.

### 3.2 Primary measure: CAP-based topics from official rubriques

Each question carries an official *rubrique* assigned by the Assembly. We map the 1,926 questions to **20 analysis topics** derived from the Comparative Agendas Project (CAP) master codebook [Baumgartner, Breunig and Grossman 2019], using four explicit rules applied in order and no hand corrections of individual questions: R1 the rubrique's label, R2 the modal substance of its questions when the label is ambiguous, R3 question-level coding for broad rubriques (such as *outre-mer*, overseas territories, which are coded by policy substance), and R4 a title rule for questions on the institutional status of a territory, coded as topic 21. Four documented deviations from CAP are retained: the economy is split into economy and cost of living (1A) and public finances (1B); defence and foreign trade are merged into international affairs (19); sport and media stay in culture (23); and water stays in the environment (7). [Rules and deviations: `classification/README.md`.]

**Validation.** We drew 100 questions at random (fixed seed) and coded them blind: the coder saw only the title and the text, with party names masked, never the rubrique, the proposed topic or the group. **The coding was AI-assisted with researcher review, not independent human coding.** An AI model proposed a code, an optional secondary code and a confidence level for each question; the researcher reviewed all 34 medium- or low-confidence proposals, changed one and retained the rest, and accepted the 66 high-confidence codes without individual review. Agreement between the rubrique-based topic and the blind code is 86% (95% bootstrap CI 79–92%), 91% when secondary codes are allowed, and Cohen's κ = 0.85 (0.77–0.91). <!-- outputs/tables/validation_results.md --> The weakest category is law and crime (topic 12): 10 of the 16 questions proposed as topic 12 were coded 12 blind. Because this topic matters for two ownership pairs (RN and LR), we check the conclusions on it against alternative codings (Section 4.5). The coding scheme was not changed in response to the validation results.

### 3.3 Alternative measure: LDA topics from the question texts

As an alternative and supplementary measure, we fit Latent Dirichlet Allocation [Blei, Ng and Jordan 2003] to the members' texts. The texts are lemmatised with spaCy (French model `fr_core_news_sm`); only nouns, proper nouns and adjectives are kept, and stopwords and parliamentary formulas (forms of address, group names) are removed, which gives a vocabulary of 3,818 lemmas. The number of topics was chosen before any group-level result was computed, by a rule fixed in advance: among K ∈ {10, 15, 20, 25, 30}, each fitted with five seeds, take the K with the best mean rank of topic coherence (NPMI [Bouma 2009]) and cross-seed stability. The rule selects **K = 15** (best coherence, second-best stability); we keep the most typical of the five fits. <!-- outputs/tables/lda_results.md --> Topic labels were written after reading the top words and example questions and are used for display only.

The two measures overlap but are not interchangeable: between the dominant LDA topic and the CAP topic, normalised mutual information is 0.44 (0.03 when CAP codes are shuffled) and the adjusted Rand index is 0.30. Some LDA topics correspond closely to a CAP topic (immigration, agriculture, health, foreign affairs), while others cut across CAP topics (cost of living, energy and economy) or isolate a single event (the pension reform). The role of LDA here is to show what the texts themselves group together, not to replace the validated CAP measure.

**Table 1. Parliamentary groups: size, questions and the spread of their attention.**

| Group | Status | Seats | Questions | Questions per seat | Effective topics (CAP) | Normalised entropy, CAP | Normalised entropy, LDA |
|---|---|---:|---:|---:|---:|---:|---:|
| RE | Majority | 172 | 346 | 2.01 | 14.4 | 0.89 | 0.93 |
| RN | Opposition | 89 | 277 | 3.11 | 13.2 | 0.86 | 0.88 |
| LFI | Opposition, left | 75 | 278 | 3.71 | 14.0 | 0.88 | 0.92 |
| LR | Opposition | 62 | 208 | 3.35 | 14.4 | 0.89 | 0.88 |
| DEM | Government partner | 48 | 138 | 2.88 | 14.7 | 0.90 | 0.92 |
| SOC | Opposition, left | 31 | 136 | 4.39 | 14.2 | 0.89 | 0.91 |
| HOR | Government partner | 30 | 135 | 4.50 | 14.3 | 0.89 | 0.93 |
| ECOLO | Opposition, left | 23 | 137 | 5.96 | 12.4 | 0.84 | 0.91 |
| GDR | Opposition, left | 22 | 137 | 6.23 | 14.3 | 0.89 | 0.86 |
| LIOT | Opposition | 16 | 134 | 8.38 | 14.4 | 0.89 | 0.90 |

*Rarefied Shannon entropy over samples of 100 questions (2,000 draws). Effective topics = 2^H. Normalised entropy = H / log2(number of topics): 20 for CAP, 15 for LDA (dominant topic). Groups with more than 39.5 seats (the median) are "large": RE to DEM. Seats on 29 June 2022.* <!-- outputs/tables/rq1_results.md; outputs/tables/lda_robustness.md -->

## 4 Methods

### 4.1 RQ1: concentration of attention

Attention is measured with Shannon entropy over the 20 topics; the maximum is log2 20 = 4.32 bits. Because the plug-in entropy of a group that asks fewer questions is biased downwards, each group's entropy is computed on random samples of 100 questions (rarefaction), averaged over 2,000 draws with a fixed seed. H1 is assessed with two exact statistics: T, the mean entropy of the five large groups minus that of the five small groups, compared with all 252 ways of splitting ten groups into two sets of five; and Spearman's ρ between seats and entropy, compared with all 10! orderings. Both tests are one-sided. With ten groups, the smallest attainable p-value of the split test is 1/252 ≈ 0.004 and power is low, so **RQ1 is exploratory**. Size is also confounded with other traits: three of the five small groups are left-wing, HOR is a government partner, and small groups ask more questions per seat.

### 4.2 H2a: do topic distributions differ?

We compute Pearson's χ² for the 10 × 20 table of groups by topics. Its p-value is obtained by permuting group labels **within ISO weeks** (71 weeks, B = 10,000): this keeps each group's weekly number of questions and each week's topic mix fixed, so that the test is not driven by the shared news agenda of a given week, and it also deals with the many sparse cells (31% of expected counts are below 5). The effect size is Cramér's V, reported together with its mean under the within-week null, because V is inflated in sparse tables.

### 4.3 H2b: issue ownership

For each owner–topic pair, the expected count is what the group would ask on the topic if it followed the **pooled distribution of all questions**, E = n_g × n_t / N; this baseline is weighted by question counts and includes the group itself, and it is not an unweighted average of the other groups. We report the group's share against the pooled share in percentage points, and the adjusted standardised residual [Haberman 1973]. The one-sided p-value for each pair is obtained with the within-week permutation (B = 10,000), and a **Holm correction** [Holm 1979] is applied across the 11 pairs at a family-wise α of 0.05. **The 11 pairs, with the Holm correction, are the confirmatory test of H2b.**

### 4.4 H2c: proximity of the left bloc

Distances between groups are Jensen–Shannon distances (base 2) between their topic distributions [Lin 1991]. The statistic D is the mean of the 24 left–other distances minus the mean of the 6 left–left distances; H2c predicts D > 0. Its p-value is exact: the observed D is compared with D for all C(10,4) = 210 sets of four groups, which asks whether the actual left bloc is tighter than an arbitrary set of four groups. A bootstrap of questions within groups (2,000 resamples) gives an interval for D.

### 4.5 Sensitivity analyses and the LDA robustness check

Every analysis is repeated under alternative codings fixed in advance; these checks are descriptive and are not corrected for multiplicity across specifications. The main text reports four of them: **S1** codes all overseas questions as one territorial category (topic 21); **S3** excludes the 115 questions on pensions; **S6** uses alternative codes for all 33 rubriques that required a judgement; and a **topic-12 diagnostic**, announced before RQ2 was run, drops the four rubriques whose placement in law and crime follows CAP but may be counter-intuitive (*femmes*, *élus*, *enfants*, *famille*). The others (secondary codes, other sample sizes, and the reassignment of four non-attached questions to their authors' groups) are in the repository.

The LDA robustness check applies the same procedures to the dominant LDA topic of each question and, for H1 and H2c, to the mean topic probabilities of each group. For H2b, only pairs with a clear LDA counterpart are assessed. The correspondence was fixed **before any group-level LDA result was computed**: an LDA topic corresponds to a CAP topic if it is labelled with the same domain and at least half of its dominant questions fall in that CAP topic. This gives six exploratory pairs (RN–immigration; RN and LR–policing, justice and public order; LFI, GDR and SOC–pension reform), with a Holm correction across the six. All LDA analyses are exploratory.

**Status of the evidence.** The confirmatory tests are H2a, the 11 H2b pairs with Holm correction, and H2c, all with the CAP measure. RQ1, the sensitivity analyses and all LDA results are exploratory and are reported as such.

## 5 Results

### 5.1 A shared agenda (RQ1 and H2a)

Every group spreads its questions widely. With samples of 100 questions, groups use between 12.4 (ECOLO) and 14.7 (DEM) effective topics out of 20, and normalised entropy lies between 0.84 and 0.90 (Table 1). No group concentrates on a narrow agenda.

**H1 is not supported (exploratory).** The mean entropy of large groups exceeds that of small groups by only 0.023 bits (exact p = 0.31), and the rank correlation between seats and entropy is weak (ρ = 0.09, p = 0.41). <!-- rq1_results.md --> The result holds across five other random seeds and with the LDA measure (normalised T = 0.003, p = 0.42 for dominant topics; 0.004, p = 0.28 for topic probabilities). This is **no evidence of a size effect, not evidence that there is no relationship**: with ten groups, a moderate effect cannot be ruled out. The one specification in which small groups do look more concentrated is S1, which treats all overseas questions as a single topic (T = 0.17, p = 0.008). This reflects *territorial* concentration: under S1, 29% of GDR's questions, 18% of LIOT's and 12% of SOC's fall in the territorial category, against at most 5% for every other group. These groups ask about overseas territories across many policy areas. Small groups are concentrated on a territory, not on fewer policy topics.

**H2a is supported, but the differences are modest.** Topic distributions differ across groups (χ² = 464.4, df = 171, within-week permutation p < 0.001), and the result holds in every specification. <!-- rq2_h2ab_results.md --> The association is weak, however: Cramér's V = 0.16, against a mean of 0.10 under the within-week null. Most of the table is common ground, and the differences are concentrated in a few cells (Figure 1). With LDA topics, V = 0.17 against a null mean of 0.08.

> **Figure 1 (full width).** Adjusted residuals of the groups × topics table, with the 11 ownership pairs outlined. File: `outputs/figures/rq2_residual_heatmap.png`. *Pale cells show the shared agenda; a few dark cells show selective emphasis.*

### 5.2 Selective emphasis (H2b)

**Confirmatory result: four of the eleven pairs hold after Holm correction** (Figure 2). ECOLO devotes 19.0% of its questions to the environment against 5.5% in the pooled corpus (+13.5 percentage points; adjusted residual r = 7.2; Holm p = 0.001). RN devotes 10.8% to immigration against 3.3% (+7.6 points; r = 7.6; Holm p = 0.001). GDR (+7.7 points; Holm p = 0.017) and SOC (+7.1 points; Holm p = 0.030) emphasise social welfare. The other seven pairs are not significant: RN–law and crime (+4.3 points; Holm p = 0.097), LFI–social welfare, LR–public finances, the three labour pairs and LR–law and crime. <!-- rq2_h2ab_results.md -->

**The evidence grades track the results.** Two of the three pairs with strong prior evidence hold (RN–immigration, ECOLO–environment), one of three moderate pairs (GDR–welfare), the weak-to-moderate pair (SOC–welfare), and none of the four weak pairs. Emphasis in QAG follows ownership where ownership is well established before the legislature.

> **Figure 2 (single column).** Ownership pairs: group share minus pooled share (percentage points) and adjusted residual, with the sensitivity specifications in grey. File: `outputs/figures/rq2_ownership_pairs.png`.

**Narrow issues versus broad domains.** The sensitivity analyses show that two of the significant results, and one of the non-significant ones, concern a narrow issue rather than a whole policy domain.

- *The left and welfare.* The GDR and SOC welfare results disappear when the 115 pension questions are excluded (S3: Holm p = 1.0 for both; residuals fall from 3.1 to −0.6 and from 2.9 to 0.3). The LDA measure, which isolates a pension-reform topic, finds that LFI, GDR and SOC all emphasise it (exploratory; Holm p ≤ 0.008), although LFI shows no emphasis on CAP social welfare as a whole. The left's emphasis is specific to the 2023 pension reform, and is not evidence of ownership of welfare as a broad domain.
- *The RN and law and crime.* The broad CAP topic is not significant (Holm p = 0.097), but the RN pair becomes significant under narrower definitions: the topic-12 diagnostic (Holm p = 0.012), the S6 alternative codes (Holm p = 0.001) and the LDA topic on policing, justice and public order (exploratory; +5.7 points, Holm p = 0.002). Topic 12 in our CAP coding also contains violence against women and children and attacks on elected officials, which other groups raise more often. The RN emphasises policing and public order rather than the whole law-and-crime domain. Because this is the least reliable CAP topic in the validation, we treat this as a qualification of the confirmatory result, not a reversal of it.
- *Robust results.* ECOLO–environment and RN–immigration hold in every specification (Holm p = 0.001 in all seven) and, for RN–immigration, also with LDA (+5.8 points, Holm p < 0.001).

**No LDA counterpart is not contrary evidence.** Five pairs, including ECOLO–environment, have no clear LDA counterpart because the environment is split across LDA topics (ecological transition and transport; water, fires and local emergencies) that are not specific to the environment. These pairs cannot be assessed with LDA; they are not refuted by it.

### 5.3 Agenda similarity of the left (H2c)

**H2c is not supported with the CAP measure (confirmatory).** The mean distance between left groups (0.287) is smaller than the mean distance between left and other groups (0.323), but the difference is small, D = 0.037 (bootstrap interval −0.011 to 0.065), and 25 of the 210 possible four-group sets are tighter than the left bloc (rank 26; exact p = 0.12). <!-- rq2_h2c_results.md --> The left groups are not each other's nearest neighbours: LFI's closest group is RE, SOC's is LR, and ECOLO is distant from every group except LFI.

**With the LDA measure, H2c is supported (exploratory).** D = 0.062 with dominant topics (rank 5 of 210; p = 0.024) and with topic probabilities (rank 1 of 210; p = 0.005). <!-- lda_robustness.md --> Table 2 summarises how each conclusion depends on the measure.

**Table 2. Robustness of the main results to the measure of attention.**

| Hypothesis | CAP (primary) | LDA (exploratory) | Conclusion |
|---|---|---|---|
| H1 small groups less dispersed | T = 0.005 (normalised), p = 0.31 | T = 0.003, p = 0.42 (dominant); 0.004, p = 0.28 (probabilities) | Not supported with either measure |
| H2a distributions differ | V = 0.16 (null 0.10), p < 0.001 | V = 0.17 (null 0.08), p < 0.001 | Supported, modest |
| H2b RN – immigration | +7.6 pts, Holm p = 0.001 | +5.8 pts, Holm p < 0.001 | Supported |
| H2b RN – law & crime / policing | +4.3 pts, Holm p = 0.097 | +5.7 pts, Holm p = 0.002 | Narrow issue only |
| H2b GDR – welfare / pensions | +7.7 pts, Holm p = 0.017 | +11.1 pts, Holm p < 0.001 | Pension-specific |
| H2b SOC – welfare / pensions | +7.1 pts, Holm p = 0.030 | +6.1 pts, Holm p = 0.008 | Pension-specific |
| H2b LFI – welfare / pensions | +1.3 pts, Holm p = 1.0 | +4.0 pts, Holm p = 0.008 | Pensions only (LDA) |
| H2c left bloc closer | D = 0.037, rank 26/210, p = 0.12 | D = 0.062, p = 0.024 (dominant); p = 0.005 (probabilities) | Depends on the measure |

*CAP H2b p-values are Holm-adjusted over 11 pairs; LDA H2b p-values over 6 pairs. ECOLO–environment (+13.5 pts, Holm p = 0.001) has no LDA counterpart.* <!-- outputs/tables/lda_robustness.csv -->

## 6 Robustness and measurement

The two measures agree on H1, H2a and the clearest ownership pairs. They disagree on the left bloc. Three mechanisms account for the divergence; each has direct evidence in the data.

1. **The pension reform is a topic of its own in LDA.** The four left groups put 8.8% to 17.5% of their questions on the LDA pension-reform topic, against 0.7% to 7.5% for the other groups. <!-- lda_robustness_group_topic_shares_pct.csv --> CAP folds pensions into the much broader social-welfare topic, so this shared left emphasis weighs less in the CAP distances. The CAP results point the same way: excluding pension questions shrinks D from 0.037 to 0.020 (S3).
2. **The environment is broader in LDA.** ECOLO's main LDA topic, ecological transition and transport (13.1% of its questions), is also prominent for RE (11.3%) and DEM (12.3%). ECOLO's distinctiveness on the CAP environment topic, which pushes it away from the other left groups (in the CAP distances ECOLO is as far from GDR and SOC, 0.369, as from the government groups, and close only to LFI, 0.239), is diluted in LDA.
3. **Shared political vocabulary.** LDA groups words, not policy problems, so a common rhetoric among the NUPES groups can make them look closer even if they ask about different policies. The LDA topic "Republic, extremism and liberties", which mixes policy content and political language, illustrates this. With these data, shared vocabulary cannot be separated from a shared agenda.

**Model dependence.** The selected LDA model is one of 25 fits in the selection grid (five values of K, five seeds each). Recomputing H2c in all 25 gives p < 0.05 in 24 of 25 fits with topic probabilities and in 16 of 25 with dominant topics; H1 is significant in 3 of 25. <!-- lda_model_sensitivity.md --> These fits use the same texts and the same preprocessing. They are **not independent replications**: they show that the LDA result for H2c is not an artefact of one particular fit, not that it is confirmed.

**Lesson.** Agenda similarity and issue ownership depend on topic granularity. A coarse policy-area scheme (CAP) and a finer, event- and language-based scheme (LDA) answer slightly different questions: CAP asks whether groups address the same policy domains; LDA asks whether they raise the same specific controversies in the same words. Both are legitimate, and conclusions should state which one is meant.

## 7 Discussion and implications

**QAG as a shared national agenda.** The main pattern is a large common agenda with partisan differentiation at the margin. All groups address the main issues of the period (cost of living and energy, health, security, international crises, the pension reform), and differentiation shows up in a few cells: immigration for the RN, the environment for the Ecologists, and the pension reform for the left.

**Why small groups do not specialise.** H1 assumed that small groups face a tighter attention constraint. The constraint may not bind in QAG. Small groups ask far more questions per seat (4.4 to 8.4) than large groups (2.0 to 3.7) (Table 1), so they have room to cover many topics. [Check the rule that allocates QAG questions among groups — Règlement de l'Assemblée nationale and decisions of the Conférence des présidents — before citing it as the reason.] Where small groups are concentrated, it is on territories rather than policies: GDR and LIOT in particular raise overseas issues across many policy areas (S1).

**Ownership as narrow emphasis.** The results support issue ownership in its classic cases but also show that emphasis can be narrower than the domains used to define ownership. The left's emphasis on welfare is an emphasis on the 2023 pension reform; the RN's emphasis on crime is an emphasis on policing and public order.

**Policy relevance.** Parliamentary monitoring tools and public dashboards that classify parliamentary activity by official subject headings should document the granularity of their topic scheme: depending on the scheme, an event-driven issue such as the pension reform can dominate the picture or disappear into a broad category. More generally, claims that a party "owns" an issue on the basis of its parliamentary attention should state whether they refer to a narrow issue or to a broad policy domain.

## 8 Limitations

- **Power.** There are only ten groups, so RQ1 is exploratory and its tests have low power; the smallest attainable p-value of the split test is 0.004.
- **Dependence between questions.** Several questions by the same member are not independent (one member asked 15). The within-week permutation accounts for the shared weekly agenda but not for clustering by member.
- **Classification.** Law and crime is the least reliable CAP category (10 of 16 agreements), and the validation was AI-assisted with researcher review rather than independent human coding; the agreement figures should be read with this in mind.
- **Baseline.** The pooled baseline for H2b gives most weight to the groups that ask most questions (RE asks 18% of all questions).
- **LDA.** Word-based topics confound agenda and wording, and topic labels involve interpretation.
- **Inference across specifications.** The sensitivity analyses are descriptive and are not corrected across specifications.
- **Scope.** One legislature, cut short by the dissolution of June 2024 and dominated by the 2023 pension reform.

## 9 Conclusion

Parliamentary groups in the 16th legislature share a large common agenda in QAG and differentiate themselves through selective attention to a few issues: we find no evidence that small groups concentrate their attention, modest overall differences between groups, and clear emphasis by issue owners on immigration, the environment and the pension reform. Conclusions about issue ownership and ideological agenda similarity depend partly on how attention is measured and how finely topics are defined, as the divergence between the CAP and LDA measures on the agenda similarity of the left shows. Future work could model questions at the member level, extend the analysis to other legislatures, and use validated dictionaries for narrow issues such as the pension reform.

## Reproducibility statement

All data are public (Assemblée nationale open data, CHES 2019, and two published survey reports). The analysis is fully scripted (`src/01`–`src/15`, run in order by `notebooks/project.ipynb`), uses fixed seeds and pinned package versions (Python 3.13), and records SHA-256 checksums of every source file; a rebuild from the raw data in a clean environment reproduced every result table byte for byte. Code and outputs: [repository URL].

---

## References

[Verify every entry against the original publication and the course reading list before submission; format in ACM style.]

- Frank R. Baumgartner, Christian Breunig and Emiliano Grossman (eds.). 2019. *Comparative Policy Agendas: Theory, Tools, Data*. Oxford University Press.
- David M. Blei, Andrew Y. Ng and Michael I. Jordan. 2003. Latent Dirichlet allocation. *Journal of Machine Learning Research* 3, 993–1022.
- Gerlof Bouma. 2009. Normalized (pointwise) mutual information in collocation extraction. In *Proceedings of the Biennial GSCL Conference 2009*, 31–40.
- Ian Budge and Dennis J. Farlie. 1983. *Explaining and Predicting Elections: Issue Effects and Party Strategies in Twenty-Three Democracies*. Allen & Unwin.
- Jacob Cohen. 1960. A coefficient of agreement for nominal scales. *Educational and Psychological Measurement* 20, 1, 37–46.
- Christoffer Green-Pedersen. 2007. The growing importance of issue competition: the changing nature of party competition in Western Europe. *Political Studies* 55, 3, 607–628.
- Christoffer Green-Pedersen and Peter B. Mortensen. 2010. Who sets the agenda and who responds to it in the Danish parliament? A new model of issue competition and agenda-setting. *European Journal of Political Research* 49, 2, 257–281.
- Justin Grimmer and Brandon M. Stewart. 2013. Text as data: the promise and pitfalls of automatic content analysis methods for political texts. *Political Analysis* 21, 3, 267–297.
- Shelby J. Haberman. 1973. The analysis of residuals in cross-classified tables. *Biometrics* 29, 1, 205–220.
- Sture Holm. 1979. A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics* 6, 2, 65–70.
- Seth Jolly, Ryan Bakker, Liesbet Hooghe, Gary Marks, Jonathan Polk, Jan Rovny, Marco Steenbergen and Milada Anna Vachudova. 2022. Chapel Hill Expert Survey trend file, 1999–2019. *Electoral Studies* 75, 102420.
- Jianhua Lin. 1991. Divergence measures based on the Shannon entropy. *IEEE Transactions on Information Theory* 37, 1, 145–151.
- Bonnie M. Meguid. 2005. Competition between unequals: the role of mainstream party strategy in niche party success. *American Political Science Review* 99, 3, 347–359.
- John R. Petrocik. 1996. Issue ownership in presidential elections, with a 1980 case study. *American Journal of Political Science* 40, 3, 825–850.
- Rens Vliegenthart and Stefaan Walgrave. 2011. Content matters: the dynamics of parliamentary questioning in Belgium and Denmark. *Comparative Political Studies* 44, 8, 1031–1059.
- Markus Wagner. 2012. Defining and measuring niche parties. *Party Politics* 18, 6, 845–864.
- Stefaan Walgrave, Jonas Lefevere and Anke Tresch. 2012. The associative dimension of issue ownership. *Public Opinion Quarterly* 76, 4, 771–782.

**Data sources**

- Assemblée nationale. 2024. *Questions au Gouvernement, 16e législature* and *Acteurs, mandats et organes (AMO30), 16e législature*. Open data, data.assemblee-nationale.fr. Licence Ouverte / Open Licence. Downloaded 19 December 2026.
- Chapel Hill Expert Survey. 2019 wave, version 3 (`CHES2019V3.csv`) and codebook. chesdata.eu.
- Ipsos for France Inter. 2022. *Thématiques de campagne*, January 2022 (survey report).
- Ipsos, CEVIPOF, Fondation Jean-Jaurès and *Le Monde*. 2022. *Enquête électorale française (ENEF 2022)*, wave 12, June 2022 (survey report).

[The Ipsos report's technical note gives fieldwork dates of 18–19 January 2021, although the report is dated January 2022; check before citing the fieldwork dates.]

---

## Declaration of AI use

[Draft for the author's review. Check every statement against your own records and the course's AI policy, and complete or correct the items in brackets.]

This project used **Claude**, a large language model by Anthropic, through the Claude Code extension for Visual Studio Code (model shown in the final session: Claude Opus 5.5) [check whether a different model or version was used in earlier sessions]. The AI acted as a research and programming assistant under the author's direction. The author set the research questions and hypotheses, made and approved every methodological decision recorded in `docs/decisions_log.md`, and reviewed all results. The AI was used for the following tasks.

1. **Research design review.** Comments on the note of intent, suggestions of datasets, methods and literature. All references were suggested from the model's knowledge and must be verified against the original publications. [Confirm that you have verified them.]
2. **Data inspection and programming.** The AI inspected the raw data and wrote the Python code of the pipeline (`src/01`–`src/15`), the notebook and its builder, and the repository tools, following the author's instructions; the author reviewed the outputs at each stage. No data were generated by the AI: every number in this report is computed by these scripts from the public data, and the full pipeline is reproducible.
3. **Topic classification.** The rules (R1–R4), the mapping of rubriques to the 20 analysis topics, the documented deviations from CAP and the sensitivity codings were proposed by the AI and reviewed, revised and approved by the author before any group-level result was computed.
4. **Validation coding.** The validation of the classification was **AI-assisted coding with researcher review, not independent human coding**. The AI proposed a code, a secondary code and a confidence level for each of the 100 sampled questions, seeing only the masked title and text. The author reviewed all 34 medium- or low-confidence proposals, changed one and retained the others, and accepted the 66 high-confidence codes without individual review.
5. **Issue-ownership evidence.** The AI extracted the CHES 2019 and survey evidence and proposed evidence grades for the 11 owner–topic pairs; the author approved the grades before the tests were run. [State whether the 11 pairs themselves came from your note of intent or were proposed by the AI and approved by you.]
6. **LDA topic labels.** [State who drafted the labels in `classification/lda_topic_labels.csv`: the decisions log says they were written by the researcher after reading the top words and examples; if the AI proposed them and you approved them, say so.]
7. **Licence checks.** The AI consulted the publishers' websites to assess whether the source files may be redistributed; the conclusions are summarised in the repository README.
8. **Writing.** The AI drafted the report outline and this first draft of the report from the approved results; the author revised, shortened and is responsible for the final text. [Describe your own revisions once they are done.]

The AI did not choose the hypotheses, did not select specifications or models according to whether they supported the hypotheses, and did not change any result after it was seen. The author takes full responsibility for the content of this report.
