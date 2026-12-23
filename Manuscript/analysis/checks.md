| Check | Recomputed value | Text in main.tex | Result |
|---|---|---|---|
| best clean gains, four datasets | `[7.91, 5.68, 5.61, 9.63]` | by 7.9, 5.7, 5.6 and 9.6 points | ok |
| best clean gains, sentiment | `[0.38, 0.29]` | the best gains were 0.4 and 0.3 points | ok |
| largest deficit of the best ensemble | `-1.1` | was never more than 1.1 points behind | ok |
| settings with ensemble ahead or within 0.1 | `11` | in 11 cases | ok |
| external gains | `(2.22, 6.37)` | by 2.2 to 6.4 points | ok |
| weighted logits: settings with positive mean | `14` | positive mean gain in all 14 settings | ok |
| weighted logits: share of episodes losing > 1 point | `3.0` | lost more than one point in 3\% of the episodes | ok |
| weighted logits: worst episode | `-5.07` | never lost more than 5.1 points | ok |
| logit averaging: worst episode | `-21.71` | lost up to 21.7 points | ok |
| concat-MLP, cross-attention: share | `(26.5, 23.0)` | in 27\% and 23\% of the episodes | ok |
| concat-MLP, cross-attention: negative means | `(5, 3)` | negative mean gain in five and three settings | ok |
| gap against gain, MOSI and MM-IMDb | `(-0.378, -0.958)` | from $\rho=-0.38$ on CMU-MOSI to $-0.96$ on MM-IMDb | ok |
| converted headroom | `{'CREMA-D': 0.643, 'RAVDESS': 0.556, 'MOSI': 0.069, 'MOSEI': 0.038, 'Food101': 0.86}` | converted 0.64 of the validation headroom into test gain on CREMA-D, 0.56 on RAVDESS and 0.86 on UPMC-Food101 | ok |
| H below H_ind on every dataset | `[True, True, True, True, True, True]` | The headroom was below its independence reference on every dataset | ok |
| validation-best branch is test-best | `0.9375` | at least 93\% of the episodes of every dataset | ok |
| ten datasets: RF-S0, mean gain, RF-S3 | `(3.985, 3.886, 2.884)` | RF-S0 had an MAE of 3.98 points against 3.89 for the mean gain. RF-S3 reached 2.88 points | ok |
| ten datasets: S3 better, exact p | `(10, 0.001953125)` | on \emph{all ten} held-out datasets, in each of the five forest seeds ($p=0.002$ | ok |
| ten datasets: S3 better in every seed | `[10, 10, 10, 10, 10]` | in each of the five forest seeds | ok |
| ten datasets: S3 against mean gain | `(9, 0.0254)` | better than the mean gain on nine datasets ($p=0.025$ | ok |
| ten datasets: S2 against S0 | `(9, 0.0039)` | better than S0 on nine datasets ($p=0.004$) | ok |
| ten datasets: S3 against S2 | `(-0.169, 0.086)` | small ($-0.17$ points, $p=0.09$) | ok |
| seven independent test cases | `(7, 0.015625)` | seven improvements out of seven ($p=0.016$) | ok |
| six datasets: RF-S0, RF-S3, p | `(3.848, 2.751, 4, 0.156)` | from 3.85 to 2.75 points | ok |
| regret of weighted logits, pool 6 | `0.958` | 0.96 points on six | ok |
| regret of weighted logits, pool 10 | `0.864` | 0.86 on ten datasets | ok |
| regret of RF-S3 | `(1.112, 1.177)` | against 1.11 and 1.18 for RF-S3 | ok |
| regret without RAVDESS | `(0.75, 0.68)` | Without RAVDESS the values are 0.75 and 0.68 | ok |
| lowest regret on ten datasets | `(0.8640987228170534, "('constant', 'best', '')")` | had the lowest mean regret of all rules | ok |
| Food101 classes improved, mean | `(101, 7.05)` | on all 101 classes, by 7.0 points | ok |
| MM-IMDb genres improved, poster better | `(23, 6)` | on all 23 genres (Fig.~\ref{fig:classes}a), including the six genres | ok |
| confirmation C1 | `(7.585, 3.232, 4)` | mean MAE of 3.23 points against 7.58 with S0 and was better on all four datasets | ok |
| confirmation C1 per seed | `[4, 4, 4, 4, 4]` | in each of the five forest seeds, so C1 is met | ok |
| confirmation C2 | `(3.57, 3, 2.4, 4.11)` | 3.23 against 3.57 points on average, but on IEMOCAP the constant was closer (2.40 against 4.11) | ok |
| confirmation C3 | `{'always weighted_logits': 1.595, 'rf-S3': 2.008, 'always uni': 2.666}` | 1.59 points against 2.01 for the RF-S3 rule and 2.67 for staying unimodal | ok |
| confirmation: weighted logits lowest of all rules | `1.595` | had the lowest mean regret of all fixed policies and forecast rules | ok |
| confirmation C4 | `{'IEMOCAP': 2.41, 'MELD': 2.12, 'MUStARD': 2.53, 'SEMAINE': 1.06}` | by 1.1 to 2.5 points. The policy is not free of risk | ok |
| confirmation: weighted logits downside | `(9.4, -7.52, {'IEMOCAP': 0, 'MELD': 7, 'MUStARD': 15, 'SEMAINE': 8})` | in 9\% of the episodes, and up to 7.5 points | ok |
| confirmation: predicted and observed gains | `{'rf-S0': {'pred': [9.3, 10.69, 4.57, 2.89], 'obs': [1.39, -0.52, -1.68, -1.09]}, 'rf-S3': {'pred': [3.93, 1.55, -0.82, 0.27], 'obs': [1.39, -0.52, -1.68, -1.09]}}` | 9.3 and 10.7 points on IEMOCAP and MELD, where 1.4 and $-0.5$ were observed | ok |
| confirmation: ridge S3 | `5.938` | an MAE of 5.94 for S3 | ok |
| confirmation: episodes | `304` | gives 304 episodes | ok |
| synergy rule | `(['MOSI', 'MOSEI', 'MUStARD', 'SEMAINE'], 0.91, 14, [0.6, 2.2, 2.2, 2.6, 3.0, 4.1, 4.4, 5.1, 5.3, 5.6, 5.7, 6.4, 7.9, 9.6])` | 13 gained between 2.2 and 9.6 points | ok |
| confirmation C5 | `{'mean': {'MUStARD': 4.75, 'SEMAINE': 4.37, 'IEMOCAP': 2.2}, 'rf-S0': {'MUStARD': 5.98, 'SEMAINE': 6.51, 'IEMOCAP': 6.57}, 'rf-S3': {'MUStARD': 3.29, 'SEMAINE': 2.73, 'IEMOCAP': 4.58}}` | 3.53 against 6.35 points | ok |
| cross-references without a label | `[]` | none | ok |
| tables or figures never cited in the text | `[]` | none | ok |
| figure files missing | `[]` | none | ok |
| figure files unused | `[]` | none | ok |
