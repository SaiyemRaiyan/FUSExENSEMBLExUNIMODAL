# 🔮 Fuse, Ensemble, or Stay Unimodal?

**Can prediction-level statistics of unimodal classifiers forecast multimodal fusion gain across datasets?**

<br/>

![Status](https://img.shields.io/badge/status-research%20proposal-blue?style=for-the-badge)
![Modalities](https://img.shields.io/badge/modalities-audio%20%2B%20video-8A2BE2?style=for-the-badge)
![Datasets](https://img.shields.io/badge/datasets-6-orange?style=for-the-badge)
![Validation](https://img.shields.io/badge/validation-leave--one--dataset--out-success?style=for-the-badge)

<br/>

**🎧 Audio** &nbsp;+&nbsp; **🎬 Video** &nbsp;→&nbsp; **❓ Is fusion worth it?** &nbsp;→&nbsp; **✅ Know before you train**

[Problem](#-problem) •
[Research Questions](#-research-questions) •
[Datasets](#-datasets) •
[Design](#-proposed-design) •
[Evaluation](#-evaluation-protocol) •
[Contributions](#-contributions)

</div>

## 📌 Problem

Combining audio and video can improve a model, but **not always**.

| Situation | What happens |
|---|---|
| 🔁 Both modalities make the **same mistakes** | Fusion adds little or nothing |
| 🧩 Modalities are **complementary** | Fusion helps clearly |
| ⚖️ One modality is much **stronger** | The best single modality may already be enough |

Today, researchers must **train and test several fusion models** just to find out whether fusion is worthwhile. That costs time and compute.

## 💡 Core Idea

> **Train separate audio-only and video-only models. Study how their predictions behave. Use that to forecast, *before training any fusion model*, whether fusion will help and by how much.**

The final output is a practical decision guide:

| Predicted fusion gain | Recommendation |
|:---:|:---|
| 🟢 **High** | **Use fusion** |
| 🟡 **Moderate** | **Use a simple ensemble** |
| 🔴 **Low** | **Stay unimodal** (use the best single modality) |

> 🎯 **This is not a new fusion architecture.** The contribution is a prediction and decision-making method that tells you *when* fusion is worth it.

---

## ❓ Research Questions

| | Focus | Question |
|:---:|---|---|
| **RQ1** | 📏 **Accuracy gap** | Can the performance difference between the audio and video models predict the outcome of fusion? |
| **RQ2** | 🔗 **Error dependence** | Does the relationship between the two models' errors predict better than accuracy alone? |
| **RQ3** | 🎚️ **Confidence** | If one model's confidence helps identify the other model's errors, does that improve the estimate of fusion benefit? |
| **RQ4** | 🧭 **Method selection** | Can the statistics indicate which fusion method (logit averaging, stacking, cross-attention) will perform best? |
| **RQ5** | ⚖️ **Decision quality** | Does the method make better *fuse / ensemble / unimodal* decisions than conventional accuracy-based rules? |

---

# Datasets 

This workspace contains six independent dataset analysis projects:

- `CREMA-D`
- `RAVDESS`
- `CMU-MOSEI`
- `CMU-MOSI`
- `MM-IMDB`
- `UPMC-Food101`

The projects use two main layouts. CREMA-D and RAVDESS keep their notebooks
under `notebooks/` and generated outputs under `results/`. CMU-MOSI,
CMU-MOSEI, MM-IMDB, and UPMC-Food101 keep their notebooks under `Code/` and
generated artifacts in categorized folders.

## 📁 Project Structure

```text
FUSExENSAMBLExUNIMODAL/
├── README.md
├── .gitignore
├── "Initial Prototype"/
│   ├── "Fuse, ensemble, or stay unimodal.pdf"
│   └── information_fusion_pipeline.pdf
├── CREMA-D/
│   ├── notebooks/
│   │   └── crema-d.ipynb
│   └── results/
│       ├── figures/
│       ├── tables/
│       └── reports/
│           └── run_summary.txt
├── RAVDESS/
│   ├── notebooks/
│   │   └── ravedess.ipynb
│   └── results/
│       ├── figures/
│       ├── tables/
│       └── reports/
│           └── run_summary.txt
├── CMU-MOSI/
│   ├── Code/
│   │   └── cmu-mosi-final-version.ipynb
│   ├── figures/
│   ├── tables/
│   ├── metadata/
│   └── reports/
│       └── run_summary.txt
├── CMU-MOSEI/
│   ├── README.md
│   ├── Code/
│   │   └── "CMU-MOSEI updated.ipynb"
│   ├── figures/
│   ├── tables/
│   └── metadata/
├── MM-IMDB/
│   ├── Code/
│   │   └── mm-imdb-updated.ipynb
│   ├── figures/
│   ├── tables/
│   ├── metadata/
│   └── reports/
│       └── run_summary.txt
└── UPMC-Food101/
    ├── README.md
    ├── Code/
    │   └── upmc-food101-updated.ipynb
    ├── figures/
    ├── tables/
    ├── metadata/
    └── reports/
        └── run_summary.txt
```

---

## 🧭 Proposed Design

### Pipeline overview

```mermaid
flowchart LR
    A["🗂️ 1. Datasets<br/>CREMA-D · RAVDESS<br/>MOSI · MOSEI"] --> B["🧹 2. Preprocessing<br/>clean · align · split"]
    B --> C["🎧🎬 3. Unimodal Models<br/>audio-only · video-only"]
    C --> D["📊 4. Prediction Statistics<br/>gap · errors · confidence"]
    D --> E["🔮 5. Predict Fusion Gain"]
    B --> F["⚙️ Fusion & Ensemble<br/>Baselines (true gain)"]
    F --> E
    E --> G{"⚖️ Decision"}
    G -->|high| H["✅ Fuse"]
    G -->|moderate| I["🤝 Ensemble"]
    G -->|low| J["☝️ Stay Unimodal"]
    H --> K["📦 7. Final Output"]
    I --> K
    J --> K
```

### Step by step

| Step | Stage | What happens |
|:---:|---|---|
| **1** | ✔️ **Dataset verification** | Check paired modalities, labels, licenses, and leakage-free splits |
| **2** | 🎧🎬 **Train unimodal models** | Train audio-only and video-only models separately on the **same samples**; save predictions, confidences and errors on the same evaluation split |
| **3** | 📊 **Prediction diagnostics** | Compute accuracy gap, error dependence, disagreement, confidence and calibration |
| **4** | ⚙️ **Fusion and ensemble baselines** | Run all fusion options under a fair training budget to measure the *real* fusion gain |
| **5** | 🔮 **Predict fusion gain** | Use the diagnostics to predict gain on a completely **unseen dataset** |
| **6** | ⚖️ **Decision and robustness** | Choose fusion, ensemble, or unimodal, and test the choice under degraded conditions |

### Methods compared

| Option | Idea |
|---|---|
| 🎧 / 🎬 **Single modality** | Audio-only or video-only |
| ➗ **Logit averaging** | Average the two models' predictions |
| ⚖️ **Weighted logits / Stacking** | Learn prediction weights on validation data |
| 🔗 **Feature concatenation + MLP** | Combine features from both modalities |
| 🔀 **Cross-attention** | Let one modality use information from the other |
| 🤝 **Ensemble** | Combine predictions from separate models |

---

## 📊 Prediction-Level Statistics

| Statistic | What it tells us |
|---|---|
| 📏 **Accuracy gap** | How unequal the two modalities are |
| 🔀 **Disagreement** | How often the two models predict differently |
| 🔗 **Error dependence** | Whether both models fail on the same samples |
| ❌❌ **Double-fault** | Rate at which both models are wrong on the same sample |
| 🚀 **Oracle headroom** | Maximum benefit available under an idealised combination |
| 🎚️ **Confidence-based error identification** | How much one model's confidence helps catch the other's errors |
| 🎯 **Calibration** | How closely confidence matches actual correctness |

### 🪜 Feature sets S0 to S5

Features are added step by step to see what each one contributes:

```
S0  Accuracy, unimodal performance, accuracy gap            ← baseline
S1  S0 + validation-loss ratio
S2  S1 + Partial Information Decomposition (PID) features
S3  S2 + error dependence, disagreement, double-fault, oracle headroom
S4  S3 + confidence-based error identification
S5  S4 + calibration features
```

> 🔬 **Main test:** can **S3, S4 or S5** predict fusion gain on unseen datasets better than the basic **S0**?
> Complex features such as PID require reliability checks and sensitivity analysis.

---

## 📐 Measuring Fusion Gain

For dataset *d*, fusion method *m*, and random seed *s*:

```
Δ(d, m, s)  =  MacroF1(fusion)  −  max( MacroF1(audio), MacroF1(video) )
```

| Value | Meaning |
|:---:|---|
| **Δ > 0** 🟢 | Fusion beats the best single modality |
| **Δ ≈ 0** 🟡 | No meaningful benefit |
| **Δ < 0** 🔴 | Fusion is worse than the best single modality |

**Primary metric:** Macro-F1. Accuracy, weighted/class-specific F1 and AUROC are also reported. Results use **3 random seeds (pilot)** and **5 seeds (final)**, with mean ± standard deviation, paired comparisons and confidence intervals.

---

## 🧪 Evaluation Protocol

### 🔑 The key test: Leave-One-Dataset-Out (LODO)

A random split is not enough: samples from the same dataset in train and test would let the predictor learn dataset-specific quirks. LODO tests real generalisation.

```mermaid
flowchart TB
    A["Hold out ONE entire dataset"] --> B["Train gain predictor on the remaining datasets"]
    B --> C["Predict fusion gain on the held-out dataset"]
    C --> D["Repeat for every dataset"]
    D --> E["Combine all held-out results"]
```

> ⚠️ Scaling, feature selection and hyperparameter tuning happen **only inside the training datasets**.

### 📏 How prediction quality is judged

| Metric | Measures |
|---|---|
| **MAE** | Average error between predicted and actual fusion gain |
| **Spearman / Kendall** | How well the predictor ranks datasets |
| **Sign accuracy** | Whether it correctly predicts if fusion will help |
| **Fusion-family top-1 accuracy** | Whether it picks the best fusion method |
| **Decision regret** | How much worse the chosen option is than the best available |

### ✅ Evaluation checklist

- [x] Unimodal vs fusion comparison (accuracy, F1)
- [x] Leave-one-dataset-out validation
- [x] No data leakage (train / validation / test separation)
- [x] Multiple random seeds
- [x] Group-wise analysis (emotion vs sentiment)
- [ ] Robustness tests *(long-term, see below)*

---

## 🛡️ Robustness Tests *(long-term, if time permits)*

These are not part of the current scope.

| | Test | Purpose |
|:---:|---|---|
| **I** | 🔊 **Controlled degradation** | Add audio noise, blur video, drop frames, or remove one modality to see how diagnostics and decisions change |
| **II** | 🧊 **Frozen vs fine-tuned** | Compare both training settings on some datasets |
| **III** | 📉 **Validation-size sensitivity** | Shrink validation data and check whether diagnostics stay stable |
| **IV** | 🎲 **Model and seed sensitivity** | Try different model families and at least five seeds |

---

## 🏆 Contributions

| | Contribution | Description |
|:---:|---|---|
| 1️⃣ | **Fusion-gain prediction** | Estimate whether fusion will help *before* training a complex fusion model |
| 2️⃣ | **Error-based analysis** | Show whether disagreement, shared errors, confidence and calibration reveal more than accuracy alone |
| 3️⃣ | **Cross-dataset evaluation** | CREMA-D, RAVDESS, CMU-MOSI and CMU-MOSEI, with separate emotion and sentiment analysis |
| 4️⃣ | **Practical model selection** | A decision method for choosing unimodal vs simple fusion, weighing performance and computational cost |
| 5️⃣ | **Robustness analysis** | Check whether predictions remain useful when audio or video quality drops or a modality is missing |

