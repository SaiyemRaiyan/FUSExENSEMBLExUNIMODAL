# Addendum, written while the episode grid was running and before any gain, forecast or score had been looked at

**Word-loss test.** Gaussian noise on features is an artificial degradation. In MUStARD, SEMAINE and IEMOCAP, 20, 40 or 60 % of the words of every
utterance are deleted at random before encoding, in training, validation and test alike; the other branch is clean. The seeds of the main grid are reused
(42 episodes). The forecaster is the same frozen one, which has seen Gaussian noise only. MELD is left out for its encoding time.

- C5. RF-S3 has a lower MAE than RF-S0, averaged over the three datasets, and on at least two of them.
