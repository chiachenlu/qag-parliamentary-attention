# RQ2 results: H2a and H2b

Within-week permutation (71 ISO weeks), B = 10000, seed 20240609. One-sided p for H2b; Holm across 11 pairs.

## H2a: chi-square test of independence (10 groups x 20 topics)

| specification | n | chi2 | df | p_asymptotic | p_perm_week | cramers_v | cramers_v_null_mean | share_cells_E_lt5 | p_perm_unrestricted |
|---|---|---|---|---|---|---|---|---|---|
| Primary | 1926 | 464.3677 | 171 | 0.0 | 0.0001 | 0.1637 | 0.0976 | 0.315 | 0.0001 |
| S1 overseas = 21 | 1926 | 661.5045 | 171 | 0.0 | 0.0001 | 0.1954 | 0.0976 | 0.27 | nan |
| S2 secondary codes | 1926 | 472.3137 | 171 | 0.0 | 0.0001 | 0.1651 | 0.0976 | 0.31 | nan |
| S3 pensions excluded | 1811 | 447.2481 | 171 | 0.0 | 0.0001 | 0.1657 | 0.1008 | 0.32 | nan |
| S5 NI reassigned | 1930 | 463.362 | 171 | 0.0 | 0.0001 | 0.1633 | 0.0974 | 0.315 | nan |
| S6 alternative codes | 1926 | 415.986 | 171 | 0.0 | 0.0001 | 0.1549 | 0.0976 | 0.3 | nan |
| T12 diagnostic (4 rubriques dropped) | 1864 | 461.9113 | 171 | 0.0 | 0.0001 | 0.1659 | 0.0991 | 0.315 | nan |

## H2b: the 11 predefined ownership pairs (primary coding)

`share_*` in %; `diff_pp` = group share minus pooled share; `ratio` = group share / pooled share.

| group | topic_label | evidence_grade | O | E | share_group | share_pooled | diff_pp | ratio | adj_residual | p_asymptotic | p_perm_unrestricted | p_perm_week | p_holm | holm_significant |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RN | Immigration | strong | 30 | 9.061 | 10.83 | 3.271 | 7.559 | 3.311 | 7.644 | 0.0 | 0.0 | 0.0 | 0.001 | True |
| RN | Law & crime | strong | 52 | 39.982 | 18.773 | 14.434 | 4.339 | 1.301 | 2.221 | 0.013 | 0.019 | 0.014 | 0.097 | False |
| ECOLO | Environment | strong | 26 | 7.469 | 18.978 | 5.452 | 13.526 | 3.481 | 7.236 | 0.0 | 0.0 | 0.0 | 0.001 | True |
| LFI | Social welfare | moderate | 31 | 27.28 | 11.151 | 9.813 | 1.338 | 1.136 | 0.811 | 0.209 | 0.24 | 0.216 | 1.0 | False |
| GDR | Social welfare | moderate | 24 | 13.444 | 17.518 | 9.813 | 7.705 | 1.785 | 3.146 | 0.001 | 0.003 | 0.002 | 0.017 | True |
| LR | Public finances | moderate | 7 | 5.4 | 3.365 | 2.596 | 0.769 | 1.296 | 0.739 | 0.23 | 0.288 | 0.287 | 1.0 | False |
| SOC | Social welfare | weak to moderate | 23 | 13.346 | 16.912 | 9.813 | 7.099 | 1.723 | 2.887 | 0.002 | 0.005 | 0.004 | 0.03 | True |
| LFI | Labour | weak | 11 | 6.784 | 3.957 | 2.44 | 1.517 | 1.621 | 1.772 | 0.038 | 0.062 | 0.063 | 0.377 | False |
| GDR | Labour | weak | 2 | 3.343 | 1.46 | 2.44 | -0.98 | 0.598 | -0.772 | 0.78 | 0.862 | 0.84 | 1.0 | False |
| SOC | Labour | weak | 1 | 3.319 | 0.735 | 2.44 | -1.705 | 0.301 | -1.337 | 0.909 | 0.969 | 0.974 | 1.0 | False |
| LR | Law & crime | weak | 24 | 30.023 | 11.538 | 14.434 | -2.896 | 0.799 | -1.258 | 0.896 | 0.914 | 0.928 | 1.0 | False |

