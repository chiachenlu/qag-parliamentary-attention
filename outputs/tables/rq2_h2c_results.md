# RQ2 results: H2c (left-bloc proximity)

Jensen-Shannon distance (base 2) between group topic distributions. D = mean left-other - mean left-left (H2c predicts D > 0). Exact one-sided p over the 210 four-group sets; rank 1 = tightest set.

## Distance matrix (primary)

| index | LFI | GDR | ECOLO | SOC | LIOT | RE | DEM | HOR | LR | RN |
|---|---|---|---|---|---|---|---|---|---|---|
| LFI | 0.0 | 0.245 | 0.239 | 0.252 | 0.303 | 0.221 | 0.291 | 0.247 | 0.295 | 0.354 |
| GDR | 0.245 | 0.0 | 0.369 | 0.247 | 0.361 | 0.334 | 0.343 | 0.323 | 0.314 | 0.389 |
| ECOLO | 0.239 | 0.369 | 0.0 | 0.369 | 0.432 | 0.358 | 0.369 | 0.364 | 0.406 | 0.411 |
| SOC | 0.252 | 0.247 | 0.369 | 0.0 | 0.314 | 0.272 | 0.257 | 0.256 | 0.21 | 0.338 |
| LIOT | 0.303 | 0.361 | 0.432 | 0.314 | 0.0 | 0.365 | 0.391 | 0.32 | 0.264 | 0.378 |
| RE | 0.221 | 0.334 | 0.358 | 0.272 | 0.365 | 0.0 | 0.235 | 0.232 | 0.28 | 0.302 |
| DEM | 0.291 | 0.343 | 0.369 | 0.257 | 0.391 | 0.235 | 0.0 | 0.299 | 0.301 | 0.327 |
| HOR | 0.247 | 0.323 | 0.364 | 0.256 | 0.32 | 0.232 | 0.299 | 0.0 | 0.237 | 0.322 |
| LR | 0.295 | 0.314 | 0.406 | 0.21 | 0.264 | 0.28 | 0.301 | 0.237 | 0.0 | 0.223 |
| RN | 0.354 | 0.389 | 0.411 | 0.338 | 0.378 | 0.302 | 0.327 | 0.322 | 0.223 | 0.0 |

## H2c statistic by specification

| specification | mean_left_left | mean_left_other | D | p_exact | rank_of_left_bloc_among_210 | D_boot_p2.5 | D_boot_p97.5 | mean_all_pairs |
|---|---|---|---|---|---|---|---|---|
| Primary | 0.287 | 0.323 | 0.037 | 0.124 | 26 | -0.011 | 0.065 | 0.31 |
| S4 equal samples (k=130) | 0.305 | 0.343 | 0.038 | 0.071 | 15 | nan | nan | 0.332 |
| S1 overseas = 21 | 0.36 | 0.373 | 0.013 | 0.386 | 81 | nan | nan | 0.354 |
| S2 secondary codes | 0.292 | 0.324 | 0.032 | 0.152 | 32 | nan | nan | 0.312 |
| S3 pensions excluded | 0.302 | 0.321 | 0.02 | 0.281 | 59 | nan | nan | 0.314 |
| S5 NI reassigned | 0.285 | 0.322 | 0.037 | 0.119 | 25 | nan | nan | 0.309 |
| S6 alternative codes | 0.256 | 0.302 | 0.046 | 0.1 | 21 | nan | nan | 0.293 |
| T12 diagnostic (4 rubriques dropped) | 0.286 | 0.328 | 0.042 | 0.095 | 20 | nan | nan | 0.313 |

## Nearest neighbours (primary)

| group | nearest | distance | second | distance_2 |
|---|---|---|---|---|
| LFI | RE | 0.221 | ECOLO | 0.239 |
| GDR | LFI | 0.245 | SOC | 0.247 |
| ECOLO | LFI | 0.239 | RE | 0.358 |
| SOC | LR | 0.21 | GDR | 0.247 |
| LIOT | LR | 0.264 | LFI | 0.303 |
| RE | LFI | 0.221 | HOR | 0.232 |
| DEM | RE | 0.235 | SOC | 0.257 |
| HOR | RE | 0.232 | LR | 0.237 |
| LR | SOC | 0.21 | RN | 0.223 |
| RN | LR | 0.223 | RE | 0.302 |