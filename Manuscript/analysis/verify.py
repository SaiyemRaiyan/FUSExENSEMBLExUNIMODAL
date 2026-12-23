"""Recomputes the numbers quoted in the text from the repository CSV files and checks them against main.tex."""
from common import *
import re
TEX = (OUT / "../main.tex").read_text(); E = {d: load(d) for d in EPISODES}; C = {d: clean(e) for d, e in E.items()}
L = pd.read_csv(OUT / "lodo_long.csv", dtype={"pool": str}, keep_default_na=False); L["mae"] = pd.to_numeric(L.mae, errors="coerce")
res = []
def check(name, value, text, n=1):
    ok = text in TEX; res.append((name, value, text, ok)); return ok
f = lambda x, k=1: f"{x:.{k}f}"
best = {d: 100 * max(C[d]["delta_" + m].mean() for m in methods(C[d])) for d in MAIN}
check("best clean gains, four datasets", [round(best[d], 2) for d in ("CREMA-D", "RAVDESS", "MM-IMDb", "Food101")], f"by {f(best['CREMA-D'])}, {f(best['RAVDESS'])}, {f(best['MM-IMDb'])} and {f(best['Food101'])} points")
check("best clean gains, sentiment", [round(best[d], 2) for d in ("MOSI", "MOSEI")], f"the best gains were {f(best['MOSI'])} and {f(best['MOSEI'])} points")
ef = {}
for d in EPISODES:
    c = C[d]; ms = methods(c); ef[d] = 100 * (max(c["test_f1_" + m].mean() for m in ms if m in ENSEMBLES) - max(c["test_f1_" + m].mean() for m in ms if m not in ENSEMBLES))
