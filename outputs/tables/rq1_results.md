# RQ1 results (exploratory)

Rarefied Shannon entropy over 20 topics; k = 100 questions, R = 2000 draws, seed 20240609. Maximum possible entropy log2(20) = 4.32 bits.

## Groups (primary specification)

| group | size_start | size_class | n_questions | questions_per_seat | H_rarefied | H_p2.5 | H_p97.5 | effective_topics | H_all_questions | topics_used | mps | H_mp_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RE | 172 | large | 346 | 2.01 | 3.85 | 3.64 | 4.03 | 14.4 | 3.95 | 20 | 50 | 1.1 |
| RN | 89 | large | 277 | 3.11 | 3.72 | 3.53 | 3.89 | 13.19 | 3.82 | 19 | 58 | 1.24 |
| LFI | 75 | large | 278 | 3.71 | 3.81 | 3.61 | 3.96 | 13.99 | 3.91 | 20 | 69 | 1.23 |
| LR | 62 | large | 208 | 3.35 | 3.85 | 3.69 | 3.99 | 14.38 | 3.93 | 20 | 39 | 1.34 |
| DEM | 48 | large | 138 | 2.88 | 3.87 | 3.76 | 3.97 | 14.65 | 3.92 | 19 | 28 | 1.27 |
| SOC | 31 | small | 136 | 4.39 | 3.83 | 3.7 | 3.94 | 14.21 | 3.87 | 20 | 31 | 1.37 |
| HOR | 30 | small | 135 | 4.5 | 3.83 | 3.72 | 3.94 | 14.27 | 3.87 | 19 | 24 | 1.39 |
| ECOLO | 23 | small | 137 | 5.96 | 3.63 | 3.5 | 3.75 | 12.39 | 3.67 | 18 | 19 | 1.16 |
| GDR | 22 | small | 137 | 6.23 | 3.84 | 3.72 | 3.94 | 14.29 | 3.88 | 19 | 24 | 1.36 |
| LIOT | 16 | small | 134 | 8.38 | 3.85 | 3.74 | 3.94 | 14.38 | 3.88 | 18 | 19 | 1.31 |

`H_p2.5`/`H_p97.5`: percentiles over the 2,000 draws (within-sample variability, not a confidence interval). `effective_topics` = 2^H. `mps`/`H_mp_mean`: supplementary MP-level entropy (MPs with >= 3 questions, each rarefied to 3; maximum log2 3 = 1.58).

## Tests and sensitivity analyses (one-sided, exact)

| specification | k | n_questions | H_small_mean | H_large_mean | T_large_minus_small | p_split | spearman_rho | p_spearman |
|---|---|---|---|---|---|---|---|---|
| Primary (k=100) | 100 | 1926 | 3.795 | 3.819 | 0.023 | 0.313 | 0.091 | 0.406 |
| S1 overseas = 21 | 100 | 1926 | 3.677 | 3.85 | 0.173 | 0.008 | 0.697 | 0.015 |
| S2 secondary codes | 100 | 1926 | 3.778 | 3.82 | 0.042 | 0.171 | 0.055 | 0.446 |
| S3 pensions excluded | 100 | 1811 | 3.841 | 3.819 | -0.022 | 0.655 | -0.139 | 0.659 |
| S4 k=50 | 50 | 1926 | 3.645 | 3.668 | 0.023 | 0.337 | -0.127 | 0.646 |
| S4 k=130 | 130 | 1926 | 3.83 | 3.855 | 0.026 | 0.306 | -0.055 | 0.567 |
| S5 NI reassigned | 100 | 1930 | 3.793 | 3.82 | 0.027 | 0.306 | -0.055 | 0.567 |
| S6 alternative codes | 100 | 1926 | 3.856 | 3.86 | 0.004 | 0.472 | 0.067 | 0.433 |

## Monte Carlo stability (primary specification, 5 other seeds)

| seed | T_large_minus_small | p_split | spearman_rho | p_spearman |
|---|---|---|---|---|
| 1 | 0.027 | 0.298 | 0.055 | 0.446 |
| 2 | 0.026 | 0.31 | -0.055 | 0.567 |
| 3 | 0.027 | 0.306 | -0.055 | 0.567 |
| 4 | 0.025 | 0.31 | -0.055 | 0.567 |
| 5 | 0.027 | 0.321 | -0.127 | 0.646 |

Most groups lie within about 0.05 bits of each other, so their rank order (and hence Spearman's rho) changes with the random draws; the split statistic T is stable.

Supplementary MP level: Spearman's rho (seats vs mean MP entropy) = -0.49, exact one-sided p = 0.93.