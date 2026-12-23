"""Leave-one-dataset-out forecasts on six and ten datasets, ridge and five forest seeds. Writes lodo_long.csv (one row per
pool, rule, seed and held-out dataset). Runtime: a few minutes on two cores."""
from common import *
from multiprocessing import Pool
POOLS = {"6": MAIN, "10": MAIN + EXTRA}
def setup(pool):
    names = POOLS[pool]; data = pd.concat([load(d) for d in names], ignore_index=True)
    return names, data, data.D.values, data[["delta_" + m for m in SHARED]].values
def predict(job):
    pool, model, fs, seed = job; names, data, g, Y = setup(pool); P = np.zeros(Y.shape)
    for h in names:
        t = g == h
        for j in range(len(SHARED)):
            P[t, j] = Y[~t, j].mean() if model == "mean" else make(model, seed).fit(data.loc[~t, FEATURES[fs]].values, Y[~t, j]).predict(data.loc[t, FEATURES[fs]].values)
    return job, P
if __name__ == "__main__":
    jobs = [(p, m, s, k) for p in POOLS for m, s in [("mean", "")] + [(a, b) for a in ("ridge", "rf") for b in FEATURES] for k in (range(5) if m == "rf" else [0])]
    with Pool(2) as w: preds = dict(w.map(predict, jobs, chunksize=1))
    rows = []
    for pool in POOLS:
        names, data, g, Y = setup(pool); F = options(data); c = np.r_[0, [cost(m) for m in SHARED]]; FC = F - c; ix = np.arange(len(F))
        util = np.column_stack([FC[:, 0], FC[:, 1:4].max(1), FC[:, 4:].max(1)]).argmax(1); fam = np.array([0, 1, 1, 1, 2, 2])
        def add(kind, model, fs, seed, ch, P=None):
            for h in names:
                t = g == h
                r = dict(pool=pool, kind=kind, model=model, set=fs, seed=seed, heldout=h, n=int(t.sum()), regret=100 * (F.max(1) - F[ix, ch])[t].mean(),
                         cost_regret=100 * (FC.max(1) - FC[ix, ch])[t].mean(), family=100 * (fam[ch] == util)[t].mean(), share_uni=100 * (ch == 0)[t].mean())
                if P is not None:
                    r.update(mae=100 * np.abs(Y - P)[t].mean(), sign=100 * ((P > ROPE) == (Y > ROPE))[t].mean(), top1=100 * (P.argmax(1) == Y.argmax(1))[t].mean(),
                             rho=np.nan if model == "mean" else np.nanmean([stats.spearmanr(Y[t, j], P[t, j])[0] for j in range(len(SHARED))]),
                             pred_mean=100 * P[t].mean(), obs_mean=100 * Y[t].mean())
                rows.append(r)
        for j, m in enumerate(["uni"] + SHARED): add("constant", m, "", 0, np.full(len(F), j))
        add("constant", "gap", "", 0, np.where(data.acc_gap < .05, 1 + SHARED.index("concat_mlp"), 0))
        ch = np.zeros(len(F), int)
        for h in names: ch[g == h] = FC[g != h].mean(0).argmax()
        add("constant", "best", "", 0, ch)
        for (p, model, fs, seed), P in preds.items():
            if p == pool: add("forecast", model, fs, seed, choose(P), P)
    pd.DataFrame(rows).to_csv(OUT / "lodo_long.csv", index=False)
