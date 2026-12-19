# Verification report: supplementary.tex

Repository: https://github.com/SaiyemRaiyan/FUSExENSEMBLExUNIMODAL, commit `99cc79b8f24c251cca11fd3c14bebe49dd23ef2f` (read only, not changed)
Report date: 19 December 2026

## 1. Result

| Check | Outcome |
|---|---|
| Compilation (pdfLaTeX, 3 passes) | 52 pages, 0 errors, 0 undefined references or citations |
| Content | 65 tables (S1-S65), 15 figures (S1-S15), 50 references |
| Table numbers against the repository files | 7,166 numbers extracted; 7,042 matched to the source column; the other 124 are not CSV results (section 3) |
| Numbers against the correct row (method or rule name) | 5,271 checked, 0 mismatches |
| Hypothesis table (S7) against the stored verdicts | 44 cells, 0 mismatches |
| Recomputation of stored results from the episode tables | 50 checks, largest difference 1.5e-11, 0 verdict mismatches |
| Every table and figure cited in the text; every reference cited | Yes |

## 2. Recomputation from the episode tables

The repository's result tables were not only copied. These were recomputed for all six corpora from the stored episode tables, using the definitions in the notebooks:

- fusion gain (macro-F1 minus the best unimodal model chosen on validation data)
- ROPE posterior mean, probability and verdict
- ridge gain forecasts (S0-S5) under LOCO and LOSO: MAE; also Spearman correlation for four corpora
- decision regret and family accuracy of the ridge-based and fixed rules
- family comparison by input quality

**Not recomputed:** random-forest forecasts, leave-one-dataset-out results, encoder training, fine-tuning and feature extraction. Their values match the stored CSV files, but the experiments were not rerun.

The family comparison by regime for CREMA-D and RAVDESS (Table S8) is not stored in the repository. It was computed here from the episode tables; the same code reproduces the stored tables of the other four corpora.

## 3. The 124 numbers without a CSV match

- 93 are in the hypothesis table, which stores results as text; they were checked separately (44 cells, 0 mismatches).
- 13 are part of encoder names or descriptions.
- The rest are citation numbers and phrases such as "5-fold" or "ResNet-18" in the literature tables.

## 4. Points that need an author's decision

1. **Author block.** Names and affiliations are placeholders, marked `% >>> Replace` in `supplementary.tex`.
2. **Two literature rows were left out** because the repository does not identify their publications: CREMA-D "clean-split heterogeneous deep ensemble", WAR 71.10 (notebook reference [7]), and RAVDESS "MFCC-CNN-BiLSTM + ResNet3D-18 + MLP", WAR 96.06 (notebook reference [9]). They are kept as a LaTeX comment after Table S15.
3. **TMC on UPMC-Food101 (91.30%).** The frozen design file records it as a frozen-encoder result, but the TMC paper describes end-to-end training. Table S44 states this. H7 would also hold against the best fine-tuned value in that table (94.70%).
4. **Other literature values.** These were confirmed in the source papers: Hurt 2026, InfMasking, TMC/EDL, EBMC and the 85.15 of Jiang et al. The remaining published values are quoted as recorded in the repository and were not checked again, including UniS-MMC, BalanceBenchmark, batch augmentation, Gallo et al., MMBT, MultiBench, EMOE and DPDF-LQ.
5. **A notebook note was not used:** "76.39 on an actor-independent split" was not found in the source that it cites.

## 5. Limits of the experiments themselves

- UPMC-Food101 has two seeds; its confidence intervals and posterior masses are weak evidence.
- Leave-one-dataset-out between CREMA-D and RAVDESS, and fine-tuning (H8) on UPMC-Food101, were not run.
- The CMU-MOSI and CMU-MOSEI designs were amended after earlier results had been seen; the supplement discloses this.
- H6 (better forecasts on an unseen dataset) is not met in any study.
- Ridge forecasts for CREMA-D trained on CMU-MOSI have errors above 100 macro-F1 points for S2-S5 (Table S56).
- H4 and H5 take the best of 12 predictors, which is optimistic.
- On CMU-MOSI, reference transcripts score below the recognised speech, so they are not an upper bound.

## 6. References

24 DOIs were checked in Crossref: all resolve to the cited work and none is marked as retracted. 26 arXiv records match in title and authors; their retraction status was not checked.

## 7. Template and compilation

