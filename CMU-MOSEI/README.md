# CMU-MOSEI

## Layout

- `notebooks/` — analysis and experiment notebook
- `data/cache/` — reusable binary intermediate data
- `results/figures/` — generated plots
- `results/tables/` — generated CSV tables
- `results/metadata/` — JSON configuration and lineage records, when produced
- `results/reports/` — run summaries

Raw CMU-MOSEI inputs are not included in this project folder; the notebook
expects them to be available through its configured dataset input source.

When run locally from this project directory (or its `notebooks/` directory),
the notebook writes generated artifacts to `results/` and reusable caches to
`data/cache/`. In Kaggle, outputs continue to use `/kaggle/working/outputs`.
