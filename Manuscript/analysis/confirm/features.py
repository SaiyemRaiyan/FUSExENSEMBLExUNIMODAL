"""Label-free inputs for the four confirmation datasets. Usage: python features.py <folder with the public files> <output folder>

Text: two frozen encoders, spaCy en_core_web_trf 3.8.0 (RoBERTa-base; mean of its token vectors) and en_core_web_md 3.8.0
(300-d word vectors, mean). Audio and video: the vectors released with each dataset (conv-emotion, MUStARD).
The text vectors released with conv-emotion are NOT used: they come from a network trained on the emotion labels
(IEMOCAP probe 0.89 inside the training dialogues, 0.49 on the test session)."""
import json, pickle, sys, hashlib
from pathlib import Path
import numpy as np, torch
if not hasattr(torch.jit, "script"): torch.jit.script = lambda f, *a, **k: f  # removed in recent PyTorch; only a compile hint
import spacy
SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)

class SafeUnpickler(pickle.Unpickler):
    OK = {(m, n) for m in ("numpy.core.multiarray", "numpy._core.multiarray") for n in ("_reconstruct", "scalar")} | \
         {("numpy", "ndarray"), ("numpy", "dtype"), ("collections", "OrderedDict"), ("collections", "defaultdict"), ("_codecs", "encode")} | \
         {(b, n) for b in ("builtins", "__builtin__") for n in ("dict", "list", "tuple", "set", "str", "int", "float", "bytes")}
    def find_class(self, m, n):
        if (m, n) in self.OK: return super().find_class(m, n)
        raise pickle.UnpicklingError(f"blocked {m}.{n}")
def load(f):
    with open(SRC / f, "rb") as h: return SafeUnpickler(h, encoding="latin1").load()
dec = lambda s: (s.decode("latin1") if isinstance(s, bytes) else str(s)).replace("\x92", "'").strip() or "."

trf = spacy.load(next(SRC.glob("spacy/trf/**/config.cfg")).parent, exclude=["tagger", "parser", "attribute_ruler", "lemmatizer", "ner"])
md = spacy.load(next(SRC.glob("spacy/md/**/config.cfg")).parent, exclude=["tok2vec", "tagger", "parser", "attribute_ruler", "lemmatizer", "ner", "senter"])
def text(S):
    uniq = sorted(set(S), key=len); T = {}
    for s, doc in zip(uniq, trf.pipe(uniq, batch_size=64)):
        T[s] = np.r_[np.asarray(doc._.trf_data.last_hidden_layer_state.dataXd, np.float32).mean(0), md.make_doc(s).vector]
    return np.stack([T[s] for s in S])
def save(name, S, y, groups, split, blocks):
    T = text(S); np.savez_compressed(OUT / f"{name}.npz", text=T, y=np.asarray(y, np.int64), groups=np.asarray(groups, str), split=np.asarray(split, str), **blocks)
    print(name, "n", len(y), "classes", np.bincount(y).tolist(), "groups", len(set(groups)), "text", T.shape, {k: v.shape for k, v in blocks.items()},
          "sha256", hashlib.sha256((OUT / f"{name}.npz").read_bytes()).hexdigest()[:16], flush=True)
def dialogues(f, lab, sent, test, parts):
    d = load(f); vids = list(d[0]); te = {str(v) for v in d[test]}
    g = [str(v) for v in vids for _ in d[lab][v]]
    return [dec(s) for v in vids for s in d[sent][v]], np.array([l for v in vids for l in d[lab][v]]), g, ["test" if x in te else "train" for x in g], \
        {n: np.vstack([np.asarray(d[i][v], np.float32) for v in vids]) for n, i in parts.items()}

J = json.load(open(SRC / "mustard_sarcasm_data.json")); A = load("mustard_audio_features.p"); K = sorted(J)
fun = lambda x: np.r_[x.mean(1), x.std(1), x.min(1), x.max(1)].astype(np.float32)
save("MUStARD", [dec(J[k]["utterance"]) for k in K], np.array([int(J[k]["sarcasm"]) for k in K]), [k for k in K], ["" for k in K], dict(audio=np.stack([fun(np.nan_to_num(A[k])) for k in K])))
S, y, g, sp, B = dialogues("AVEC_features_1.pkl", 2, 6, 8, dict(audio=4, visual=5)); save("SEMAINE", S, (y > 0).astype(int), g, sp, B)
S, y, g, sp, B = dialogues("IEMOCAP_features_raw.pkl", 2, 6, 8, dict(audio=4, visual=5)); save("IEMOCAP", S, y, g, sp, B)
S, y, g, sp, B = dialogues("MELD_features_raw.pkl", 2, 5, 7, dict(audio=4)); save("MELD", S, y, g, sp, B)
