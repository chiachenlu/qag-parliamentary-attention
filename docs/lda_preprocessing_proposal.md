# Supplementary LDA: French preprocessing pipeline (proposal)

**Role:** supplementary only. LDA is used to check whether topics found in the *text* resemble the *official-rubrique* topics. It is not used to test any hypothesis.

## Input
`question_text` from `data/processed/qag_clean.csv`. This is the MP's own words only: no government answer, no heckling, no stage directions (see `src/03_extract_question_text.py`).

## Steps

| # | Step | Tool | Why |
|---|---|---|---|
| 1 | Unicode normalisation (NFC), lowercase, curly apostrophe ’ to ' | Python `unicodedata` | The same word can otherwise appear in several encodings |
| 2 | Tokenise and lemmatise ("hôpitaux" → "hôpital", "agricultrices" → "agriculteur") | **spaCy `fr_core_news_sm`**, version pinned in `requirements.txt` | French is heavily inflected. With only 1,926 short texts, LDA would otherwise split one concept across many word forms |
| 3 | Keep only nouns, proper nouns and adjectives | spaCy part-of-speech tags | In QAG, verbs are mostly rhetorical ("allez-vous", "comptez-vous", "pouvez-vous") and carry little topical content |
| 4 | Remove standard French stopwords | spaCy French list | |
| 5 | Remove **parliamentary formulas** with a short custom list kept in `src/stopwords_qag.txt` | | They appear in nearly every question and would dominate the topics |
| 6 | Remove tokens with 2 or fewer characters, digits and punctuation | | Noise |
| 7 | Vectorise: `CountVectorizer(min_df=5, max_df=0.5)`, unigrams | scikit-learn | Drops very rare words (fewer than 5 questions) and words in more than half of all questions. Raw counts are used because LDA models counts; TF-IDF is for the distinctive-vocabulary table, not LDA |
| 8 | `LatentDirichletAllocation(n_components=20, learning_method="batch", max_iter=50, random_state=42)` | scikit-learn | K = 20 matches the number of rubrique topics, which makes the comparison direct. K = 15 and 25 are checked for stability |
| 9 | Compare: assign each question its most probable LDA topic, cross-tabulate with the rubrique topics, and report **normalised mutual information** and the **adjusted Rand index** (`sklearn.metrics`) | scikit-learn | One number for how far text-based topics agree with the official classification |

### Proposed custom stopword list (step 5)
- **Forms of address and roles:** madame, monsieur, mesdames, messieurs, ministre, premier, première, président, présidente, secrétaire, état (as in "secrétaire d'État"), gouvernement, collègue, cher, chère, député, députée, assemblée, hémicycle, question, réponse.
- **Group and party names:** lfi, nupes, insoumis, rn, rassemblement, républicains, lr, renaissance, modem, démocrate, horizons, liot, socialiste, écologiste, communiste, gdr. They are removed so that LDA finds *topics* rather than *party signatures*.
- **Time fillers:** aujourd'hui, hier, demain, année, an, jour, fois, semaine.

Substantive words such as "france", "français", "intérieur" and "santé" are **not** removed by hand. If one is too frequent to be informative, `max_df = 0.5` removes it automatically, so we don't have to judge which words "count".

## Reproducibility
- Fixed `random_state`.
- Pinned versions of spaCy and its model.
- The stopword list is a versioned text file.
- The vectoriser settings are written in the script.

Rerunning the script reproduces the same topics.

## As implemented (src/13_lda_supplementary.py)
- Steps 1–7 as above. Three formulas were added to `src/stopwords_qag.txt` after the token-frequency check and before any model was fitted: *mme*, *groupe*, *apparenté*.
- Step 8 changed from a fixed K = 20 to a predefined grid K ∈ {10, 15, 20, 25, 30} (5 seeds each), as you asked, with a selection rule fixed in advance: coherence (NPMI) and stability across seeds. Selected K = 15.

## Installed
spaCy 3.8.21 and `fr_core_news_sm` 3.8.0 are installed in `.venv` and pinned in `requirements.txt`. Test: "Les agricultrices dénoncent la fermeture des hôpitaux" lemmatises to *agriculteur*, *dénoncer*, *fermeture*, *hôpital*.

## Simpler fallback (if you prefer no spaCy dependency)
Skip steps 2–3 and use `CountVectorizer` with a stopword list and `min_df`/`max_df` only. Topics will be noisier, with plural and singular forms split, but the pipeline needs only scikit-learn. **Recommendation:** use spaCy. It's one extra install, it is standard in French text analysis, and it makes the top words much easier to read.
