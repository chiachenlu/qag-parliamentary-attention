# Issue-ownership expectations for H2b (revised)

**Status:** the 11 owner–topic pairs are **provisionally approved**. They are fixed *before* any group × topic result is computed. This revision adds French evidence measured before or at the start of the 16th legislature and separates three concepts. **The hypotheses and the pairs are unchanged.**

## 1. Three concepts that must not be confused

| Concept | Definition | Whose property? | Measured here by |
|---|---|---|---|
| **Issue salience** | How important an issue is | The *public*: the share of voters naming it as a top concern | CEVIPOF June 2022: top-3 concerns by vote intention (C) |
| **Issue emphasis** | How much attention a party itself gives an issue in its communication | The *party*, as behaviour | CHES 2019: "relative salience of [issue] in the party's public stance", judged by experts (A). **QAG topic shares are emphasis in parliament, the dependent variable of H2b** |
| **Issue ownership** | Voters see a party as the one most associated with, or most competent on, an issue (Petrocik 1996; Walgrave, Lefevere & Tresch 2012) | *Voters' perceptions* of a party | Ipsos January 2022: "most credible candidate" per issue (B1); CEVIPOF June 2022: would the NUPES do better than the government? (B2). Both measure the **competence** dimension |

**How H2b uses them.** H2b states that groups *emphasise* in QAG (the outcome) the issues they *own* (the prior condition), as identified from evidence collected before the legislature. Prior emphasis (CHES) and voters' salience among each party's own electorate are supporting context. A positive result shows that QAG emphasis is *consistent with* prior ownership. It doesn't show that ownership causes it.

## 2. Evidence by owner–topic pair (all measured before July 2022)

Sources (tables in `outputs/tables/ownership_evidence_*.csv`, produced by `src/09_ownership_evidence.py`):
- **A. CHES 2019:** Jolly et al. (2022) trend-file methodology; 2019 wave, France. Scale 0–10.
- **B1. Ipsos-Sopra Steria for France Inter, 18–19 January 2022, n = 1,067:** "Lequel de ces candidats à l'élection présidentielle est selon vous le plus crédible sur chacun des enjeux suivants ?" (% of all respondents; "none of them" was the most common answer on every issue).
- **B2 and C. Ipsos / CEVIPOF / Fondation Jean-Jaurès / Le Monde, Enquête électorale 2022, wave 12, 3–6 June 2022, n = 10,826.**

| Pair | A. Emphasis (CHES 2019) | B. Ownership (competence) | C. Salience among own voters (June 2022) | Prior evidence |
|---|---|---|---|---|
| **RN – 9 Immigration** | immigration salience **9.88**, highest of all French parties | Le Pen most credible on immigration: **20%** (Zemmour 19, Macron 13) | RN voters: 53% name immigration (all voters 23%) | **Strong** |
| **RN – 12 Law & crime** | salience not measured; toughest law-and-order *position* 9.25 | Le Pen most credible on crime (**19%**) and terrorism (**18%**) | RN voters: 38% name crime (all voters 21%) | **Strong** (emphasis only via position) |
| **ECOLO – 7 Environment** | environment salience **9.38**, highest | Jadot most credible on the environment: **24%**, the largest lead of any candidate on any issue; NUPES net +5 vs government | NUPES voters: 52% (all voters 31%) | **Strong** |
| **LFI – 13 Social welfare** | redistribution salience **8.88**, highest (tied with PCF) | Mélenchon most credible on social inequality (**16%**); on pensions second (13%) after the incumbent Macron (17); NUPES net: inequality +9, pensions +1 | NUPES voters: inequality 42% (all voters 19%); pensions 20% (all 21%) | **Moderate** |
| **LFI – 5 Labour** | economic left–right salience 8.88 | unemployment: Mélenchon 13% vs Macron 20%; NUPES net **−17** vs government | unemployment 6% among NUPES voters | **Weak** |
| **GDR – 13 / 5** | PCF redistribution salience **8.88**, economic salience **9.29** (highest) | PCF candidate not in the Ipsos list; only the NUPES bloc measure (B2) is available | as NUPES | **Moderate** for 13 (emphasis), **weak** for 5 |
| **SOC – 13 / 5** | PS redistribution salience 7.38 (third) | Hidalgo at most 3% on every issue: no candidate-level ownership; NUPES bloc only | as NUPES | **Weak to moderate** for 13, **weak** for 5 |
| **LR – 12 Law & crime** | second-toughest law-and-order position (7.62) | Pécresse 10% on crime, behind Le Pen (19), Zemmour (17) and Macron (12) | LR voters: 26% name crime | **Weak** (contested with RN) |
| **LR – 1B Public finances** | most tax-cutting *position* (`spendvtax` 8.50); salience not measured | Pécresse second on deficits and debt (12%) after Macron (21); NUPES net −33, its worst domain | LR voters: 18% name deficits, the highest of any bloc (all voters 10%) | **Moderate** |

