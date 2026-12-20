# A Shared Agenda, Selective Emphasis: Issue Attention in French Questions au Gouvernement

Chia-chen Lu — Sciences Po

## Abstract

This study examines how parliamentary groups distribute their policy attention across 1,926 *Questions au Gouvernement* (QAG) in the 16th French legislature (2022–2024), using a CAP-based classification supplemented by topic modelling. We find no evidence that smaller groups adopt more concentrated questioning strategies than larger ones, although parliamentary groups selectively emphasise particular issues within a broadly shared policy agenda. Differences between CAP and LDA further reveal that conclusions about ideological agenda similarity depend partly on how policy attention is measured. These findings highlight the value of improving parliamentary topic classification and suggest that partisan competition can coexist with broad coverage of policy issues.

## 1. Introduction

Parliamentary questions serve as an instrument of government scrutiny, but also provide political parties with an opportunity to draw public attention to particular issues. In France, *Questions au Gouvernement* (QAG) offer a regular and televised forum in which parliamentary groups can raise issues of their choosing. While parliamentary rules govern the allocation of speaking opportunities, groups retain discretion over which policy issues they address (Assemblée nationale, 2019, 2024a). The distribution of questions across topics therefore provides a useful indicator of parliamentary groups' policy attention.

Parliamentary groups may differ in their allocation of policy attention for several reasons. Smaller groups may face greater constraints on their capacity to cover multiple policy areas, making them more likely to concentrate on a limited number of issues. Issue-ownership theory, meanwhile, suggests that parties have strategic incentives to emphasise issues on which they enjoy perceived competence or strong public associations (Petrocik, 1996; Walgrave et al., 2012). Furthermore, groups sharing similar ideological positions and political programmes may devote attention to similar policy issues. These expectations motivate our examination of the relationship between group size, partisan differences and policy attention.

Against this background, this study examines the distribution of policy attention across ten parliamentary groups during the 16th French legislature (2022–2024), addressing two research questions:

**RQ1: Do smaller parliamentary groups have lower topic entropy in their QAG than larger groups?**

- **H1:** Smaller parliamentary groups concentrate their questions on fewer policy topics than larger groups.

**RQ2: Does the distribution of QAG topics differ across parliamentary groups?**

- **H2a:** Topic distributions differ significantly across parliamentary groups.
- **H2b:** Parliamentary groups devote a larger share of their questions to issues they are expected to own.
- **H2c:** The average topic distance between left-wing groups (LFI, SOC, ECOLO and GDR) is smaller than the average distance between left-wing and other groups.

RQ1 is exploratory given the limited number of parliamentary groups. For RQ2, we distinguish between confirmatory analyses using a CAP-based topic classification and exploratory analyses using LDA and alternative specifications.

## 2. Data and Method

### Data collection and cleaning

This study draws on two open datasets published by the French National Assembly: records of QAG, which contain question transcripts, official subject headings and author information, and records of parliamentary members, mandates and groups (AMO). The datasets are merged using parliamentary identifiers to associate each question with its author's parliamentary group. Group membership is determined at the time of the question, while group size is measured using seat counts on 29 June 2022 (Assemblée nationale, 2024b).

The original dataset contains 1,940 questions published between July 2022 and June 2024. We exclude 14 questions recorded as coming from non-attached deputies, leaving 1,926 questions from 573 deputies across ten parliamentary groups. As the official transcripts contain both parliamentary questions and government responses, we extract only the relevant deputy's speech and remove stage directions. We harmonise group identifiers, correct documented authorship errors and address missing or unreliable metadata. No retained question lacks a valid group, date, extracted text or topic classification. All cleaning decisions are documented in the project repository (Table 1).

**Table 1. Data cleaning, exclusions and corrections.** [Insert the existing cleaning table from policy_report.tex, retaining the source and notes.]

### Topic classification