- Class: Elsevier CAS single column (`cas-sc`, version 2.3), numbered references in the `elsarticle-num` style, inserted as a ready `supplementary_reference.tex`, so BibTeX is not needed.
- To compile: `pdflatex supplementary.tex` three times, in the unzipped folder.
- The log has one "Overfull \hbox (117.08pt)" message. It also appears in an empty `cas-sc` document and nothing is cut off on the page.
- The Information Fusion guide for authors could not be opened from this workspace. Please check its current rules for supplementary files before submission.

## 8. Source of each table

| No. | Caption | Repository files |
|---|---|---|
| S1 | Datasets after cleaning, evaluation splits and external data used for cross-dataset tests. | `CMU-MOSEI/Code/CMU-MOSEI updated.ipynb`; `CMU-MOSI/Code/cmu-mosi-final-version.ipynb`; `CREMA-D/notebooks/crema-d.ipynb`; `MM-IMDB/Code/mm-imdb-updated.ipynb`; `RAVDESS/notebooks/ravedess.ipynb`; `UPMC-Food101/Code/upmc-food101-updated.ipynb` |
| S2 | Nested diagnostic feature sets, all computed on validation predictions of the two unimodal models. | `CMU-MOSI/metadata/frozen_design.json`; `CREMA-D/results/metadata/frozen_design.json` |
| S3 | Hypotheses and numerical criteria fixed in the hashed design files. | `CMU-MOSI/metadata/frozen_design.json`; `MM-IMDB/metadata/frozen_design.json` |
| S4 | Training configuration of the unimodal and fusion heads. | `CMU-MOSEI/metadata/frozen_design.json`; `CMU-MOSI/metadata/frozen_design.json`; `CREMA-D/results/tables/selected_config_CREMA-D.json`; `CREMA-D/results/tables/tuned_hparams_CREMA-D.json`; `MM-IMDB/metadata/frozen_design.json`; `RAVDESS/results/tables/selected_config_RAVDESS.json`; `RAVDESS/results/tables/tuned_hparams_RAVDESS.json`; `UPMC-Food101/metadata/frozen_design.json` |
| S5 | Pretrained encoders. All encoder weights stay frozen except in the fine-tuning comparisons. | `CMU-MOSEI/tables/encoder_lineage_table.csv`; `CMU-MOSI/tables/encoder_lineage_table.csv`; `CREMA-D/results/tables/encoder_lineage_CREMA-D.csv`; `MM-IMDB/tables/encoder_lineage_table.csv`; `RAVDESS/results/tables/encoder_lineage_RAVDESS.csv`; `UPMC-Food101/tables/encoder_lineage_table.csv` |
| S6 | Main result. Clean-condition test macro-F1 of the best model in each family and gain gain over the best unimodal model. | `CMU-MOSEI/tables/episode_table_CMU-MOSEI.csv`; `CMU-MOSEI/tables/rope_analysis.csv`; `CMU-MOSI/tables/episode_table_CMU-MOSI.csv`; `CMU-MOSI/tables/rope_analysis.csv`; `CREMA-D/results/tables/episode_table_CREMA-D.csv`; `CREMA-D/results/tables/rope_CREMA-D.csv`; `MM-IMDB/tables/episode_table_MM-IMDb.csv`; `MM-IMDB/tables/rope_analysis.csv`; `RAVDESS/results/tables/episode_table_RAVDESS.csv`; `RAVDESS/results/tables/rope_RAVDESS.csv`; `UPMC-Food101/tables/episode_table_UPMC-Food101.csv`; `UPMC-Food101/tables/rope_analysis.csv` |
| S7 | Main result. Verdicts on the hypotheses of Table , with the observed values. | `CMU-MOSEI/tables/hypothesis_verdicts.csv`; `CMU-MOSI/tables/hypothesis_verdicts.csv`; `CREMA-D/results/tables/hypothesis_verdicts_CREMA-D.csv`; `MM-IMDB/tables/hypothesis_verdicts.csv`; `RAVDESS/results/tables/hypothesis_verdicts_RAVDESS.csv`; `UPMC-Food101/tables/hypothesis_verdicts.csv` |
| S8 | Family comparison by input quality: mean test macro-F1 and share of episodes in which each family is the best option after compute costs. | `CMU-MOSEI/tables/comparison_families_by_regime.csv`; `CMU-MOSI/tables/comparison_families_by_regime.csv`; `CREMA-D/results/tables/episode_table_CREMA-D.csv`; `MM-IMDB/tables/comparison_families_by_regime.csv`; `RAVDESS/results/tables/episode_table_RAVDESS.csv`; `UPMC-Food101/tables/comparison_families_by_regime.csv` |
| S9 | Data cleaning on CREMA-D and RAVDESS. | `CREMA-D/results/tables/cleaning_log_CREMA-D.csv`; `RAVDESS/results/tables/cleaning_log_RAVDESS.csv` |
| S10 | CREMA-D: clean-condition test performance over five actor-disjoint splits. | `CREMA-D/results/tables/headline_clean_CREMA-D.csv`; `CREMA-D/results/tables/rope_CREMA-D.csv` |
| S11 | RAVDESS: clean-condition test performance over five actor-disjoint splits. | `RAVDESS/results/tables/headline_clean_RAVDESS.csv`; `RAVDESS/results/tables/rope_RAVDESS.csv` |
| S12 | Actor-independent five-fold cross-validation on CREMA-D and RAVDESS. | `CREMA-D/results/tables/cv5_summary_CREMA-D.csv`; `RAVDESS/results/tables/cv5_summary_RAVDESS.csv` |
| S13 | Audio encoder and layer pooling on CREMA-D and RAVDESS (macro-F1 of an audio-only classifier). | `CREMA-D/results/tables/ablation_audio_enc_pool_CREMA-D.csv`; `RAVDESS/results/tables/ablation_audio_enc_pool_RAVDESS.csv` |
| S14 | Video encoder and temporal pooling on CREMA-D and RAVDESS (macro-F1 of a video-only classifier). | `CREMA-D/results/tables/ablation_video_enc_pool_CREMA-D.csv`; `RAVDESS/results/tables/ablation_video_enc_pool_RAVDESS.csv` |
| S15 | Published accuracies on CREMA-D and RAVDESS next to the cross-validated results of this study (WAR, %). | `CREMA-D/results/tables/literature_comparison_CREMA-D.csv`; `RAVDESS/results/tables/literature_comparison_RAVDESS.csv` |
| S16 | CMU-MOSI: clean-condition test performance over five video-disjoint splits. | `CMU-MOSI/tables/comparison_methods_clean.csv`; `CMU-MOSI/tables/headline_clean_all_metrics.csv`; `CMU-MOSI/tables/rope_analysis.csv` |
| S17 | CMU-MOSEI: clean-condition test performance over five video-disjoint splits. | `CMU-MOSEI/tables/comparison_methods_clean.csv`; `CMU-MOSEI/tables/headline_clean_all_metrics.csv`; `CMU-MOSEI/tables/rope_analysis.csv` |
| S18 | Standard train/validation/test splits of CMU-MOSI and CMU-MOSEI (five seeds). | `CMU-MOSEI/tables/test1_summary.csv`; `CMU-MOSI/tables/test1_summary.csv` |
| S19 | Video-independent ten-fold cross-validation on CMU-MOSI and CMU-MOSEI. | `CMU-MOSEI/tables/cv10_summary.csv`; `CMU-MOSI/tables/cv10_summary.csv` |
| S20 | Linear probes on single feature blocks and views of CMU-MOSI and CMU-MOSEI. | `CMU-MOSEI/tables/block_probe.csv`; `CMU-MOSI/tables/block_probe.csv` |
| S21 | Acoustic, lexical and visual views of CMU-MOSI and CMU-MOSEI, each trained with the same classifier head (clean condition, five seeds). | `CMU-MOSEI/tables/three_view_decomposition.csv`; `CMU-MOSI/tables/three_view_decomposition.csv` |
| S22 | Oracle complementarity in the clean condition: how much of the available headroom each method converts. | `CMU-MOSEI/tables/oracle_complementarity.csv`; `CMU-MOSI/tables/oracle_complementarity.csv` |
| S23 | Frozen versus fine-tuned encoders on the standard splits of CMU-MOSI and CMU-MOSEI. | `CMU-MOSEI/tables/frozen_vs_finetuned.csv`; `CMU-MOSI/tables/frozen_vs_finetuned.csv` |
| S24 | Fine-tuned encoder components and GPU cost on CMU-MOSI and CMU-MOSEI. | `CMU-MOSEI/tables/finetuned_components.csv`; `CMU-MOSEI/tables/frozen_vs_finetuned_cost.csv`; `CMU-MOSI/tables/finetuned_components.csv`; `CMU-MOSI/tables/frozen_vs_finetuned_cost.csv` |
| S25 | Sentiment regression on the continuous score, evaluated with the metrics used in the literature. | `CMU-MOSEI/tables/literature_protocol_regression_metrics_random_seeds.csv`; `CMU-MOSEI/tables/literature_protocol_regression_metrics_standard_folds.csv`; `CMU-MOSI/tables/literature_protocol_regression_metrics.csv` |
| S26 | CMU-MOSEI: published results next to the frozen-encoder results of this study (%, except MAE). | `CMU-MOSEI/tables/sota_comparison_CMU-MOSEI.csv` |
| S27 | Accuracy and compute cost on CMU-MOSI and CMU-MOSEI (clean condition). | `CMU-MOSEI/tables/efficiency_tradeoff.csv`; `CMU-MOSI/tables/efficiency_tradeoff.csv` |
| S28 | Gain predictor trained on the random-split episodes and tested on the standard splits of CMU-MOSI and CMU-MOSEI. | `CMU-MOSEI/tables/test2_decisions.csv`; `CMU-MOSEI/tables/test2_gain_forecast.csv`; `CMU-MOSI/tables/test2_decisions.csv`; `CMU-MOSI/tables/test2_gain_forecast.csv` |
| S29 | MM-IMDb: complete test metrics on the official split (clean condition, mean over five seeds). | `MM-IMDB/tables/benchmark_full_metrics_clean.csv` |
| S30 | UPMC-Food101: complete test metrics on the official test files (clean condition, mean over two seeds). | `UPMC-Food101/tables/benchmark_full_metrics_clean.csv` |
| S31 | Clean-condition gain in macro-F1 over the best unimodal model on MM-IMDb and UPMC-Food101. | `MM-IMDB/tables/comparison_methods_clean.csv`; `MM-IMDB/tables/rope_analysis.csv`; `UPMC-Food101/tables/comparison_methods_clean.csv`; `UPMC-Food101/tables/rope_analysis.csv` |
| S32 | MM-IMDb: candidate final systems ranked by validation macro-F1. | `MM-IMDB/tables/candidate_systems_validation_selected.csv` |
| S33 | UPMC-Food101: candidate final systems ranked by validation macro-F1. | `UPMC-Food101/tables/candidate_systems_validation_selected.csv` |
| S34 | Encoder selection by linear probes on MM-IMDb and UPMC-Food101. | `MM-IMDB/tables/encoder_probe_selection.csv`; `UPMC-Food101/tables/encoder_probe_selection.csv` |
| S35 | Effect of the encoder choice: lower-contamination pair (RoBERTa-base and ViT-B/16) versus the selected encoders, same protocol. | `MM-IMDB/tables/encoder_upgrade_v1_vs_v2.csv`; `UPMC-Food101/tables/encoder_upgrade_v1_vs_v2.csv` |
| S36 | MM-IMDb: frozen versus fine-tuned encoders. | `MM-IMDB/tables/finetune_end_to_end.csv`; `MM-IMDB/tables/frozen_vs_finetuned.csv` |
| S37 | Training-free reference: zero-shot CLIP ViT-L/14. | `MM-IMDB/tables/zero_shot_clip.csv`; `UPMC-Food101/tables/zero_shot_clip.csv` |
| S38 | Accuracy and compute cost on MM-IMDb and UPMC-Food101 (clean condition). | `MM-IMDB/tables/performance_vs_speed.csv`; `UPMC-Food101/tables/performance_vs_speed.csv` |
| S39 | Class structure of the frozen embeddings on the test splits. | `MM-IMDB/tables/embedding_clustering.csv`; `UPMC-Food101/tables/embedding_clustering.csv` |
| S40 | MM-IMDb: test F1 per genre in the clean condition, sorted by prevalence. | `MM-IMDB/tables/per_genre_f1_clean.csv` |
| S41 | UPMC-Food101: test F1 for all 101 classes in the clean condition. | `UPMC-Food101/tables/per_class_f1_clean.csv` |
| S42 | UPMC-Food101: most frequent confusions of the GMU model. | `UPMC-Food101/tables/most_confused_pairs.csv` |
| S43 | MM-IMDb: published results on the official split next to the results of this study (%). | `MM-IMDB/tables/sota_comparison.csv` |
| S44 | UPMC-Food101: published results next to the results of this study (%). | `UPMC-Food101/tables/sota_comparison.csv` |
| S45 | Mean gain gain in macro-F1 and ROPE verdict by input quality: audio-video corpora. | `CMU-MOSEI/tables/rope_analysis.csv`; `CMU-MOSI/tables/rope_analysis.csv`; `CREMA-D/results/tables/rope_CREMA-D.csv`; `RAVDESS/results/tables/rope_RAVDESS.csv` |
| S46 | Mean gain gain in macro-F1 and ROPE verdict by input quality: text-image corpora. | `MM-IMDB/tables/rope_analysis.csv`; `UPMC-Food101/tables/rope_analysis.csv` |
| S47 | Gain forecasting on CREMA-D, RAVDESS and CMU-MOSI. | `CMU-MOSI/tables/gain_predictor_metrics_summary.csv`; `CREMA-D/results/tables/gain_predictor_metrics_CREMA-D.csv`; `RAVDESS/results/tables/gain_predictor_metrics_RAVDESS.csv` |
| S48 | Gain forecasting on CMU-MOSEI, MM-IMDb and UPMC-Food101. | `CMU-MOSEI/tables/gain_predictor_metrics_summary.csv`; `MM-IMDB/tables/gain_predictor_metrics_summary.csv`; `UPMC-Food101/tables/gain_predictor_metrics_summary.csv` |
| S49 | Relative change in the mean absolute error of the gain forecast when features are added to S0 (%, negative is better). | `CMU-MOSEI/tables/significance_vs_S0.csv`; `CMU-MOSI/tables/significance_vs_S0.csv`; `CREMA-D/results/tables/significance_vs_S0_CREMA-D.csv`; `MM-IMDB/tables/significance_vs_S0.csv`; `RAVDESS/results/tables/significance_vs_S0_RAVDESS.csv`; `UPMC-Food101/tables/significance_vs_S0.csv` |
| S50 | Selection of the combination method under LOCO: top-1 accuracy and regret (macro-F1 points). | `CMU-MOSEI/tables/method_selection.csv`; `CMU-MOSI/tables/method_selection.csv`; `CREMA-D/results/tables/method_selection_CREMA-D.csv`; `MM-IMDB/tables/method_selection.csv`; `RAVDESS/results/tables/method_selection_RAVDESS.csv`; `UPMC-Food101/tables/method_selection.csv` |
| S51 | Selection of the combination method under LOSO: top-1 accuracy and regret (macro-F1 points). | `CMU-MOSEI/tables/method_selection.csv`; `CMU-MOSI/tables/method_selection.csv`; `CREMA-D/results/tables/method_selection_CREMA-D.csv`; `MM-IMDB/tables/method_selection.csv`; `RAVDESS/results/tables/method_selection_RAVDESS.csv`; `UPMC-Food101/tables/method_selection.csv` |
| S52 | Main result. Decision among fusion, ensemble and unimodal under LOCO: regret (macro-F1 points) and agreement with the best family. | `CMU-MOSEI/tables/decision_quality.csv`; `CMU-MOSI/tables/decision_quality.csv`; `CREMA-D/results/tables/decision_quality_CREMA-D.csv`; `MM-IMDB/tables/decision_quality.csv`; `RAVDESS/results/tables/decision_quality_RAVDESS.csv`; `UPMC-Food101/tables/decision_quality.csv` |
| S53 | Decision among fusion, ensemble and unimodal under LOSO: regret (macro-F1 points) and agreement with the best family. | `CMU-MOSEI/tables/decision_quality.csv`; `CMU-MOSI/tables/decision_quality.csv`; `CREMA-D/results/tables/decision_quality_CREMA-D.csv`; `MM-IMDB/tables/decision_quality.csv`; `RAVDESS/results/tables/decision_quality_RAVDESS.csv`; `UPMC-Food101/tables/decision_quality.csv` |
| S54 | External audio-video corpora used for the unseen-dataset tests: clean-condition performance. | `CMU-MOSEI/tables/headline_clean_CH-SIMS.csv`; `CMU-MOSI/tables/headline_clean_CREMA-D.csv` |
| S55 | Image-text corpora of the two leave-one-dataset-out analyses: clean-condition macro-F1 and diagnostics. | `MM-IMDB/tables/datasets_clean_summary.csv`; `UPMC-Food101/tables/datasets_clean_summary.csv` |
| S56 | Gain forecasting on an unseen audio-video dataset. | `CMU-MOSEI/tables/lodo_metrics_summary.csv`; `CMU-MOSI/tables/lodo_metrics_summary.csv` |
| S57 | Unseen audio-video datasets: relative change in the mean absolute error when features are added to S0 (%, negative is better). | `CMU-MOSEI/tables/lodo_significance_vs_S0.csv`; `CMU-MOSI/tables/lodo_significance_vs_S0.csv` |
| S58 | Decisions on an unseen audio-video dataset. | `CMU-MOSEI/tables/lodo_decisions.csv`; `CMU-MOSI/tables/lodo_decisions.csv` |
| S59 | Selection of the combination method on an unseen audio-video dataset: top-1 accuracy and regret (macro-F1 points). | `CMU-MOSEI/tables/lodo_method_selection.csv`; `CMU-MOSI/tables/lodo_method_selection.csv` |
| S60 | Gain forecasting under leave-one-dataset-out for the two image-text analyses (four corpora each). | `MM-IMDB/tables/lodo_gain_prediction_summary.csv`; `UPMC-Food101/tables/lodo_gain_prediction_summary.csv` |
| S61 | Image-text leave-one-dataset-out results for each held-out corpus. | `MM-IMDB/tables/lodo_per_heldout_dataset.csv`; `UPMC-Food101/tables/lodo_per_heldout_dataset.csv` |
| S62 | Decisions under leave-one-dataset-out for the two image-text analyses. | `MM-IMDB/tables/lodo_decision_quality.csv`; `UPMC-Food101/tables/lodo_decision_quality.csv` |
| S63 | Cross-dataset transfer of trained classification heads without retraining. | `MM-IMDB/tables/transfer_mmimdb_to_tmdb.csv`; `UPMC-Food101/tables/transfer_upmc_to_eth_food101.csv` |
| S64 | Diagnostic regimes: k-means clusters of episodes described by the 31 validation diagnostics. | `CMU-MOSEI/tables/diagnostic_clusters_CMU-MOSEI.csv`; `CMU-MOSEI/tables/diagnostic_clusters_cross_dataset.csv`; `CMU-MOSI/tables/diagnostic_clusters_CMU-MOSI.csv`; `CMU-MOSI/tables/diagnostic_clusters_cross_dataset.csv`; `MM-IMDB/tables/regime_map_clusters.csv`; `UPMC-Food101/tables/regime_map_clusters.csv` |
| S65 | Source files of the result tables. | `(this table is an index)` |

