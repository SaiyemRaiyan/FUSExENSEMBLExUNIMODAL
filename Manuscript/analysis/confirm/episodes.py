"""Episode grid on the confirmation datasets. Usage: python episodes.py <feature folder> <output folder> <dataset> [seeds]

Splits, preprocessing, heads, ensembles, fusion networks and diagnostics are those of the CMU-MOSEI notebook (binary/multi-class,
same hyper-parameters). Attention fusion is left out because the forecasts use the five shared methods only. A unimodal head
depends on its own branch alone, so it is trained once per seed and noise level, as in the notebooks."""
import sys, random, time
from pathlib import Path
import numpy as np, pandas as pd, torch, torch.nn as nn
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, accuracy_score, roc_auc_score, cohen_kappa_score
from sklearn.model_selection import GroupShuffleSplit
torch.set_num_threads(1)
LR, WD, BATCH, MAX_EPOCHS, PATIENCE, HIDDEN, PCA_DIM = 1e-3, 1e-4, 32, 30, 5, 128, 128
NOISE, TEST_FRAC, VAL_FRAC = (0.0, 1.0, 2.0, 4.0), 0.20, 0.20

softmax = lambda z: (lambda e: e / e.sum(1, keepdims=True))(np.exp(z - z.max(1, keepdims=True)))
def macro_f1(y, p, C): return float(f1_score(y, p, labels=list(range(C)), average="macro", zero_division=0))

# ---- splits ---------------------------------------------------------------------------------------------------------------
def make_split(name, y, groups, split, seed):
    idx = np.arange(len(y))
    if name == "IEMOCAP":      # speaker-disjoint: session 5 is the test set, session (seed mod 4) + 1 the validation set
        ses = np.array([g[:5] for g in groups]); va = ses == f"Ses0{seed % 4 + 1}"; te = ses == "Ses05"
        return idx[~va & ~te], idx[va], idx[te]
    if (split == "test").any():   # published test dialogues; validation dialogues drawn from the training part
        trv, te = idx[split != "test"], idx[split == "test"]; frac = VAL_FRAC
    else:
        trv, te = next(GroupShuffleSplit(n_splits=1, test_size=TEST_FRAC, random_state=seed).split(idx, groups=groups)); frac = VAL_FRAC / (1 - TEST_FRAC)
    tr, va = next(GroupShuffleSplit(n_splits=1, test_size=frac, random_state=seed + 1000).split(trv, groups=groups[trv]))
    return trv[tr], trv[va], te
def prep(blocks, tr, sigma, rng):
    parts = []
    for X in blocks:
        mu, sd = X[tr].mean(0), X[tr].std(0) + 1e-6; Z = np.clip((X - mu) / sd, -5, 5); k = min(PCA_DIM, len(tr) - 1, Z.shape[1])
        if 2 <= k < Z.shape[1]:
            pca = PCA(n_components=k, whiten=True, svd_solver="randomized", random_state=0).fit(Z[tr]); ev = pca.explained_variance_
            Z = np.clip(pca.transform(Z)[:, ev > max(ev[0] * 1e-4, 1e-10)], -5, 5)
        parts.append(Z)
    Z = np.hstack(parts)
    return (Z + sigma * rng.standard_normal(Z.shape) if sigma > 0 else Z).astype(np.float32)

# ---- heads and training (CMU-MOSEI notebook, cell 22) -------------------------------------------------------------------------
class MLP(nn.Module):
    def __init__(s, d, C): super().__init__(); s.net = nn.Sequential(nn.Linear(d, HIDDEN), nn.ReLU(), nn.Dropout(0.3), nn.Linear(HIDDEN, C))
    def forward(s, *x): return s.net(torch.cat(x, -1) if len(x) > 1 else x[0])
class CrossAttn(nn.Module):
    def __init__(s, da, dv, C, d=64, t=4, h=4):
        super().__init__(); s.t, s.d = t, d; s.pa, s.pv = nn.Linear(da, t * d), nn.Linear(dv, t * d)
        s.a2v = nn.MultiheadAttention(d, h, dropout=0.1, batch_first=True); s.v2a = nn.MultiheadAttention(d, h, dropout=0.1, batch_first=True)
        s.na, s.nv = nn.LayerNorm(d), nn.LayerNorm(d); s.head = nn.Sequential(nn.Dropout(0.3), nn.Linear(2 * d, C))
    def forward(s, xa, xv):
        a, v = s.pa(xa).view(-1, s.t, s.d), s.pv(xv).view(-1, s.t, s.d); a2, _ = s.a2v(a, v, v); v2, _ = s.v2a(v, a, a)
        return s.head(torch.cat([s.na(a + a2).mean(1), s.nv(v + v2).mean(1)], -1))
