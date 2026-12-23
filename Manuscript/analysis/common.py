"""Shared definitions for the analysis scripts. Usage: every script takes the repository root as its first argument."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import RidgeCV
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("..")
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(".")

MAIN = ["CREMA-D", "RAVDESS", "MOSI", "MOSEI", "MM-IMDb", "Food101"]
EXTRA = ["CH-SIMS", "TMDB", "CrisisMMD", "Fashion"]
EPISODES = {
    "CREMA-D": "CREMA-D/results/tables/episode_table_CREMA-D.csv",
    "RAVDESS": "RAVDESS/results/tables/episode_table_RAVDESS.csv",
    "MOSI": "CMU-MOSI/tables/episode_table_CMU-MOSI.csv",
    "MOSEI": "CMU-MOSEI/tables/episode_table_CMU-MOSEI.csv",
    "MM-IMDb": "MM-IMDB/tables/episode_table_MM-IMDb.csv",
    "Food101": "UPMC-Food101/tables/episode_table_UPMC-Food101.csv",
    "CH-SIMS": "CMU-MOSEI/tables/episode_table_CH-SIMS.csv",
    "TMDB": "MM-IMDB/tables/episode_table_TMDB-Posters.csv",
    "CrisisMMD": "MM-IMDB/tables/episode_table_CrisisMMD-Inf.csv",
    "Fashion": "MM-IMDB/tables/episode_table_Fashion-Usage.csv",
    "CREMA-D (valence)": "CMU-MOSI/tables/episode_table_CREMA-D.csv",
    "TMDB (F)": "UPMC-Food101/tables/episode_table_TMDB-Posters.csv",
    "CrisisMMD (F)": "UPMC-Food101/tables/episode_table_CrisisMMD-Inf.csv",
    "Fashion (F)": "UPMC-Food101/tables/episode_table_Fashion-Usage.csv",
}
BRANCH = {**{d: ("audio", "video") for d in ["CREMA-D", "RAVDESS", "MOSI", "MOSEI", "CH-SIMS", "CREMA-D (valence)"]},
          **{d: ("text", "image") for d in ["MM-IMDb", "Food101", "TMDB", "CrisisMMD", "Fashion", "TMDB (F)", "CrisisMMD (F)", "Fashion (F)"]}}
ENSEMBLES = ["logit_avg", "weighted_logits", "stacking"]
SHARED = ENSEMBLES + ["concat_mlp", "cross_attn"]
NAME = {"logit_avg": "Logit averaging", "weighted_logits": "Weighted logits", "stacking": "Stacking", "concat_mlp": "Concat-MLP",
        "gmu": "GMU", "cross_attn": "Cross-attention", "attn_fusion": "Attention fusion", "embrace": "EmbraceNet", "seq_xattn": "Sequence cross-attn."}
S0 = "acc_a acc_v f1_a f1_v acc_gap f1_gap acc_max acc_min".split()
S1 = S0 + ["log_loss_ratio"]
S2 = S1 + "pid_red pid_uniq_a pid_uniq_v pid_syn".split()
S3 = S2 + "err_phi err_q kappa disagreement double_fault oracle_headroom".split()
S4 = S3 + "auc_confa_errv auc_confv_erra auc_self_a auc_self_v rescue_a2v rescue_v2a".split()
S5 = S4 + "ece_a ece_v brier_a brier_v overconf_a overconf_v".split()
FEATURES = dict(S0=S0, S1=S1, S2=S2, S3=S3, S4=S4, S5=S5)
ROPE = 0.01

def cost(m): return 0.0 if m == "uni" else 0.005 if m in ENSEMBLES else 0.010
def load(d): return pd.read_csv(ROOT / EPISODES[d]).assign(D=d)
def methods(e): return [c[6:] for c in e.columns if c.startswith("delta_") and c != "delta_mean"]
def clean(e): return e[(e.a_sig == 0) & (e.v_sig == 0)]
def make(model, seed=0):
    reg = RidgeCV(alphas=np.logspace(-2, 3, 15)) if model == "ridge" else RandomForestRegressor(n_estimators=100, min_samples_leaf=3, random_state=seed, n_jobs=1)
    return make_pipeline(StandardScaler(), reg)
def rope(x):
    """Student-t posterior of the mean per-seed gain; B beneficial, H harmful, E equivalent, I inconclusive."""
    x = np.asarray(x, float); n = len(x); t = stats.t(n - 1, x.mean(), x.std(ddof=1) / n ** .5)
    lo, hi = t.cdf(-ROPE), 1 - t.cdf(ROPE)
    return x.mean(), x.std(ddof=1), "B" if hi >= .95 else "H" if lo >= .95 else "E" if 1 - lo - hi >= .95 else "I"
def signflip(d):
    """Exact two-sided sign-flip test on dataset-level differences."""
    d = np.asarray(d, float); n = len(d)
    signs = 1 - 2 * ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1)
    return float((np.abs(signs @ d) / n >= abs(d.mean()) - 1e-12).mean())
def holm(p):
    p = np.asarray(p); o = np.argsort(p); adj = np.empty(len(p)); run = 0
    for i, j in enumerate(o): run = max(run, (len(p) - i) * p[j]); adj[j] = min(1, run)
    return adj
def options(e, ms=SHARED): return np.column_stack([e.uni_sel_f1] + [e["test_f1_" + m] for m in ms])
def choose(pred, ms=SHARED):
    adj = pred - np.array([cost(m) for m in ms]); return np.where(adj.max(1) <= 0, 0, adj.argmax(1) + 1)