## 9. Source of each figure

| No. | Repository files |
|---|---|
| S1 | `family_comparison_mosi.png` from `CMU-MOSI/figures/fig16_fuse_vs_ensemble_vs_unimodal.png`; `family_comparison_mosei.png` from `CMU-MOSEI/figures/fig16_fuse_vs_ensemble_vs_unimodal.png` |
| S2 | `family_comparison_mmimdb.png` from `MM-IMDB/figures/fig16_fuse_vs_ensemble_vs_unimodal.png`; `family_comparison_upmc.png` from `UPMC-Food101/figures/fig16_fuse_vs_ensemble_vs_unimodal.png` |
| S3 | `confusion_cremad.png` from `CREMA-D/results/figures/fig03_confusion_CREMA-D.png`; `confusion_ravdess.png` from `RAVDESS/results/figures/fig03_confusion_RAVDESS.png` |
| S4 | `forecast_standard_split_mosi.png` from `CMU-MOSI/figures/fig19_test2_forecast_and_decisions.png`; `forecast_standard_split_mosei.png` from `CMU-MOSEI/figures/fig19_test2_forecast_and_decisions.png` |
| S5 | `tsne_mmimdb.png` from `MM-IMDB/figures/fig21_tsne_embeddings.png`; `tsne_upmc.png` from `UPMC-Food101/figures/fig21_tsne_embeddings.png` |
| S6 | `gain_boxplot_cremad.png` from `CREMA-D/results/figures/fig04_delta_boxplot_CREMA-D.png`; `gain_boxplot_ravdess.png` from `RAVDESS/results/figures/fig04_delta_boxplot_RAVDESS.png`; `gain_boxplot_mosi.png` from `CMU-MOSI/figures/fig04_delta_boxplot.png`; `gain_boxplot_mosei.png` from `CMU-MOSEI/figures/fig04_delta_boxplot.png`; `gain_boxplot_mmimdb.png` from `MM-IMDB/figures/fig04_delta_boxplot.png`; `gain_boxplot_upmc.png` from `UPMC-Food101/figures/fig04_delta_boxplot.png` |
| S7 | `gain_heatmap_mosi.png` from `CMU-MOSI/figures/fig05_delta_heatmaps.png`; `gain_heatmap_mosei.png` from `CMU-MOSEI/figures/fig05_delta_heatmaps.png` |
| S8 | `gain_heatmap_mmimdb.png` from `MM-IMDB/figures/fig05_delta_heatmaps.png`; `gain_heatmap_upmc.png` from `UPMC-Food101/figures/fig05_delta_heatmaps.png` |
| S9 | `rope_clean_mosi.png` from `CMU-MOSI/figures/fig17_rope_clean.png`; `rope_clean_mosei.png` from `CMU-MOSEI/figures/fig17_rope_clean.png`; `rope_clean_mmimdb.png` from `MM-IMDB/figures/fig17_rope_clean.png`; `rope_clean_upmc.png` from `UPMC-Food101/figures/fig17_rope_clean.png` |
| S10 | `reliability_mosi.png` from `CMU-MOSI/figures/fig07_reliability.png`; `reliability_mosei.png` from `CMU-MOSEI/figures/fig07_reliability.png`; `reliability_mmimdb.png` from `MM-IMDB/figures/fig07_reliability.png`; `reliability_upmc.png` from `UPMC-Food101/figures/fig07_reliability.png` |
| S11 | `diagnostic_correlation_mosi.png` from `CMU-MOSI/figures/fig08_diagnostic_correlations.png`; `diagnostic_correlation_mosei.png` from `CMU-MOSEI/figures/fig08_diagnostic_correlations.png`; `diagnostic_correlation_mmimdb.png` from `MM-IMDB/figures/fig08_diagnostic_correlations.png`; `diagnostic_correlation_upmc.png` from `UPMC-Food101/figures/fig08_diagnostic_correlations.png` |
| S12 | `feature_importance_mosi.png` from `CMU-MOSI/figures/fig12_feature_importance.png`; `feature_importance_mosei.png` from `CMU-MOSEI/figures/fig12_feature_importance.png`; `feature_importance_mmimdb.png` from `MM-IMDB/figures/fig12_feature_importance.png`; `feature_importance_upmc.png` from `UPMC-Food101/figures/fig12_feature_importance.png` |
| S13 | `diagnostic_stability_mosi.png` from `CMU-MOSI/figures/fig15_diagnostic_stability.png`; `diagnostic_stability_mosei.png` from `CMU-MOSEI/figures/fig15_diagnostic_stability.png`; `diagnostic_stability_mmimdb.png` from `MM-IMDB/figures/fig15_diagnostic_stability.png`; `diagnostic_stability_upmc.png` from `UPMC-Food101/figures/fig15_diagnostic_stability.png` |
| S14 | `lodo_forecast_mosi_cremad.png` from `CMU-MOSI/figures/fig25_lodo_forecast_and_decisions.png`; `lodo_forecast_mosei_chsims.png` from `CMU-MOSEI/figures/fig25_lodo_forecast_and_decisions.png`; `lodo_mmimdb.png` from `MM-IMDB/figures/fig25_lodo.png`; `lodo_upmc.png` from `UPMC-Food101/figures/fig25_lodo.png` |
| S15 | `regime_map_mosi_cremad.png` from `CMU-MOSI/figures/fig26_cross_dataset_regime_map.png`; `regime_map_mosei_chsims.png` from `CMU-MOSEI/figures/fig26_cross_dataset_regime_map.png`; `regime_map_mmimdb.png` from `MM-IMDB/figures/fig26_regime_map.png`; `regime_map_upmc.png` from `UPMC-Food101/figures/fig26_regime_map.png` |

In Fig. S14, panels (c) and (d) are cropped to the predicted-versus-actual plot. All other figures are unchanged copies.
