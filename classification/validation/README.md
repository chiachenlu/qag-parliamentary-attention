# Blind validation of the topic classification: instructions

**Goal:** estimate how often the rubrique-based topic matches the policy substance of a question, as a careful human coder judges it.
**Sample:** 100 questions drawn at random from the 1,926 retained, with a fixed seed (`src/07_validation_sample.py`, seed 20240609).

## Files
| File | Use |
|---|---|
| `validation_sample_texts.md` | Read the questions here: id, title and the MP's text. Party and group names are masked as [GROUPE] |
| `validation_sample_review.csv` | Enter your codes here. It opens in Excel with accents intact |
| `validation_sample_original_coding.csv` | **The researcher's original manual coding**, as submitted on 19 Dec 2026 (submitted as `inspect validation_sample_review_draft.csv`, renamed 20 Dec 2026; content unchanged; SHA-256 `8a21c20d…4610`). Kept as the record of the validation procedure (decisions log C11) |
| `validation_sample_coded.csv` | Final coding scored by `src/08`: the original coding, the researcher's decision on V087 (6 → 3) and notes on the re-reviewed cases, on the corrected transcript texts |
| `validation_key_DO_NOT_OPEN.csv` | Rubrique, proposed topic and group for each id. **Don't open it until you have finished coding** |

## How to code
1. For each question, read the title and the text. Ask yourself: *what policy problem does the MP want the government to act on?*
2. Enter **one** code in `coder_topic`, from the list below.
3. If the question really spans two topics, add a second code in `coder_secondary`. Leave it empty otherwise.
4. `coder_confidence`: `sure` or `unsure`. `coder_note`: optional free text.
5. Code each question **on its own merits.** Don't try to guess the official rubrique.
6. When you're done, run `.venv/Scripts/python src/08_score_validation.py`. It writes `outputs/tables/validation_results.md`: percentage agreement, Cohen's kappa, and every disagreement.

## The 20 analysis codes
| Code | Topic | Includes / placement rules (CAP master codebook) |
|---|---|---|
| 1A | Economy, industry & cost of living | inflation, prices, purchasing power; industrial policy, plant closures, reindustrialisation |
| 1B | Public finances & taxation | budget, deficits, public debt, taxes |
| 2 | Civil rights & liberties | discrimination, antisemitism, LGBT+ rights, gender *equality*, secularism and religion, abortion rights, freedom of expression |
| 3 | Health | hospitals, doctors, nurses, medicines, diseases, end of life, care homes (EHPAD) |
| 4 | Agriculture & fisheries | farming, livestock, fishing, animal welfare |
| 5 | Labour & employment | jobs, unemployment insurance, working conditions, strikes and unions, vocational training |
| 6 | Education | schools, teachers, universities, vocational schools, school bullying |
| 7 | Environment & climate | climate, pollution, pesticides, PFAS, biodiversity, water management and drinking water |
| 8 | Energy | energy policy, electricity and gas, fuel prices, nuclear and renewables |
| 9 | Immigration | immigration, foreigners, asylum, removals |
| 10 | Transport | rail, road, air, public transport, road safety |
| 12 | Law, crime & public order | crime, police, riots and public order, terrorism at home, courts, prisons, drugs, **domestic violence and violence against women, child protection and child abuse** |
| 13 | Social welfare (incl. pensions) | **pensions**, poverty, disability, elderly, childcare, voluntary sector, youth programmes |
| 14 | Housing & territorial development | housing, homelessness, urban planning, rural development |
| 15 | Business, banking & disaster relief | firms, shops, banks, consumers, **natural-disaster relief** |
| 17 | Technology & digital | digital, internet, AI, telecoms, space, research |
| 19 | International affairs, EU, defence & trade | foreign policy, wars, EU, humanitarian aid, armed forces, veterans, foreign trade |
| 20 | Government operations | the government, parliament, institutions, local-government finance, civil service, elections, public services |
| 21 | Territorial status & devolution | constitutional or institutional status, autonomy or devolution of a territory (New Caledonia, Guyane, Corsica, …); general overseas policy |
| 23 | Culture, media & sport | arts, heritage, French language, press and broadcasting, sport, Olympic Games |

The **bold** placements follow the CAP master codebook and may feel counter-intuitive, so apply them consistently.

## How to read the result
- Agreement of 80% or more with kappa of 0.7 or more is usually described as good reliability for a topic classification with this many categories.
- Kappa is unstable when some topics appear only once or twice among the 100 questions. Report percentage agreement as well.
- Disagreements concentrated in one rubrique point to a mapping problem. Scattered disagreements point to indexing noise, which should be reported as a limitation.
