"""Scores the word-loss test (criterion C5, PROTOCOL_ADDENDUM.md) with the forecaster of forecast.py.
Usage: python score_words.py <experiment repository> <folder with words_*.csv>. Writes words_episodes.csv and words_summary.txt."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); W = Path(sys.argv[2])
from common import *
NEW = ["MUStARD", "SEMAINE", "IEMOCAP"]; out = open(HERE / "words_summary.txt", "w")
def say(*a): print(*a); print(*a, file=out)
E = pd.concat([pd.read_csv(f) for f in sorted(W.glob("words_*_*.csv"))], ignore_index=True); E.to_csv(HERE / "words_episodes.csv", index=False)
T = pd.concat([load(d) for d in MAIN + EXTRA], ignore_index=True); D = ["delta_" + m for m in SHARED]; Yt, Y, g = T[D].values, E[D].values, E.dataset.values
say(E.groupby(["dataset", "word_loss"]).size().to_dict())
res = {"mean": [[100 * np.abs(Y - Yt.mean(0))[g == d].mean() for d in NEW]]}
for s, c in FEATURES.items():
    res["rf-" + s] = []
    for k in range(5):
        P = np.column_stack([make("rf", k).fit(T[c].values, Yt[:, j]).predict(E[c].values) for j in range(5)]); res["rf-" + s].append([100 * np.abs(Y - P)[g == d].mean() for d in NEW])
M = {r: np.mean(v, 0) for r, v in res.items()}
for r, v in M.items(): say(r, dict(zip(NEW, v.round(3))), "mean", round(v.mean(), 3))
a, b = M["rf-S3"], M["rf-S0"]; say(f"C5 RF-S3 {a.mean():.3f} vs RF-S0 {b.mean():.3f}; better on {(a < b).sum()}/3 -> {'met' if a.mean() < b.mean() and (a < b).sum() >= 2 else 'NOT met'}")
pd.DataFrame(M, index=NEW).T.to_csv(HERE / "words_mae.csv")
E["wl"] = 100 * (E.test_f1_weighted_logits - E.uni_sel_f1); say(E.groupby(["dataset", "word_loss"])[["wl", "pid_syn", "acc_gap"]].mean().round(3).to_string()); say("weighted logits: min", E.wl.min().round(2), "loss>1pt %", round(100 * (E.wl < -1).mean(), 1))