def logits(m, xs):
    m.eval()
    with torch.no_grad(): return m(*xs).numpy().astype(np.float64)
def fit(kind, Xs, y, tr, va, te, seed, C):
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    dims = [x.shape[1] for x in Xs]; model = CrossAttn(*dims, C) if kind == "xattn" else MLP(sum(dims), C)
    T = lambda i: [torch.as_tensor(x[i]) for x in Xs]; Xtr, Xva, ytr = T(tr), T(va), torch.as_tensor(y[tr])
    n = np.bincount(y[tr], minlength=C).astype(float); cw = n.sum() / (C * np.maximum(n, 1))
    crit = nn.CrossEntropyLoss(weight=torch.tensor(cw, dtype=torch.float32)); opt = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=WD)
    gen = torch.Generator(); gen.manual_seed(int(seed)); best, state, bad = -1.0, None, 0
    for _ in range(MAX_EPOCHS):
        model.train(); perm = torch.randperm(len(ytr), generator=gen)
        for i in range(0, len(ytr), BATCH):
            j = perm[i:i + BATCH]
            if len(j) < 2: continue
            opt.zero_grad(); crit(model(*[x[j] for x in Xtr]), ytr[j]).backward(); opt.step()
        f = macro_f1(y[va], logits(model, Xva).argmax(1), C)
        if f > best + 1e-6: best, bad, state = f, 0, {k: v.detach().clone() for k, v in model.state_dict().items()}
        else:
            bad += 1
            if bad >= PATIENCE: break
    model.load_state_dict(state); return logits(model, Xva), logits(model, T(te))

# ---- diagnostics (CMU-MOSEI notebook, cell 24) --------------------------------------------------------------------------------
def auc(t, s): t = np.asarray(t).astype(int); return 0.5 if t.min() == t.max() else float(roc_auc_score(t, s))
def ece(c, ok, bins=10):
    e = np.linspace(0, 1, bins + 1); return float(sum(m.mean() * abs(ok[m].mean() - c[m].mean()) for m in ((c > e[i]) & (c <= e[i + 1]) for i in range(bins)) if m.any()))
def mi(x, y, nx, ny):
    j = np.zeros((nx, ny)); np.add.at(j, (x, y), 1); j /= j.sum(); q = j.sum(1, keepdims=True) @ j.sum(0, keepdims=True); nz = j > 0
    return float(np.sum(j[nz] * np.log2(j[nz] / q[nz])))
def pid(y, a, v, C):
    n = len(y); py = np.bincount(y, minlength=C) / n
    def spec(x):
        j = np.zeros((C, C)); np.add.at(j, (y, x), 1); j /= n; px, s = j.sum(0), np.zeros(C)
        for yy in range(C):
            for xx in range(C):
                if j[yy, xx] > 0: s[yy] += j[yy, xx] / py[yy] * np.log2(j[yy, xx] / px[xx] / py[yy])
        return s
    Sa, Sv = spec(a), spec(v); red, Ia, Iv = (float(np.sum(py * s)) for s in (np.minimum(Sa, Sv), Sa, Sv)); Iav = mi(y, a * C + v, C, C * C)
    H = float(-np.sum(py[py > 0] * np.log2(py[py > 0]))) or 1.0
    return dict(pid_red=red / H, pid_uniq_a=(Ia - red) / H, pid_uniq_v=(Iv - red) / H, pid_syn=(Iav - Ia - Iv + red) / H)
def diagnostics(y, pa, pv):
    N, C = len(y), pa.shape[1]; ya, yv = pa.argmax(1), pv.argmax(1); ea, ev = ya != y, yv != y; aa, av = 1 - ea.mean(), 1 - ev.mean()
    fa, fv = macro_f1(y, ya, C), macro_f1(y, yv, C); nll = lambda p: float(-np.mean(np.log(np.clip(p[np.arange(N), y], 1e-12, 1))))
    n11, n00, n10, n01 = (np.sum(m) for m in (ea & ev, ~ea & ~ev, ea & ~ev, ~ea & ev)); r, s = (n00 + .5) * (n11 + .5), (n01 + .5) * (n10 + .5)
    ca, cv, one = pa.max(1), pv.max(1), np.eye(C)[y]
    d = dict(acc_a=aa, acc_v=av, f1_a=fa, f1_v=fv, acc_gap=abs(aa - av), f1_gap=abs(fa - fv), acc_max=max(aa, av), acc_min=min(aa, av),
             log_loss_ratio=float(np.log(nll(pa) / nll(pv))), err_phi=0.0 if ea.std() == 0 or ev.std() == 0 else float(np.corrcoef(ea, ev)[0, 1]), err_q=float((r - s) / (r + s)),
             kappa=float(cohen_kappa_score(ya, yv)), disagreement=float(np.mean(ya != yv)), double_fault=float(n11 / N), oracle_headroom=float(np.mean(~(ea & ev)) - max(aa, av)),
             auc_confa_errv=auc(ev, ca), auc_confv_erra=auc(ea, cv), auc_self_a=auc(ea, 1 - ca), auc_self_v=auc(ev, 1 - cv),
             rescue_a2v=float(np.mean(ev & ~ea & (ca > cv))), rescue_v2a=float(np.mean(ea & ~ev & (cv > ca))), ece_a=ece(ca, ~ea), ece_v=ece(cv, ~ev),
             brier_a=float(np.mean(np.sum((pa - one) ** 2, 1))), brier_v=float(np.mean(np.sum((pv - one) ** 2, 1))), overconf_a=float(ca.mean() - aa), overconf_v=float(cv.mean() - av))
    d.update(pid(y, ya, yv, C)); return d