The Assembly's official subject headings (*rubriques*) provide an initial classification of parliamentary questions. However, these headings vary in specificity, and some refer to geographical areas rather than substantive policy issues. To establish a consistent basis for comparison, we map the original headings onto 20 broader policy categories adapted from the Comparative Agendas Project (CAP) (Baumgartner et al., 2019). Ambiguous headings are classified according to their predominant policy substance, while geographically defined or missing headings are coded by policy content. Questions about the institutional status of territories are assigned to a separate category under a predefined title rule. All classification rules and deviations from the original CAP scheme are documented and fixed before hypothesis testing.

To assess the reliability of the CAP-based classification, we randomly select 100 questions for manual coding, concealing the official subject headings, proposed topic assignments and parliamentary group information. The researcher independently assigns each question to a policy category based on its title and text, following the predefined coding scheme. Agreement between the manual and CAP-based classifications is assessed using percentage agreement and Cohen's kappa, with bootstrap confidence intervals (Cohen, 1960). [Insert the verified statistics from the final manually coded validation file; previously reported: agreement 86% (95% CI 79–92%), kappa 0.85 (95% CI 0.77–0.91). Confirm that these statistics correspond to the final manual coding before retaining them.]

To examine whether our findings depend on predefined policy categories, we also apply Latent Dirichlet Allocation (LDA) to the question texts (Blei et al., 2003). Following French-language lemmatisation and the removal of stopwords and parliamentary expressions, we estimate models with five different numbers of topics (10, 15, 20, 25 and 30), each across five random seeds. We select a 15-topic model using a predefined rule combining topic coherence and cross-seed stability. The selected topic count has the highest mean coherence (0.152) and second-highest mean stability (0.667) among the five candidates (Bouma, 2009; Lau et al., 2014).

Several LDA topics correspond closely to existing CAP categories, such as immigration and health. Others capture more specific political controversies. For instance, while pension-related questions fall within the broader category of social welfare under CAP, LDA identifies the 2023 pension reform as a distinct topic. To quantify the correspondence between the two classifications, we calculate normalised mutual information (NMI). The observed NMI of 0.44, compared with 0.03 after randomly shuffling topic assignments, indicates meaningful but incomplete overlap between the classifications; the adjusted Rand index is 0.30. We therefore use LDA as a complementary measure rather than a replacement for CAP.

### Analytical methods

To examine whether smaller parliamentary groups concentrate their attention on fewer policy issues (H1), we calculate Shannon entropy for each group's topic distribution (Boydstun et al., 2014):

$$
H_g=-\sum_{t=1}^{K}p_{gt}\log_2 p_{gt}
$$

Here, $p_{gt}$ denotes the proportion of group $g$'s questions assigned to topic $t$, and $K$ is the total number of topics. Higher entropy indicates that a group's attention is distributed more evenly across policy issues. To ensure comparability across groups with unequal numbers of questions, we calculate entropy on repeated random samples of 100 questions per group over 2,000 draws. We compare the average entropy of the five smaller and five larger groups using an exact one-sided permutation test, supplemented by Spearman's rank correlation between group size and entropy.

To examine whether policy attention differs across parliamentary groups (H2a), we construct a group-by-topic contingency table and calculate Pearson's chi-square statistic. Rather than relying on its conventional asymptotic significance test, we obtain an empirical p-value by randomly permuting group labels within parliamentary weeks over 10,000 iterations. This preserves each group's weekly number of questions and the overall distribution of topics within each week. We additionally report Cramér's V to assess the magnitude of the association, comparing the observed effect size with its average under the conditional permutation null.

To examine whether differences in policy attention are consistent with issue-ownership expectations (H2b), we specify eleven group–topic pairs before hypothesis testing, drawing on expert assessments of party priorities from CHES 2019 and survey-based measures of issue competence from two French pre-election surveys (Jolly et al., 2022; Ipsos, 2022; Ipsos et al., 2022). For each pair, we compare the group's topic share with the corresponding share across all parliamentary questions. Adjusted standardised residuals measure the extent to which observed counts exceed or fall below expected counts (Haberman, 1973). Statistical significance is assessed using one-sided within-week permutation tests, with Holm correction across the eleven comparisons (Holm, 1979).

