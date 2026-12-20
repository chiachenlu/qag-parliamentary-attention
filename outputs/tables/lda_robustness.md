# Robustness of the main findings to an LDA-based measure of attention

CAP results are the primary specification (src/10-12). LDA: the 15-topic model of src/13. H2b uses only pairs with a clear CAP-LDA correspondence fixed beforehand (classification/lda_cap_correspondence.csv) and is exploratory.

## Robustness table

| hypothesis | measure | estimate | p | supported |
|---|---|---|---|---|
| H1 small < large entropy | CAP | T = 0.005 (normalised), rho = 0.09 | split 0.313; rho 0.406 | no |
| H1 small < large entropy | LDA dominant | T = 0.003 (normalised), rho = 0.26 | split 0.421; rho 0.235 | no |
| H1 small < large entropy | LDA probabilities | T = 0.004 (normalised), rho = 0.33 | split 0.278; rho 0.174 | no |
| H2a distributions differ | CAP | V = 0.164 (null mean 0.098) | < 0.001 | yes |
| H2a distributions differ | LDA dominant | V = 0.167 (null mean 0.084) | < 0.001 | yes |
| H2b RN - immigration | CAP (Holm over 11) | r = 7.64, +7.6 pts | Holm 0.001 | yes |
| H2b RN - immigration | LDA dominant (Holm over 6, exploratory) | r = 7.94, +5.8 pts | Holm < 0.001 | yes |
| H2b RN - policing/justice | CAP (Holm over 11) | r = 2.22, +4.3 pts | Holm 0.097 | no |
| H2b RN - policing/justice | LDA dominant (Holm over 6, exploratory) | r = 3.60, +5.7 pts | Holm 0.002 | yes |
| H2b LR - policing/justice | CAP (Holm over 11) | r = -1.26, -2.9 pts | Holm 1.000 | no |
| H2b LR - policing/justice | LDA dominant (Holm over 6, exploratory) | r = -0.07, -0.1 pts | Holm 0.571 | no |
| H2b LFI - pension reform | CAP (Holm over 11) | r = 0.81, +1.3 pts | Holm 1.000 | no |
| H2b LFI - pension reform | LDA dominant (Holm over 6, exploratory) | r = 2.93, +4.0 pts | Holm 0.008 | yes |
| H2b GDR - pension reform | CAP (Holm over 11) | r = 3.15, +7.7 pts | Holm 0.017 | yes |
| H2b GDR - pension reform | LDA dominant (Holm over 6, exploratory) | r = 5.48, +11.1 pts | Holm < 0.001 | yes |
| H2b SOC - pension reform | CAP (Holm over 11) | r = 2.89, +7.1 pts | Holm 0.030 | yes |
| H2b SOC - pension reform | LDA dominant (Holm over 6, exploratory) | r = 2.99, +6.1 pts | Holm 0.008 | yes |
| H2c left bloc closer | CAP | D = 0.037, rank 26/210 | 0.124 | no |
| H2c left bloc closer | LDA dominant | D = 0.062, rank 5/210 | 0.024 | yes |
| H2c left bloc closer | LDA dominant, equal samples (k=130) | D = 0.063, rank 3/210 | 0.014 | yes |
| H2c left bloc closer | LDA probabilities | D = 0.062, rank 1/210 | 0.005 | yes |

## H1: entropy by group (k = 100, 2,000 draws)

`H_*` raw entropy in bits; `Hn_*` normalised by log2 of the number of topics (CAP 20, LDA 15).

| group | size_start | n | Hn_cap | H_dom | Hn_dom | H_prob | Hn_prob |
|---|---|---|---|---|---|---|---|
| LFI | 75 | 278 | 0.881 | 3.578 | 0.916 | 3.68 | 0.942 |
| GDR | 22 | 137 | 0.888 | 3.341 | 0.855 | 3.624 | 0.928 |
| ECOLO | 23 | 137 | 0.84 | 3.555 | 0.91 | 3.702 | 0.948 |
| SOC | 31 | 136 | 0.886 | 3.549 | 0.908 | 3.662 | 0.937 |
| LIOT | 16 | 134 | 0.89 | 3.518 | 0.901 | 3.634 | 0.93 |
| RE | 172 | 346 | 0.89 | 3.643 | 0.932 | 3.731 | 0.955 |
| DEM | 48 | 138 | 0.896 | 3.575 | 0.915 | 3.69 | 0.945 |
| HOR | 30 | 135 | 0.887 | 3.643 | 0.933 | 3.734 | 0.956 |
| LR | 62 | 208 | 0.89 | 3.453 | 0.884 | 3.666 | 0.938 |
| RN | 89 | 277 | 0.861 | 3.419 | 0.875 | 3.661 | 0.937 |

## H1: Monte Carlo stability (5 other seeds)

| seed | measure | T_normalised | p_split | rho | p_rho |
|---|---|---|---|---|---|
| 1 | LDA dominant | 0.003 | 0.425 | 0.261 | 0.235 |
| 1 | LDA probabilities | 0.003 | 0.29 | 0.333 | 0.174 |
| 2 | LDA dominant | 0.003 | 0.437 | 0.261 | 0.235 |
| 2 | LDA probabilities | 0.004 | 0.278 | 0.333 | 0.174 |
| 3 | LDA dominant | 0.003 | 0.421 | 0.261 | 0.235 |
| 3 | LDA probabilities | 0.004 | 0.278 | 0.333 | 0.174 |
| 4 | LDA dominant | 0.003 | 0.429 | 0.261 | 0.235 |
| 4 | LDA probabilities | 0.004 | 0.27 | 0.382 | 0.139 |
| 5 | LDA dominant | 0.003 | 0.425 | 0.261 | 0.235 |
| 5 | LDA probabilities | 0.004 | 0.27 | 0.382 | 0.139 |

## H2a: chi-square, 10 groups x 15 dominant LDA topics

| chi2 | df | p_asymptotic | p_perm_week | cramers_v | cramers_v_null_mean | share_cells_E_lt5 |
|---|---|---|---|---|---|---|
| 481.7468 | 126 | 0.0 | 0.0001 | 0.1667 | 0.0839 | 0.1067 |

## H2b (exploratory): corresponding pairs

| group | lda_topic | cap_topic | O | E | diff_pp | adj_residual | p_perm_week | p_holm_6 | cap_adj_residual | cap_diff_pp | cap_p_holm_11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| RN | 15 | 9 | 21 | 4.89 | 5.816 | 7.944 | 0.0 | 0.001 | 7.644 | 7.559 | 0.001 |
| RN | 9 | 12 | 40 | 24.306 | 5.666 | 3.602 | 0.0 | 0.002 | 2.221 | 4.339 | 0.097 |
| LR | 9 | 12 | 18 | 18.251 | -0.121 | -0.065 | 0.571 | 0.571 | -1.258 | -2.896 | 1.0 |
| LFI | 14 | 13 | 29 | 17.898 | 3.993 | 2.933 | 0.003 | 0.008 | 0.811 | 1.338 | 1.0 |
| GDR | 14 | 13 | 24 | 8.82 | 11.08 | 5.483 | 0.0 | 0.001 | 3.146 | 7.705 | 0.017 |
| SOC | 14 | 13 | 17 | 8.756 | 6.062 | 2.988 | 0.004 | 0.008 | 2.887 | 7.099 | 0.03 |