# ---- episodes ------------------------------------------------------------------------------------------------------------------
def best_weight(la, lv, y, C):
    return max(((macro_f1(y, (w * la + (1 - w) * lv).argmax(1), C), -abs(w - 0.5)), -i, w) for i, w in enumerate(np.linspace(0, 1, 21)))[2]
def branches(name, z):
    """SEMAINE: speech (voice plus words) and face, as for CMU-MOSI and CMU-MOSEI. The others: words and voice. The visual vectors of
    IEMOCAP are not used: a probe scores 0.48 on held-out training sessions and 0.24 on the test session, a sign of label-trained features."""
    t = [z["text"][:, :768], z["text"][:, 768:]]
    return ([z["audio"], *t], [z["visual"]]) if name == "SEMAINE" else (t, [z["audio"]])
def run(name, z, seed):
    y, groups = z["y"], z["groups"]; C = int(y.max()) + 1; tr, va, te = make_split(name, y, groups, z["split"], seed); A, V = branches(name, z)
    assert not (set(groups[tr]) & set(groups[va]) or set(groups[tr]) & set(groups[te]) or set(groups[va]) & set(groups[te]))
    s = seed * 10; X, U = {}, {}
    for a in NOISE:
        X["a", a] = prep(A, tr, a, np.random.RandomState(seed * 1000 + 11 + int(a * 10))); X["v", a] = prep(V, tr, a, np.random.RandomState(seed * 1000 + 23 + int(a * 10)))
        U["a", a] = fit("mlp", [X["a", a]], y, tr, va, te, s + 1, C); U["v", a] = fit("mlp", [X["v", a]], y, tr, va, te, s + 2, C)
    for a in NOISE:
        for v in NOISE:
            (la, ta), (lv, tv) = U["a", a], U["v", v]; w = best_weight(la, lv, y[va], C); both = [X["a", a], X["v", v]]
            P = dict(audio=ta, video=tv, logit_avg=(ta + tv) / 2, weighted_logits=w * ta + (1 - w) * tv, concat_mlp=fit("mlp", both, y, tr, va, te, s + 3, C)[1], cross_attn=fit("xattn", both, y, tr, va, te, s + 4, C)[1])
            stk = LogisticRegression(C=1.0, max_iter=2000, class_weight="balanced").fit(np.hstack([la, lv]), y[va])
            P["stacking"] = P["logit_avg"] if len(np.unique(y[va])) < C else stk.decision_function(np.hstack([ta, tv]))
            pred = {m: (p > 0).astype(int) if p.ndim == 1 else p.argmax(1) for m, p in P.items()}; d = diagnostics(y[va], softmax(la), softmax(lv))
            row = dict(dataset=name, seed=seed, a_sig=a, v_sig=v, n_train=len(tr), n_val=len(va), n_test=len(te), w=w, **d)
            for m, p in pred.items(): row["test_f1_" + m] = macro_f1(y[te], p, C); row["test_acc_" + m] = accuracy_score(y[te], p)
            for m in P:
                if m not in ("audio", "video"): row["delta_" + m] = row["test_f1_" + m] - max(row["test_f1_audio"], row["test_f1_video"])
            row["uni_sel_f1"] = row["test_f1_audio"] if d["f1_a"] >= d["f1_v"] else row["test_f1_video"]; yield row
if __name__ == "__main__":
    F, OUT, name = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]; seeds = [int(x) for x in sys.argv[4].split(",")] if len(sys.argv) > 4 else range(4 if name == "IEMOCAP" else 5)
    z = np.load(F / f"{name}.npz"); OUT.mkdir(parents=True, exist_ok=True)
    for seed in seeds:
        t = time.time(); f = OUT / f"part_{name}_{seed}.csv"
        if f.exists(): continue
        pd.DataFrame(run(name, z, seed)).to_csv(f, index=False); print(name, "seed", seed, f"{time.time() - t:.0f} s", flush=True)   # no gain is printed: the protocol is fixed before any is seen
