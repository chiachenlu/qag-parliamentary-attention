# Supplementary LDA (exploratory)

Vocabulary 3818 lemmas (min_df 5, max_df 0.5); median 84 tokens per question; 0 empty documents.

## Model selection (5 seeds per K; rule fixed in advance: best mean rank of coherence and stability)

| K | coherence_npmi | coherence_sd | stability | stability_sd | diversity | typical_seed | rank_coherence | rank_stability | mean_rank | selected |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0.14 | 0.006 | 0.728 | 0.033 | 0.686 | 5 | 5.0 | 1.0 | 3.0 | False |
| 15 | 0.152 | 0.011 | 0.667 | 0.029 | 0.65 | 4 | 1.0 | 2.0 | 1.5 | True |
| 20 | 0.145 | 0.012 | 0.633 | 0.014 | 0.62 | 4 | 2.0 | 4.0 | 3.0 | False |
| 25 | 0.14 | 0.015 | 0.636 | 0.024 | 0.61 | 4 | 4.0 | 3.0 | 3.5 | False |
| 30 | 0.141 | 0.015 | 0.606 | 0.027 | 0.578 | 3 | 3.0 | 5.0 | 4.0 | False |

Selected: K = 15, seed 4 (the most typical of the 5 runs).

## Agreement with the CAP classification (dominant LDA topic vs primary CAP topic)

| K | seed | NMI | NMI_shuffled_mean | ARI | vocabulary | empty_documents | median_tokens_per_question |
|---|---|---|---|---|---|---|---|
| 15 | 4 | 0.437 | 0.027 | 0.302 | 3818 | 0 | 84.0 |

## Topics of the selected model (prevalence = mean topic share, %; purity = share of the topic's questions in its main CAP topic)

| lda_topic | label | prevalence | n_dominant | coherence_npmi | stability | main_cap_topic | purity | cap_entropy_bits | top_words |
|---|---|---|---|---|---|---|---|---|---|
| 5 | Cost of living, energy & economy | 12.6 | 276 | 0.16 | 0.85 | 1A Economy | 0.26 | 3.05 | français, pourcent, prix, euro, entreprise, économie, énergie, milliard, france, électricité |
| 13 | Health system & hospitals | 9.4 | 182 | 0.25 | 0.93 | 3 Health | 0.73 | 1.58 | santé, service, urgence, hôpital, public, médecin, soin, soignant, situation, médical |
| 9 | Policing, justice & public order | 8.5 | 169 | 0.21 | 0.73 | 12 Law & crime | 0.76 | 1.62 | violence, justice, ordre, force, policier, intérieur, police, sécurité, république, élu |
| 11 | Foreign affairs & wars | 8.0 | 160 | 0.18 | 0.87 | 19 Intl. & EU | 0.79 | 1.47 | france, européen, europe, guerre, international, union, ukraine, israélien, droit, pays |
| 2 | Women, children & victims | 7.8 | 146 | 0.08 | 0.62 | 12 Law & crime | 0.3 | 3.19 | enfant, femme, santé, pourcent, vie, droit, association, famille, violence, victime |
| 3 | Schools & education | 7.7 | 149 | 0.29 | 0.92 | 6 Education | 0.6 | 2.05 | école, éducation, élève, enfant, national, professionnel, jeune, enseignant, classe, jeunesse |
| 4 | Housing & local government | 7.3 | 119 | 0.09 | 0.65 | 14 Housing | 0.32 | 3.11 | logement, public, territoire, social, loi, collectivité, local, commune, finance, crise |
| 7 | Republic, extremism & liberties | 7.2 | 144 | 0.04 | 0.72 | 12 Law & crime | 0.33 | 2.82 | république, france, extrême, liberté, français, droit, mayotte, droite, politique, national |
| 14 | Pension reform | 6.9 | 124 | 0.1 | 0.77 | 13 Social welfare | 0.62 | 2.13 | retraite, réforme, français, loi, projet, social, pays, texte, travail, débat |
| 8 | Ecological transition & transport | 6.6 | 129 | 0.1 | 0.65 | 7 Environment | 0.33 | 2.76 | écologique, transition, transport, climatique, plan, territoire, projet, france, pays, énergie |
| 6 | Water, fires & local emergencies | 4.4 | 82 | 0.09 | 0.61 | 7 Environment | 0.27 | 2.47 | eau, pompier, département, incendie, médicament, territoire, catastrophe, habitant, sapeur, situation |
| 10 | Employment & industry | 4.1 | 73 | 0.1 | 0.55 | 5 Labour | 0.36 | 2.88 | emploi, entreprise, salarié, femme, travail, chômage, droit, france, site, industriel |
| 1 | Agriculture & food sovereignty | 4.0 | 94 | 0.21 | 0.82 | 4 Agriculture | 0.76 | 1.26 | agriculteur, agriculture, agricole, alimentaire, filière, français, souveraineté, européen, loi, france |
| 12 | Olympics, sport & rural areas | 3.4 | 45 | 0.11 | 0.53 | 23 Culture & media | 0.31 | 3.08 | jeu, france, rural, olympique, ville, monde, français, territoire, sport, culture |
| 15 | Immigration | 2.1 | 34 | 0.12 | 0.6 | 9 Immigration | 0.79 | 1.25 | français, immigration, pays, étranger, migratoire, intérieur, politique, migrant, france, pourcent |

