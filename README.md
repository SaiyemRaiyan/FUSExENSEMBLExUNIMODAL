# 🎭 FUSE × ENSEMBLE × UNIMODAL

<div align="center">

**A cross-dataset study of when multimodal learning is worth the extra complexity.**

[![Status](https://img.shields.io/badge/status-complete-success?style=for-the-badge)]()
[![Modalities](https://img.shields.io/badge/modalities-text%20%7C%20audio%20%7C%20video-6366F1?style=for-the-badge)]()
[![Datasets](https://img.shields.io/badge/datasets-6-orange?style=for-the-badge)]()
[![Validation](https://img.shields.io/badge/frozen--encoder-evaluation-blueviolet?style=for-the-badge)]()

**Train unimodal models → measure prediction diagnostics → forecast fusion gain → choose the best strategy**

</div>

---

## 📌 Overview

Multimodal fusion is not always better than a strong unimodal model or a simple ensemble. This repository explores that trade-off across **six independent datasets** and builds practical signals for deciding between:

| Strategy | When it makes sense |
|:---:|---|
| 🎯 **Unimodal** | One modality is already strong and fusion adds little value |
| 🤝 **Ensemble** | Separate predictions combine effectively at low complexity |
| 🔗 **Fusion** | Modalities provide complementary information worth learning jointly |

The primary result is a three-way decision view: **fuse, ensemble, or stay unimodal**.

---

## ✨ Key Highlights

- 🧪 **Six datasets** covering emotion, sentiment, posters, and food understanding
- 📊 **Prediction-level diagnostics**, including accuracy gap, error overlap, disagreement, calibration, and confidence
- 🧩 **Multiple combination families**: unimodal, logit ensemble, weighted ensemble, stacking, concatenation, GMU, and cross-attention
- 🛡️ **Robustness coverage** across clean and degraded input conditions
- 🔁 **Cross-dataset validation** using leave-one-dataset-out experiments
- 📁 **Complete reproducible artifacts**: notebooks, figures, tables, reports, and metadata

---

## 🏆 Results at a Glance

> The table summarizes project-reported Macro-F1 or Accuracy for the best recorded method in each project.

| Dataset | Task | Modality pair | Best unimodal | Best ensemble/fusion | Result |
|---|---|---|---:|---:|:---:|
| 🎭 [CREMA-D](./CREMA-D/) | Speech emotion | Audio + Video | 77.87 WAR | **85.23% WAR** | 🟢 Fusion helps |
| 🎬 [RAVDESS](./RAVDESS/) | Speech emotion | Audio + Video | 78.57 WAR | **87.75% WAR** | 🟢 Fusion helps |
| 🎙️ [CMU-MOSI](./CMU-MOSI/) | Binary sentiment | Audio + Video | 88.55 Macro-F1 | **88.92 Macro-F1** | 🟡 Small benefit |
| 💬 [CMU-MOSEI](./CMU-MOSEI/) | Sentiment | Audio + Video | 84.80 Macro-F1 | **85.10 Macro-F1** | 🟡 Small benefit |
| 🎞️ [MM-IMDb](./MM-IMDB/) | Multi-label genres | Text + Image | 60.88 Macro-F1 | **66.48 Macro-F1** | 🟢 Fusion helps |
| 🍜 [UPMC-Food101](./UPMC-Food101/) | Food classification | Text + Image | 86.47 Macro-F1 | **96.11 Macro-F1** | 🟢 Strong benefit |

### 📈 Project-Level Findings

- 🔥 **UPMC-Food101** showed the strongest gain: the best text unimodal result reached **86.47 Macro-F1**, while GMU reached **96.11**.
- 🎞️ **MM-IMDb** improved from **60.88 Macro-F1** for text unimodal to **66.48** with stacking or GMU.
- 🎭 **CREMA-D** and **RAVDESS** both showed clear audio-visual gains.
- ⚖️ **CMU-MOSI** and **CMU-MOSEI** showed limited or equivalent clean-condition benefit, making method selection and computational cost especially important.
- 🔍 The reported findings indicate that diagnostic accuracy varies by domain; shared-error and uncertainty-based signals should not be treated as universally decisive.

---

## 🧭 Strategy Decision Guide

```mermaid
flowchart LR
    A["Prediction diagnostics"] --> B{"Estimated fusion gain"}
    B -->|Strong| C["🔗 Use fusion"]
    B -->|Moderate| D["🤝 Use a simple ensemble"]
    B -->|Low| E["🎯 Stay unimodal"]
```

| Observed pattern | Recommended starting point |
|---|---|
| 🟢 Complementary modalities with strong gains | Fusion or an ensemble |
| 🟡 Similar performance and modest gains | Weighted logits or stacking |
| 🔴 One modality dominates consistently | The stronger unimodal model |
| 🌫️ Both modalities degrade | Reassess gains under the expected deployment conditions |

---

## 🗂️ Repository Map

```text
FUSExENSAMBLExUNIMODAL/
├── 📓 CREMA-D/
├── 📓 RAVDESS/
├── 💬 CMU-MOSI/
├── 💬 CMU-MOSEI/
├── 🎞️ MM-IMDB/
├── 🍜 UPMC-Food101/
├── 📚 Supplementary Materials/
├── 📊 tables/
└── 📄 README.md
```

### 📂 Dataset Projects

| Project | Main notebook | Generated outputs |
|---|---|---|
| [CREMA-D](./CREMA-D/) | [CREMA-D notebook](./CREMA-D/notebooks/crema-d.ipynb) | `results/` |
| [RAVDESS](./RAVDESS/) | [RAVDESS notebook](./RAVDESS/notebooks/ravedess.ipynb) | `results/` |
| [CMU-MOSI](./CMU-MOSI/) | [CMU-MOSI notebook](./CMU-MOSI/Code/cmu-mosi-final-version.ipynb) | `figures`, `tables`, `metadata`, `reports` |
| [CMU-MOSEI](./CMU-MOSEI/) | [CMU-MOSEI notebook](./CMU-MOSEI/Code/CMU-MOSEI%20updated.ipynb) | `figures`, `tables`, `metadata` |
| [MM-IMDb](./MM-IMDB/) | [MM-IMDb notebook](./MM-IMDB/Code/mm-imdb-updated.ipynb) | `figures`, `tables`, `metadata`, `reports` |
| [UPMC-Food101](./UPMC-Food101/) | [UPMC-Food101 notebook](./UPMC-Food101/Code/upmc-food101-updated.ipynb) | `figures`, `tables`, `metadata`, `reports` |

---

## 📊 Available Outputs

Each project includes a combination of:

- 🖼️ **Figures** — headline comparisons, gain distributions, diagnostics, robustness curves, and decision quality
- 📋 **Tables** — benchmark metrics, episode summaries, hypothesis verdicts, and feature-set comparisons
- 🧾 **Reports** — run summaries and selected configurations
- 🧩 **Metadata** — encoder lineage and frozen-design verification
- 📓 **Notebooks** — complete analysis and experiment workflows

Additional supplementary material is available in [Supplementary Materials](./Supplementary%20Materials/), with shared LaTeX tables in [tables](./tables/).

---

<div align="center">

### 🎯 The central takeaway

**Fusion is useful—but only when modality complementarity earns the extra cost.**

</div>