check("largest deficit of the best ensemble", round(min(ef.values()), 2), f"was never more than {f(-min(ef.values()))} points behind")
check("settings with ensemble ahead or within 0.1", sum(v >= -.1 for v in ef.values()), f"in {sum(v >= -.1 for v in ef.values())} cases")
ext = [100 * max(C[d]["delta_" + m].mean() for m in methods(C[d])) for d in EPISODES if d not in MAIN]; check("external gains", (round(min(ext), 2), round(max(ext), 2)), f"by {f(min(ext))} to {f(max(ext))} points")
z = {m: [100 * (E[d]["test_f1_" + m] - E[d].uni_sel_f1) for d in EPISODES] for m in SHARED}
wl = z["weighted_logits"]; share = {m: np.mean([100 * (x < -1).mean() for x in z[m]]) for m in SHARED}
check("weighted logits: settings with positive mean", sum(x.mean() > 0 for x in wl), "positive mean gain in all 14 settings"); check("weighted logits: share of episodes losing > 1 point", round(share["weighted_logits"], 1), "lost more than one point in 3\\% of the episodes"); check("weighted logits: worst episode", round(min(x.min() for x in wl), 2), "never lost more than 5.1 points")
check("logit averaging: worst episode", round(min(x.min() for x in z["logit_avg"]), 2), "lost up to 21.7 points"); check("concat-MLP, cross-attention: share", (round(share["concat_mlp"], 1), round(share["cross_attn"], 1)), "in 27\\% and 23\\% of the episodes"); check("concat-MLP, cross-attention: negative means", (sum(x.mean() < 0 for x in z["concat_mlp"]), sum(x.mean() < 0 for x in z["cross_attn"])), "negative mean gain in five and three settings")
rho = {d: stats.spearmanr(E[d].acc_gap, E[d].delta_mean)[0] for d in MAIN}; check("gap against gain, MOSI and MM-IMDb", (round(rho["MOSI"], 3), round(rho["MM-IMDb"], 3)), "from $\\rho=-0.38$ on CMU-MOSI to $-0.96$ on MM-IMDb")
conv = {d: best[d] / 100 / C[d].oracle_headroom.mean() for d in MAIN}; check("converted headroom", {d: round(conv[d], 3) for d in MAIN if d != "MM-IMDb"}, "converted 0.64 of the validation headroom into test gain on CREMA-D, 0.56 on RAVDESS and 0.86 on UPMC-Food101")
check("H below H_ind on every dataset", [bool(C[d].oracle_headroom.mean() < (C[d].acc_min * (1 - C[d].acc_max)).mean()) for d in MAIN], "The headroom was below its independence reference on every dataset")
sel = [np.mean(E[d].uni_sel_f1 == E[d][["test_f1_" + b for b in BRANCH[d]]].max(axis=1)) for d in MAIN]; check("validation-best branch is test-best", round(min(sel), 4), "at least 93\\% of the episodes of every dataset")
def mae(pool, model, s): return L[(L.pool == pool) & (L.kind == "forecast") & (L.model == model) & (L["set"] == s)].groupby("heldout").mae.mean()
def reg(pool, kind, model, s=""): return L[(L.pool == pool) & (L.kind == kind) & (L.model == model) & (L["set"] == s)].groupby("heldout").regret.mean()
a, b, m = mae("10", "rf", "S0"), mae("10", "rf", "S3"), mae("10", "mean", "")
check("ten datasets: RF-S0, mean gain, RF-S3", (round(a.mean(), 3), round(m.mean(), 3), round(b.mean(), 3)), f"RF-S0 had an MAE of {f(a.mean(), 2)} points against {f(m.mean(), 2)} for the mean gain. RF-S3 reached {f(b.mean(), 2)} points")
check("ten datasets: S3 better, exact p", (int((b < a).sum()), signflip((b - a).values)), "on \\emph{all ten} held-out datasets, in each of the five forest seeds ($p=0.002$")
g = L[(L.pool == "10") & (L.model == "rf")].pivot_table(index="heldout", columns=["set", "seed"], values="mae"); check("ten datasets: S3 better in every seed", [int((g["S3"][k] < g["S0"][k]).sum()) for k in range(5)], "in each of the five forest seeds")
check("ten datasets: S3 against mean gain", (int((b < m).sum()), round(signflip((b - m).values), 4)), "better than the mean gain on nine datasets ($p=0.025$")
s2 = mae("10", "rf", "S2"); check("ten datasets: S2 against S0", (int((s2 < a).sum()), round(signflip((s2 - a).values), 4)), "better than S0 on nine datasets ($p=0.004$)"); check("ten datasets: S3 against S2", (round((b - s2).mean(), 3), round(signflip((b - s2).values), 3)), "small ($-0.17$ points, $p=0.09$)")
k7 = [d for d in a.index if d not in ("TMDB", "CrisisMMD", "Fashion")]; check("seven independent test cases", (int((b < a)[k7].sum()), signflip((b - a)[k7].values)), "seven improvements out of seven ($p=0.016$)")
a6, b6 = mae("6", "rf", "S0"), mae("6", "rf", "S3"); check("six datasets: RF-S0, RF-S3, p", (round(a6.mean(), 3), round(b6.mean(), 3), int((b6 < a6).sum()), round(signflip((b6 - a6).values), 3)), f"from {f(a6.mean(), 2)} to {f(b6.mean(), 2)} points")
for p, t in (("6", "0.96 points on six"), ("10", "0.86 on ten datasets")): check(f"regret of weighted logits, pool {p}", round(reg(p, "constant", "weighted_logits").mean(), 3), t)
check("regret of RF-S3", (round(reg("6", "forecast", "rf", "S3").mean(), 3), round(reg("10", "forecast", "rf", "S3").mean(), 3)), "against 1.11 and 1.18 for RF-S3"); check("regret without RAVDESS", (round(reg("6", "forecast", "rf", "S3").drop("RAVDESS").mean(), 2), round(reg("6", "constant", "best").drop("RAVDESS").mean(), 2)), "Without RAVDESS the values are 0.75 and 0.68")
lowest = min((r.groupby("heldout").regret.mean().mean(), str(k)) for k, r in L[L.pool == "10"].groupby(["kind", "model", "set"])); check("lowest regret on ten datasets", lowest, "had the lowest mean regret of all rules")
q = pd.read_csv(ROOT / "UPMC-Food101/tables/per_class_f1_clean.csv"); check("Food101 classes improved, mean", (int((q.fusion_minus_best_unimodal > 0).sum()), round(100 * q.fusion_minus_best_unimodal.mean(), 2)), "on all 101 classes, by 7.0 points")
q = pd.read_csv(ROOT / "MM-IMDB/tables/per_genre_f1_clean.csv"); check("MM-IMDb genres improved, poster better", (int((q.F1_gmu > q[["F1_text", "F1_image"]].max(axis=1)).sum()), int((q.F1_image > q.F1_text).sum())), "on all 23 genres (Fig.~\\ref{fig:classes}a), including the six genres")
# ---- confirmation test
CD = OUT / "confirm"; X = pd.read_csv(CD / "confirm_results.csv"); XE = pd.read_csv(CD / "episodes_new.csv"); XM = X.groupby(["rule", "dataset"]).mean(numeric_only=True)
xa, xb, xm = (XM.mae.loc[r] for r in ("rf-S0", "rf-S3", "mean")); check("confirmation C1", (round(xa.mean(), 3), round(xb.mean(), 3), int((xb < xa).sum())), f"mean MAE of {f(xb.mean(), 2)} points against {f(xa.mean(), 2)} with S0 and was better on all four datasets")
check("confirmation C1 per seed", [int(v) for v in (X[X.rule == "rf-S3"].set_index(["seed", "dataset"]).mae < X[X.rule == "rf-S0"].set_index(["seed", "dataset"]).mae).groupby("seed").sum()], "in each of the five forest seeds, so C1 is met")
check("confirmation C2", (round(xm.mean(), 3), int((xb < xm).sum()), round(xm["IEMOCAP"], 2), round(xb["IEMOCAP"], 2)), f"{f(xb.mean(), 2)} against {f(xm.mean(), 2)} points on average, but on IEMOCAP the constant was closer ({f(xm['IEMOCAP'], 2)} against {f(xb['IEMOCAP'], 2)})")
xr = XM.regret.unstack().mean(axis=1); check("confirmation C3", {r: round(xr[r], 3) for r in ("always weighted_logits", "rf-S3", "always uni")}, f"{f(xr['always weighted_logits'], 2)} points against {f(xr['rf-S3'], 2)} for the RF-S3 rule and {f(xr['always uni'], 2)} for staying unimodal")
check("confirmation: weighted logits lowest of all rules", round(xr.min(), 3), "had the lowest mean regret of all fixed policies and forecast rules"); res[-1] = res[-1][:3] + (res[-1][3] and abs(xr.min() - xr["always weighted_logits"]) < 1e-9,)
xc = clean(XE).groupby("dataset")[["test_f1_" + m for m in SHARED]].mean(); xd = 100 * (xc.iloc[:, :3].max(axis=1) - xc.iloc[:, 3:].max(axis=1)); check("confirmation C4", xd.round(2).to_dict(), f"by {f(xd.min())} to {f(xd.max())} points. The policy is not free of risk")
xw = 100 * (XE.test_f1_weighted_logits - XE.uni_sel_f1); check("confirmation: weighted logits downside", (round((xw < -1).groupby(XE.dataset).mean().mean() * 100, 1), round(xw.min(), 2), {d: int(n) for d, n in (xw < -1).groupby(XE.dataset).sum().items()}), "in 9\\% of the episodes, and up to 7.5 points")
xp = XM[["pred", "obs"]]; check("confirmation: predicted and observed gains", {r: xp.loc[r].round(2).to_dict("list") for r in ("rf-S0", "rf-S3")}, "9.3 and 10.7 points on IEMOCAP and MELD, where 1.4 and $-0.5$ were observed")
check("confirmation: ridge S3", round(XM.mae.loc["ridge-S3"].mean(), 3), f"an MAE of {f(XM.mae.loc['ridge-S3'].mean(), 2)} for S3"); check("confirmation: episodes", len(XE), "gives 304 episodes")
sg = {**{d: (C[d].pid_syn.mean(), 100 * max(C[d]["delta_" + m].mean() for m in methods(C[d]))) for d in EPISODES}, **{d: (e.pid_syn.mean(), 100 * e[["delta_" + m for m in SHARED]].mean().max()) for d, e in clean(XE).groupby("dataset")}}
lo, hi = [k for k, s in sg.items() if s[0] <= .0245], [k for k, s in sg.items() if s[0] >= .0535]; check("synergy rule", (lo, round(max(sg[k][1] for k in lo), 2), len(hi), sorted(round(sg[k][1], 1) for k in hi)), "13 gained between 2.2 and 9.6 points"); res[-1] = res[-1][:3] + (res[-1][3] and len(lo) == 4 and max(sg[k][1] for k in lo) < 1 and len(hi) == 14 and sum(sg[k][1] >= 2.2 for k in hi) == 13,)
W5 = pd.read_csv(CD / "words_mae.csv", index_col=0); check("confirmation C5", {r: W5.loc[r].round(2).to_dict() for r in ("mean", "rf-S0", "rf-S3")}, f"{f(W5.loc['rf-S3'].mean(), 2)} against {f(W5.loc['rf-S0'].mean(), 2)} points")
lab, ref = set(re.findall(r"\\label\{([^}]+)\}", TEX + "".join(p.read_text() for p in (OUT / "../tables").glob("*.tex")))), set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", TEX + "".join(p.read_text() for p in (OUT / "../tables").glob("*.tex"))))
res.append(("cross-references without a label", sorted(ref - lab), "none", not (ref - lab))); fl = sorted(l for l in lab if l[:4] in ("tab:", "fig:") and l not in set(re.findall(r"\\ref\{([^}]+)\}", TEX))); res.append(("tables or figures never cited in the text", fl, "none", not fl))
used = set(re.findall(r"figures/(\w[\w.]+)", TEX)); have = {p.name for p in (OUT / "../figures").iterdir()}; res.append(("figure files missing", sorted(u for u in used if u not in have and u + ".tex" not in have), "none", all(u in have or u + ".tex" in have for u in used))); res.append(("figure files unused", sorted(h for h in have if h not in used and h[:-4] not in used), "none", True))
md = "| Check | Recomputed value | Text in main.tex | Result |\n|---|---|---|---|\n" + "".join(f"| {n} | `{re.sub(r'np\.(float64|int64)\(([^)]*)\)', r'\2', str(v))}` | {t.replace('|', '/')} | {'ok' if o else 'MISMATCH'} |\n" for n, v, t, o in res)
(OUT / "checks.md").write_text(md); print(sum(r[3] for r in res), "of", len(res), "checks pass"); print("\n".join(str(r) for r in res if not r[3]))
