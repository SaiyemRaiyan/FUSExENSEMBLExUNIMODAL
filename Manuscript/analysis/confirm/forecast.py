"""Scores the frozen forecaster on the confirmation datasets. Usage: python forecast.py <experiment repository> <folder with part_*.csv>
Writes episodes_new.csv, confirm_results.csv and confirm_summary.txt next to this script. Criteria: PROTOCOL.md."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent)); PARTS = Path(sys.argv[2])
from common import *
NEW = ["MUStARD", "SEMAINE", "IEMOCAP", "MELD"]
files = sorted(PARTS.glob("part_*.csv")) if PARTS.is_dir() else [PARTS]
E = pd.concat([pd.read_csv(f) for f in files], ignore_index=True); E.to_csv(HERE / "episodes_new.csv", index=False)
T = pd.concat([load(d) for d in MAIN + EXTRA], ignore_index=True); D = ["delta_" + m for m in SHARED]; Yt, Y = T[D].values, E[D].values; g = E.dataset.values
F = options(E); FC = F - np.r_[0, [cost(m) for m in SHARED]]; ix = np.arange(len(E)); out = open(HERE / "confirm_summary.txt", "w")
def say(*a): print(*a); print(*a, file=out)
rows = []
def add(rule, seed, ch, P=None):
    for d in NEW:
        t = g == d; r = dict(rule=rule, seed=seed, dataset=d, regret=100 * (F.max(1) - F[ix, ch])[t].mean(), net=100 * (FC.max(1) - FC[ix, ch])[t].mean())
        if P is not None: r.update(mae=100 * np.abs(Y - P)[t].mean(), bias=100 * (P - Y)[t].mean(), sign=100 * ((P > ROPE) == (Y > ROPE))[t].mean(), pred=100 * P[t].mean(), obs=100 * Y[t].mean(),
            rho=np.nan if rule == "mean" else np.nanmean([stats.spearmanr(Y[t, j], P[t, j])[0] for j in range(5)]))
        rows.append(r)
for j, m in enumerate(["uni"] + SHARED): add("always " + m, 0, np.full(len(E), j))
P = np.tile(Yt.mean(0), (len(E), 1)); add("mean", 0, choose(P), P)
for model in ("rf", "ridge"):
    for s, cols in FEATURES.items():
        for k in range(5 if model == "rf" else 1):
            P = np.column_stack([make(model, k).fit(T[cols].values, Yt[:, j]).predict(E[cols].values) for j in range(5)]); add(f"{model}-{s}", k, choose(P), P)
R = pd.DataFrame(rows); R.to_csv(HERE / "confirm_results.csv", index=False)
M = R.groupby(["rule", "dataset"]).mean(numeric_only=True).drop(columns="seed").unstack("dataset"); pd.set_option("display.width", 250, "display.max_columns", 50, "display.float_format", "{:.2f}".format)
for c in ("mae", "regret", "net", "sign", "rho", "bias", "pred", "obs"):
    t = M[c][NEW].assign(mean=M[c][NEW].mean(axis=1)); say("\n" + c.upper()); say(t.dropna().to_string())
say("\nRF MAE SD over seeds:", R[R.rule.str.startswith("rf")].groupby(["rule", "seed"]).mae.mean().groupby("rule").std().round(3).to_dict())
a, b, c = (M["mae"].loc[r, NEW] for r in ("rf-S3", "rf-S0", "mean"))
say(f"\nC1 RF-S3 {a.mean():.3f} vs RF-S0 {b.mean():.3f}; better on {(a < b).sum()}/4 -> {'met' if a.mean() < b.mean() and (a < b).sum() >= 3 else 'NOT met'}; exact p {signflip(a - b):.3f}")
say(f"C2 RF-S3 {a.mean():.3f} vs mean gain {c.mean():.3f}; better on {(a < c).sum()}/4 -> {'met' if a.mean() < c.mean() and (a < c).sum() >= 3 else 'NOT met'}")
w, r = M["regret"].loc["always weighted_logits", NEW], M["regret"].loc["rf-S3", NEW]; say(f"C3 weighted logits {w.mean():.3f} vs RF-S3 rule {r.mean():.3f}; lower or equal on {(w <= r).sum()}/4 -> {'met' if w.mean() <= r.mean() else 'NOT met'}")
cl = clean(E); ens, fus = (cl.groupby("dataset")[["test_f1_" + m for m in ms]].mean().max(axis=1)[NEW] * 100 for ms in (ENSEMBLES, ["concat_mlp", "cross_attn"]))
say(f"C4 best ensemble minus best fusion network, clean: {(ens - fus).round(2).to_dict()} -> {'met' if (ens - fus >= -1.1).all() else 'NOT met'}")
cols = [c for c in E if c.startswith("test_f1_")] + D; q = cl.groupby("dataset")[cols + ["acc_gap", "pid_syn", "err_q", "oracle_headroom", "n_train", "n_val", "n_test"]].agg(["mean", "std"]).loc[NEW]
say("\nCLEAN\n" + q.T.to_string())
wl = E["test_f1_weighted_logits"] - E.uni_sel_f1; say("\nweighted logits vs selected branch: mean %.2f, min %.2f, loss>1pt %.1f%%" % (100 * wl.mean(), 100 * wl.min(), 100 * (wl < -.01).mean())); say(E.groupby("dataset").size().to_dict())
