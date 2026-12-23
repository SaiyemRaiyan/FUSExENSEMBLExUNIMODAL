# Confirmation test: protocol fixed before any gain on the new datasets was computed

Written 23 December 2026. At this point only unimodal linear probes had been run on the four datasets, to choose usable features.

**Training data of the forecaster.** The released episode tables of the ten datasets used for the ten-dataset leave-one-dataset-out test
(CREMA-D, RAVDESS, CMU-MOSI, CMU-MOSEI, MM-IMDb, UPMC-Food101, CH-SIMS, TMDB, CrisisMMD, Fashion). Nothing from the new datasets enters.

**Forecaster.** As in `common.py`: random forest, 100 trees, three samples per leaf, standardised inputs, one model per method, seeds 0-4.
Feature sets S0-S5. Five shared methods: logit averaging, weighted logits, stacking, concat-MLP, cross-attention.

**New datasets, none used before in this study.** MUStARD (sarcasm, 2 classes; words, voice), SEMAINE (valence above zero, 2 classes; speech, face),
IEMOCAP (6 emotions; words, voice), MELD (7 emotions; words, voice). Published test dialogues where they exist, otherwise dialogue- or
clip-disjoint random splits. IEMOCAP validates on a whole session. Seeds 0-4 (IEMOCAP 0-3, one per validation session), noise levels 0, 1, 2, 4 per branch.

**Criteria.**
- C1 (primary). RF-S3 has a lower MAE than RF-S0, averaged over the four datasets, and on at least three of them.
- C2. RF-S3 has a lower MAE than the mean gain of the ten training datasets, averaged over the four datasets, and on at least three of them.
- C3. Always using weighted logits has a mean regret no higher than the RF-S3 decision rule.
- C4. Without added noise, the best ensemble is at most 1.1 points behind the better of the two fusion networks on every dataset.

All four outcomes are reported, whatever they are. With four datasets the smallest two-sided exact p-value is 0.125, so no significance test decides C1-C4.
