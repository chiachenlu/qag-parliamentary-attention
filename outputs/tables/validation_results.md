# Validation of the topic classification

**Procedure.** 100 questions drawn at random (seed 20240609). The coder saw only the title and the question text (party names masked), never the rubrique, the proposed topic or the group. **Coding was done manually by the researcher** (single coder, who also approved the coding scheme), with a code, an optional secondary code and a confidence level for every question; the researcher then re-reviewed the 34 medium- or low-confidence cases (changing 1). An AI-generated coding was explored but not used (decisions log C11).

- n = 100
- Strict agreement (same primary code): **86%** (95% bootstrap CI 79%-92%)
- Lenient agreement (either secondary code matches the other's primary): **91%** (95% CI 85%-96%)
- Cohen's kappa (primary codes): **0.85** (95% CI 0.77-0.91); kappa is imprecise when many topics occur only a few times in 100 questions.
- Diagnostic only: strict agreement with the S6 alternative coding: 84%.

## Agreement by source of the proposed code

| topic_source | n | strict | lenient |
|---|---|---|---|
| question_level | 5 | 1.0 | 1.0 |
| rubrique | 95 | 0.85 | 0.91 |

## Agreement by the coder's confidence

| coder_confidence | n | strict | lenient |
|---|---|---|---|
| high | 66 | 0.95 | 0.97 |
| low | 1 | 1.0 | 1.0 |
| medium | 33 | 0.67 | 0.79 |

## Agreement by review status

| review_status | n | strict | lenient |
|---|---|---|---|
| high confidence; not re-reviewed | 66 | 0.95 | 0.97 |
| medium/low confidence; re-reviewed by researcher | 28 | 0.68 | 0.79 |
| medium/low confidence; re-reviewed by researcher, decision recorded | 6 | 0.67 | 0.83 |

## Agreement by proposed topic

| topic | n | agreed | share |
|---|---|---|---|
| 10 | 4 | 3 | 0.75 |
| 12 | 16 | 10 | 0.62 |
| 13 | 9 | 7 | 0.78 |
| 14 | 5 | 5 | 1.0 |
| 15 | 6 | 5 | 0.83 |
| 19 | 11 | 11 | 1.0 |
| 1A | 4 | 3 | 0.75 |
| 2 | 2 | 1 | 0.5 |
| 20 | 3 | 3 | 1.0 |
| 3 | 11 | 11 | 1.0 |
| 4 | 8 | 7 | 0.88 |
| 5 | 3 | 3 | 1.0 |
| 6 | 2 | 2 | 1.0 |
| 7 | 5 | 5 | 1.0 |
| 8 | 7 | 6 | 0.86 |
| 9 | 4 | 4 | 1.0 |

## Disagreement pairs (proposed -> coder)

| topic | coder_topic | n |
|---|---|---|
| 13 | 6 | 2 |
| 12 | 13 | 1 |
| 12 | 15 | 1 |
| 12 | 20 | 1 |
| 10 | 5 | 1 |
| 12 | 3 | 1 |
| 12 | 5 | 1 |
| 12 | 6 | 1 |
| 15 | 1A | 1 |
| 1A | 5 | 1 |
| 2 | 12 | 1 |
| 4 | 19 | 1 |
| 8 | 7 | 1 |

## All disagreements

| val_id | title | rubrique | topic_source | topic | coder_topic | coder_secondary | lenient | coder_confidence | coder_note |
|---|---|---|---|---|---|---|---|---|---|
| V002 | AUGMENTATION DES FRANCHISES MÉDICALES | sécurité des biens et des personnes | rubrique | 12 | 3 | 13 | False | high |  |
| V005 | RATIFICATION DU CETA | agriculture | rubrique | 4 | 19 | 4 | True | medium |  |
| V006 | SITUATION DES FEMMES ET RÉFORME DES RETRAITES | femmes | rubrique | 12 | 13 | 2 | False | medium |  |
| V012 | MORT DE THOMAS À CRÉPOL | discriminations | rubrique | 2 | 12 | 2 | True | medium |  |
| V019 | SITUATION DE L'ENTREPRISE BIOGARAN | entreprises | rubrique | 15 | 1A | 5 | False | medium |  |
| V025 | SCOLARISATION DES ENFANTS AUTISTES | personnes handicapées | rubrique | 13 | 6 | 13 | True | medium |  |
| V028 | HOMMAGE À GISÈLE HALIMI | femmes | rubrique | 12 | 20 | 2 | False | medium | Retained 20: the request is admission to the Panthéon, not a change in women's-rights policy. |
| V030 | INÉGALITÉS SCOLAIRES EN SEINE-SAINT-DENIS | retraites : régime général | rubrique | 13 | 6 |  | False | high |  |
| V031 | EFFONDREMENT D'UN IMMEUBLE À MARSEILLE | aide aux victimes | rubrique | 12 | 15 | 14 | False | medium |  |
| V035 | STATUT DES SAPEURS-POMPIERS VOLONTAIRES | sécurité des biens et des personnes | rubrique | 12 | 5 | 20 | False | medium |  |
| V060 | INTERDICTION DES VOITURES THERMIQUES | énergie et carburants | rubrique | 8 | 7 | 1A | False | medium |  |
| V063 | ATTAQUE TERRORISTE À ARRAS | terrorisme | rubrique | 12 | 6 | 12 | True | medium | Retained 6: the question asks about support and resources for teaching staff. |
| V064 | COMPÉTENCES DANS LE SECTEUR AUTOMOBILE | automobiles | rubrique | 10 | 5 | 1A | False | medium |  |
| V094 | BAS SALAIRES ET POUVOIR D'ACHAT | pouvoir d'achat | rubrique | 1A | 5 | 1A | True | high |  |