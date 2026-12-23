"""Word-loss test: the same episodes with 20, 40 or 60 % of the words of every utterance deleted at random before encoding.
Usage: python wordloss.py <folder with the public files> <feature folder> <output folder>"""
import sys, os
from pathlib import Path
HERE = Path(__file__).resolve().parent; A1, FEAT, OUT_W = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]); sys.path.insert(0, str(HERE)); sys.argv = ["features.py", A1, str(OUT_W)]
exec((HERE / "features.py").read_text().split("J = json.load")[0])      # encoders and loaders of features.py
import pandas as pd, episodes as ep
torch.set_num_threads(2)
J = json.load(open(SRC / "mustard_sarcasm_data.json"))
texts = {"MUStARD": lambda: [dec(J[k]["utterance"]) for k in sorted(J)], "SEMAINE": lambda: dialogues("AVEC_features_1.pkl", 2, 6, 8, {})[0], "IEMOCAP": lambda: dialogues("IEMOCAP_features_raw.pkl", 2, 6, 8, {})[0]}
ep.NOISE = (0.0,)
for name, get in texts.items():
    S, z0 = get(), np.load(FEAT / f"{name}.npz")
    for loss in (0.2, 0.4, 0.6):
        rng = np.random.RandomState(int(loss * 100)); D = [" ".join(w for w in s.split() if rng.random_sample() >= loss) or "." for s in S]; torch.set_num_threads(2)
        class Z(dict): files = z0.files
        z = Z({k: z0[k] for k in z0.files}); assert len(D) == len(z["y"]); z["text"] = text(D); torch.set_num_threads(1)
        rows = [dict(r, word_loss=loss) for s in range(4 if name == "IEMOCAP" else 5) for r in ep.run(name, z, s)]
        pd.DataFrame(rows).to_csv(OUT_W / f"words_{name}_{int(loss * 100)}.csv", index=False); print(name, loss, "done", flush=True)