To examine whether ideologically aligned groups share similar policy agendas (H2c), we calculate Jensen–Shannon distances between their topic distributions (Lin, 1991; Endres and Schindelin, 2003). Smaller distances indicate greater similarity. The statistic $D$ is the mean left–other distance minus the mean left–left distance. We compare the observed difference for the four left-wing groups (LFI, SOC, ECOLO and GDR) with those obtained from all 210 possible combinations of four groups. Bootstrap resampling of questions within groups provides an interval for the observed difference.

To assess robustness, we repeat the analyses under alternative classification rules, sampling sizes and data inclusion criteria, including coding overseas territories as a separate topic (S1), excluding pension reform questions (S3) and applying alternative classifications to ambiguous policy categories (S6). We also repeat relevant analyses using LDA-based topic distributions. These supplementary analyses are exploratory and do not replace the primary CAP specification. For H2b, the LDA comparison is restricted to the six pairs with clear counterparts under the prespecified correspondence rule.

All data processing and statistical analyses are implemented in Python with documented scripts, fixed random seeds and pinned dependencies. The complete workflow, data reconstruction instructions and executed Jupyter notebook are available in the repository. A full rebuild in a fresh computational environment reproduced all 68 result tables from scripts 01–15; the additional reporting script generates figures from those tables.

## 3. Results

### 3.1 Broad policy attention and selective differentiation

