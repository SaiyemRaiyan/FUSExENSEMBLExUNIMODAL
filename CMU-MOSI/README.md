# CMU-MOSI

## Layout

- `notebooks/` — analysis and experiment notebooks
- `data/cache/` — reusable binary intermediate data
- `results/figures/` — generated plots
- `results/tables/` — generated CSV tables
- `results/metadata/` — JSON configuration and lineage records, when produced
- `results/reports/` — run summaries

The folder contains the primary CMU-MOSI notebook and an additional notebook; preserved in `notebooks/`.
Raw CMU-MOSI inputs are not included here and are expected from the configured
dataset input source.

When run locally from this project directory (or its `notebooks/` directory),
notebooks write generated artifacts to `results/` and reusable caches to
`data/cache/`. In Kaggle, outputs continue to use `/kaggle/working/outputs`.