## H2b sensitivity: Holm-adjusted p by specification

| group | topic | Primary | S1 overseas = 21 | S2 secondary codes | S3 pensions excluded | S5 NI reassigned | S6 alternative codes | T12 diagnostic (4 rubriques dropped) |
|---|---|---|---|---|---|---|---|---|
| RN | 9 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 |
| RN | 12 | 0.097 | 0.143 | 0.148 | 0.15 | 0.104 | 0.001 | 0.012 |
| ECOLO | 7 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 | 0.001 |
| LFI | 13 | 1.0 | 0.768 | 1.0 | 1.0 | 1.0 | 0.65 | 1.0 |
| LFI | 5 | 0.377 | 0.367 | 0.432 | 0.48 | 0.373 | 0.767 | 0.371 |
| GDR | 13 | 0.017 | 0.318 | 0.001 | 1.0 | 0.011 | 0.11 | 0.017 |
| GDR | 5 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| LR | 12 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| LR | 1B | 1.0 | 0.865 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| SOC | 13 | 0.03 | 0.038 | 0.044 | 1.0 | 0.03 | 0.11 | 0.029 |
| SOC | 5 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |

## H2b sensitivity: adjusted residual by specification

| group | topic | Primary | S1 overseas = 21 | S2 secondary codes | S3 pensions excluded | S5 NI reassigned | S6 alternative codes | T12 diagnostic (4 rubriques dropped) |
|---|---|---|---|---|---|---|---|---|
| RN | 9 | 7.64 | 7.44 | 7.47 | 7.59 | 7.66 | 6.78 | 7.55 |
| RN | 12 | 2.22 | 2.15 | 2.01 | 2.21 | 2.21 | 4.28 | 3.17 |
| ECOLO | 7 | 7.24 | 7.74 | 7.53 | 7.34 | 7.25 | 6.97 | 7.37 |
| LFI | 13 | 0.81 | 1.08 | 0.71 | -0.8 | 0.82 | 1.28 | 0.86 |
| LFI | 5 | 1.77 | 1.77 | 1.69 | 1.89 | 1.78 | 1.19 | 1.8 |
| GDR | 13 | 3.15 | 1.86 | 3.95 | -0.58 | 3.16 | 2.37 | 3.01 |
| GDR | 5 | -0.77 | -0.77 | -0.24 | -0.61 | -0.77 | -1.02 | -0.81 |
| LR | 12 | -1.26 | -1.05 | -0.78 | -1.32 | -1.27 | 0.42 | -0.64 |
| LR | 1B | 0.74 | 0.98 | 0.63 | 0.69 | 0.74 | 0.74 | 0.69 |
| SOC | 13 | 2.89 | 2.81 | 2.8 | 0.28 | 2.82 | 2.41 | 2.88 |
| SOC | 5 | -1.34 | -1.34 | -1.36 | -1.25 | -1.35 | -1.01 | -1.34 |

## Composition of topic 12 by rubrique (primary coding)

| rubrique | LR | RN | other groups | all |
|---|---|---|---|---|
| sécurité des biens et des personnes | 6 | 17 | 34 | 57 |
| ordre public | 5 | 13 | 34 | 52 |
| enfants | 1 | 2 | 22 | 25 |
| justice | 3 | 1 | 21 | 25 |
| femmes | 1 | 1 | 20 | 22 |
| terrorisme | 2 | 4 | 13 | 19 |
| police | 1 | 3 | 14 | 18 |
| élus | 1 | 2 | 10 | 13 |
| outre-mer | 0 | 2 | 8 | 10 |
| lieux de privation de liberté | 3 | 3 | 2 | 8 |
| drogue | 0 | 3 | 5 | 8 |
| aide aux victimes | 0 | 0 | 6 | 6 |
| crimes, délits et contraventions | 1 | 1 | 3 | 5 |
| sectes et sociétés secrètes | 0 | 0 | 4 | 4 |
| famille | 0 | 0 | 2 | 2 |
| gendarmerie | 0 | 0 | 2 | 2 |
| gens du voyage | 0 | 0 | 1 | 1 |