**Reading across the pairs:**
- Ownership is clearest for the issue specialists: RN on immigration and crime, the Ecologists on the environment. That fits niche-party theory (Meguid 2005; Wagner 2012).
- On the socio-economic issues, the left owns **social inequality and welfare** more than **labour and unemployment**.
- The incumbent (Macron) leads on most issues. That is a known incumbency effect on competence ratings.
- **The four left parties ran on a single joint NUPES programme in June 2022.** CEVIPOF's question wording describes the NUPES as a coalition of the PCF, LFI, PS and EELV. Manifesto emphasis therefore cannot separate the four left groups. Their distinct profiles come from long-standing party emphasis (CHES 2019) and candidate-level ownership.

## 3. What this means for the test (no change to the hypotheses)
- All 11 pairs stay as provisionally approved. The **prior-evidence grade** in the table is fixed *now*, before any QAG result. It is used only to *interpret* results: a failed "weak" pair is less surprising than a failed "strong" one.
- If you prefer, the report can give special weight to the 5 pairs graded strong or moderate as the core test. That is your decision, and it has to be made *before* the results are computed (see the decisions log).

## 4. Statistical test (revised as you requested)

1. **What the residual compares.** The 10 groups × 20 topics table gives, for each cell, the expected count under independence: E = (group's total questions × topic's total questions) / N. This is the number of questions group g would ask on topic t if it spread its questions across topics in the **same proportions as the pooled corpus**. The pooled corpus includes group g itself and weights each group by how many questions it asked; RE, with 18% of all questions, weighs the most. **It is not an unweighted average across the ten groups.** The adjusted standardised residual is r = (O − E) / sqrt(E(1 − n_g/N)(1 − n_t/N)) (Haberman 1973).
2. **Permutation p-value for each pre-specified pair** (primary inference):
   - **Statistic:** the observed count O_gt. With all margins held fixed by the permutation, this is equivalent to the residual.
   - **Null distribution:** group labels are shuffled **within ISO weeks** (71 weeks, typically 28 questions per week, all 10 groups present in every week but one). Each group keeps its number of questions in each week, and each week keeps its topic mix. Only the link between group and topic *within a week* is broken. This deals with sparse cells (no χ² approximation) and with time dependence (all groups react to the same weekly news).
   - **One-sided p** = (1 + number of permutations with O ≥ observed) / (1 + B), with B = 10,000 and a fixed seed.
   - **Assumption:** under H0, group labels are exchangeable within a week. **Not handled:** dependence between several questions by the same MP; this is noted as a limitation.
3. **Holm correction** across the 11 pairs, with a family-wise α of 0.05. Report the raw p, the Holm-adjusted p, the residual, and the group's share against the pooled share.
4. **For comparison:** an unrestricted permutation (no week strata) and the asymptotic rule r > 1.96.
5. **Sensitivity** (same test, alternative codings): S1 *outre-mer* as one category; S2 secondary codes; S3 without pension questions; S6 alternative codes for judgement rubriques. Topic 12 matters most here. Under S6 it shrinks from 278 to 206 questions, because violence against women, child protection and violence against elected officials return to 2, 13 and 20.

## References (please check against your library before citing)
- Budge, I. & Farlie, D. (1983). *Explaining and Predicting Elections*. Allen & Unwin.
- Green-Pedersen, C. (2007). The growing importance of issue competition. *Political Studies*, 55(3), 607–628.
- Green-Pedersen, C. & Mortensen, P. B. (2010). Who sets the agenda and who responds to it in the Danish parliament? *European Journal of Political Research*, 49(2), 257–281.
- Haberman, S. J. (1973). The analysis of residuals in cross-classified tables. *Biometrics*, 29(1), 205–220.
- Ipsos-Sopra Steria (2022). *Le regard des Français sur les enjeux de la campagne électorale*, for France Inter, January 2022 (fieldwork 18–19 January 2022).
- Ipsos / CEVIPOF / Fondation Jean-Jaurès / Le Monde (2022). *Enquête électorale française 2022*, wave 12 (fieldwork 3–6 June 2022).
- Jolly, S. et al. (2022). Chapel Hill Expert Survey trend file, 1999–2019. *Electoral Studies*, 75, 102420.
- Meguid, B. M. (2005). Competition between unequals. *American Political Science Review*, 99(3), 347–359.
- Mudde, C. (2007). *Populist Radical Right Parties in Europe*. Cambridge University Press.
- Petrocik, J. R. (1996). Issue ownership in presidential elections, with a 1980 case study. *American Journal of Political Science*, 40(3), 825–850.
- Seeberg, H. B. (2017). How stable is political parties' issue ownership? *Political Studies*, 65(2), 475–492.
- Spoon, J.-J., Hobolt, S. B. & de Vries, C. E. (2014). Going green. *European Journal of Political Research*, 53(2), 363–380.
- Vliegenthart, R. & Walgrave, S. (2011). Content matters: the dynamics of parliamentary questioning in Belgium and Denmark. *Comparative Political Studies*, 44(8), 1031–1059.
- Wagner, M. (2012). Defining and measuring niche parties. *Party Politics*, 18(6), 845–864.
- Walgrave, S., Lefevere, J. & Tresch, A. (2012). The associative dimension of issue ownership. *Public Opinion Quarterly*, 76(4), 771–782.