## Example questions (highest topic weight)

| lda_topic | label | examples |
|---|---|---|
| 5 | Cost of living, energy & economy | QG1639: Augmentation Des Coûts De L'Énergie À La Réunion | QG1090: Prix De L'Électricité | QG229: Perspectives Économiques |
| 13 | Health system & hospitals | QG442: Crise De L'Hôpital | QG90: Bilan Du Ségur De La Santé | QG495: Crise Du Système De Santé |
| 9 | Policing, justice & public order | QG1046: Violences Urbaines Et Réponse Pénale | QG1883: Sécurité Des Agents De L'Administration Pénitentiaire | QG1767: Assassinat De Shemseddine |
| 11 | Foreign affairs & wars | QG504: Situation En Ukraine | QG1925: Conflit Israélo-Palestinien | QG1866: Réquisitions Du Procureur De La Cpi |
| 2 | Women, children & victims | QG1365: Substances Polyfluoroalkylées Dans Les Sols Et Les Aliments | QG1272: Stratégie De Dépistage Du Cancer Du Sein | QG1150: Lutte Contre L'Endométriose |
| 3 | Schools & education | QG1154: Politique Éducative | QG1649: Inégalités Scolaires En Seine-Saint-Denis | QG940: Élèves En Situation De Handicap Intellectuel |
| 4 | Housing & local government | QG74: Lutte Contre La Spéculation Dans L'Immobilier Touristique | QG931: Crise Du Logement | QG997: Crise Du Logement À La Réunion |
| 7 | Republic, extremism & liberties | QG206: Dissolution Des Groupuscules Fascistes Et Antirépublicains | QG1300: Lutte Contre L'Islamisme Radical | QG124: Manifestations En Iran |
| 14 | Pension reform | QG726: Réforme Des Retraites | QG588: Réforme Des Retraites | QG526: Réforme Des Retraites |
| 8 | Ecological transition & transport | QG73: Modernisation Et Développement Du Réseau Ferroviaire | QG1127: Planification Écologique | QG573: Titre De Transport Unique |
| 6 | Water, fires & local emergencies | QG219: Gestion De L'Eau Dans Les Deux-Sèvres | QG1289: Tempête Ciaran | QG862: Présence Des Loups Sur Le Territoire |
| 10 | Employment & industry | QG1394: Chômage Des Seniors | QG1761: Réforme De L'Assurance Chômage | QG1630: Politique À L'Égard Des Chômeurs |
| 1 | Agriculture & food sovereignty | QG847: Situation De L'Agriculture Biologique | QG1600: Pêche Industrielle | QG486: Interdiction Des Néonicotinoïdes |
| 12 | Olympics, sport & rural areas | QG1651: Village Olympique | QG1874: Jeux Paralympiques | QG1020: Passage De La Flamme Olympique Dans Les Territoires |
| 15 | Immigration | QG853: Immigration Sur Le Territoire | QG246: Ocean Viking | QG105: Pression Migratoire |

## CAP topics: concentration across LDA topics

| cap_topic | n | main_lda_topic | share_in_main_lda | lda_topics_with_10pct+ |
|---|---|---|---|---|
| 1A Economy | 102 | Cost of living, energy & economy | 0.7 | 2 |
| 1B Public finances | 50 | Cost of living, energy & economy | 0.48 | 2 |
| 2 Civil rights | 56 | Republic, extremism & liberties | 0.52 | 2 |
| 3 Health | 181 | Health system & hospitals | 0.73 | 2 |
| 4 Agriculture | 107 | Agriculture & food sovereignty | 0.66 | 2 |
| 5 Labour | 47 | Employment & industry | 0.55 | 3 |
| 6 Education | 108 | Schools & education | 0.82 | 1 |
| 7 Environment | 105 | Ecological transition & transport | 0.41 | 4 |
| 8 Energy | 87 | Cost of living, energy & economy | 0.76 | 2 |
| 9 Immigration | 63 | Immigration | 0.43 | 4 |
| 10 Transport | 64 | Ecological transition & transport | 0.59 | 3 |
| 12 Law & crime | 278 | Policing, justice & public order | 0.46 | 3 |
| 13 Social welfare | 189 | Pension reform | 0.41 | 4 |
| 14 Housing | 68 | Housing & local government | 0.56 | 2 |
| 15 Business | 90 | Cost of living, energy & economy | 0.48 | 2 |
| 17 Technology | 23 | Olympics, sport & rural areas | 0.26 | 3 |
| 19 Intl. & EU | 167 | Foreign affairs & wars | 0.76 | 2 |
| 20 Gov. operations | 82 | Housing & local government | 0.22 | 4 |
| 21 Territorial status | 23 | Employment & industry | 0.43 | 2 |
| 23 Culture & media | 36 | Olympics, sport & rural areas | 0.39 | 2 |