Contrary to our initial expectation, smaller parliamentary groups do not appear to adopt more concentrated questioning strategies than larger groups. Across the ten groups, normalised entropy ranges from 0.84 to 0.90, corresponding to approximately 12.4–14.7 effective policy topics out of twenty. The average entropy difference between larger and smaller groups is only 0.023 bits (exact p = 0.31), while the correlation between group size and entropy is weak (Spearman's rho = 0.09, p = 0.41). Although the limited number of groups prevents us from ruling out a size effect, the observed pattern suggests that smaller groups, like their larger counterparts, maintain relatively broad policy agendas. This result is consistent with the LDA analysis, although treating overseas territories as a single category in S1 reveals a difference in territorial rather than necessarily policy concentration (p = 0.008).

**Figure 1. Topic diversity differs little between smaller and larger parliamentary groups.** [Insert existing revised entropy figure from policy_report.tex; retain axes, group sizes, source and explanation that sampling ranges are not confidence intervals. Prefer a readable cross-column layout if needed.]

One possible explanation lies in the competitive pressures faced by political parties. While concentrating on a narrow set of issues may help a party establish a distinctive political identity, electoral competition may also create incentives to address a broader range of public concerns and appeal to voters beyond its core constituency. Smaller parliamentary groups may therefore face similar pressures to maintain a broad policy agenda, despite differences in their size and political identity.

A broad policy agenda, however, does not imply an absence of partisan differentiation. Topic distributions differ significantly across parliamentary groups (chi-square = 464.4, df = 171, within-week permutation p < 0.001), although the magnitude of the association is modest (Cramér's V = 0.164, compared with 0.098 under the permutation-based null distribution). Taken together, these findings suggest that parliamentary groups distinguish themselves not necessarily by narrowing the range of issues they address, but by selectively allocating greater attention to particular issues within a broadly shared policy agenda.

### 3.2 Selective issue emphasis

The preceding findings suggest that partisan differentiation takes place within a broadly shared policy agenda. To examine whether such differentiation follows issue-ownership expectations, we test eleven predefined group–topic pairs. Four receive statistical support after Holm correction. The clearest examples are the Ecologists and the RN: the former devote 19.0% of their questions to environmental issues, compared with 5.5% across all groups, while the latter devote 10.8% of their questions to immigration, compared with 3.3% overall (Holm p = 0.001 for both). These findings are consistent with the expectation that parties seek to differentiate themselves by placing greater emphasis on issues associated with their political strengths. Both findings hold across alternative CAP specifications.

**Figure 2. Four of eleven predefined issue-ownership expectations receive statistical support.** [Insert existing revised eleven-pair figure from policy_report.tex. Use a cross-column figure if necessary to make the pair labels, effect sizes, Holm-adjusted p-values and source readable.]

However, selective issue emphasis does not necessarily extend across an entire policy domain. Both GDR and SOC devote a significantly larger share of their questions to social welfare than the parliamentary average (Holm p = 0.017 and 0.030, respectively). Yet these differences disappear when questions concerning the 2023 pension reform are excluded. The supplementary LDA analysis, which identifies pension reform as a distinct topic, also reveals greater attention to this issue among LFI, GDR and SOC. This suggests that patterns of issue emphasis reflect not only relatively enduring party priorities but also the specific political controversies that arise during a legislature.

Similar measurement sensitivity is observed in the RN's emphasis on law and crime. While the association is not statistically significant under the primary CAP classification after Holm correction (p = 0.097), it becomes significant under narrower classifications focusing on policing and public order. Overall, H2b receives partial support: issue-ownership expectations are consistent with some observed differences in parliamentary attention, but these differences may concern specific issues rather than broad policy domains.

### 3.3 Agenda similarity depends on measurement

Whether ideologically aligned groups share similar policy agendas appears to depend on how policy attention is measured. Under the primary CAP classification, the average Jensen–Shannon distance among the four left-wing groups is 0.287, compared with 0.323 between left-wing and other groups. Although the left-wing groups are relatively closer to one another, the difference is not statistically significant (D = 0.037, p = 0.124; 95% bootstrap CI: −0.011 to 0.065). The supplementary LDA analysis, however, reveals significantly greater agenda similarity among the left-wing groups, both when questions are assigned to their dominant topic (D = 0.062, p = 0.024) and when their full topic probabilities are considered (D = 0.062, p = 0.005).

**Figure 3. Left-bloc agenda similarity under alternative topic definitions.** [Insert the full-width H2c reference-distribution figure from policy_report.tex.]

This divergence can partly be understood through differences in topic definition. For instance, CAP groups pension-related questions within the broader category of social welfare, whereas LDA identifies the 2023 pension reform as a distinct topic. The four left-wing groups devote between 8.8% and 17.5% of their questions to this LDA topic, compared with 0.7% to 7.5% among other groups. Their shared attention to a specific political controversy therefore becomes more visible under the LDA classification. Conversely, LDA combines environmental issues with topics such as transport and ecological transition, potentially reducing the distinctiveness of the Ecologists' policy agenda.

These differences are not limited to a single LDA model. Across the 25 model fits, greater left-wing agenda similarity is statistically significant in 16 fits using dominant topics and 24 fits using full topic probabilities. These are refits on the same corpus rather than independent replications. Nevertheless, LDA captures similarities in vocabulary and political framing as well as policy content. The divergence between CAP and LDA therefore does not establish that one classification is more accurate than the other. Rather, it highlights the distinction between addressing similar policy domains and engaging with similar political controversies. H2c remains unsupported under the primary specification, while the supplementary analysis reveals a form of agenda similarity that is less visible under conventional policy classifications.

## 4. Limitations

Despite the relatively large number of parliamentary questions, the analysis of group size relies on only ten parliamentary groups. The absence of a statistically significant relationship between group size and topic entropy may therefore reflect limited statistical power. Moreover, although within-week permutation tests account for shared temporal variation in the political agenda, they do not explicitly account for dependence between questions asked by the same deputy, potentially leading to overly optimistic statistical inference. The H2b comparison baseline is weighted by question counts, and exploratory sensitivity analyses are not corrected across specifications.

A second limitation concerns the sensitivity of the findings to measurement choices. Although manual validation provides a check on the CAP-based classification, some official subject headings remain ambiguous, while LDA may capture similarities in political vocabulary as well as policy content. Moreover, a single legislative term provides limited opportunities to distinguish recurring patterns of party competition from those associated with particular political controversies. Future research could extend the analysis across legislative terms to examine whether the observed patterns of attention persist under different political circumstances.

## 5. Policy Takeaway

The findings highlight the limitations of the Assembly's existing classification of parliamentary questions. Official subject headings vary in specificity and sometimes mix geographical references with substantive policy issues, making systematic comparisons across parliamentary groups difficult. The National Assembly could improve its open-data classification by adopting a more consistent, hierarchical topic scheme that distinguishes broad policy areas from specific political controversies. Allowing multiple topic labels for individual questions could further improve the representation of parliamentary attention and facilitate more informative public monitoring of legislative activity.

The comparable agenda diversity of smaller and larger parliamentary groups suggests that the current QAG arrangements provide smaller groups with meaningful opportunities to engage with a broad range of policy issues. Rather than relying on highly concentrated questioning strategies to differentiate themselves, parliamentary groups appear able to maintain distinctive political priorities while addressing diverse public concerns. From this perspective, the observed distribution of parliamentary attention is encouraging, as partisan competition coexists with broad coverage of policy issues.

## Data and Code Availability

The data sources, full topic mapping, coding rules, sensitivity analyses and supplementary tables are documented in the project repository. Code, executed notebook and data reconstruction instructions: [GitHub URL].

## Declaration of AI Use

[Finalise only after confirming the validation file and the author's revisions.] The author developed the research questions and initial hypotheses and reviewed the methodological specifications and results. Claude Code (Anthropic) and ChatGPT (OpenAI) assisted with research design, operationalisation of issue-ownership expectations, classification rules, implementation, statistical analysis, interpretation, bibliography checks, drafting and editing. An AI-generated validation draft was explored but, according to the author, was not submitted or used; the researcher manually coded the final validation sample. The author reviewed the report paragraph by paragraph, revised its interpretation and policy implications, and takes responsibility for the final submission. Confirm the exact model versions and division of work against the project records without inventing details.

---

## Production notes for Claude Code — remove from submitted report

- This text is the author-reviewed narrative to integrate into a new LaTeX version. Preserve its meaning and wording; make only minimal copy-editing and necessary length adjustments, and show substantive proposed changes to the author.
- Use the existing verified bibliography in report/references.bib, matching the author–year citations above to the existing keys. Retain the course-required software citations using the project records (pandas, NumPy, SciPy, scikit-learn, spaCy, matplotlib, pypdf and Jupyter). Do not invent references or unverified bibliographic details. Keep the existing source URLs, dates and methodology documentation.
- Confirm the final manual validation procedure and rerun only its scoring script if the final coded file differs from the previously scored file. Do not silently use the earlier AI-assisted figures. Replace the bracketed validation placeholder with verified results, and update the limitations and AI declaration consistently. No other hypothesis tests or statistical models need rerunning.
- Use the existing Table 1 and three revised report figures. Do not insert the illustrative teaching charts from the conversation. Figures 1 and 2 were too cramped at single-column width in the existing PDF: prefer figure* (full-width) where necessary and arrange figures efficiently, preserving fonts, legibility, axes, units, data sources and correct values. Simplify repeated captions or move the full robustness table to the supplement rather than shrinking labels.
- Use the instructor's designated ACM template if supplied. Otherwise retain the existing acmart sigconf template, with normal margins and font sizes. Aim for 4–5 pages including references if possible. The text may require trimming to meet the actual compiled page limit; avoid deleting essential evidence or changing claims. Do not treat this Markdown document as a verified five-page layout.
- Preserve the original report drafts and all study outputs. Do not push to GitHub or build the final submission ZIP until the author approves the final PDF. Complete all remaining placeholders and provide the final page count, any unresolved checks, and a concise change log.
