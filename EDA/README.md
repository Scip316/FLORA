# Exploratory data analysis

Analysis scripts and generated results live here. The [complete EDA report](../docs/research/reports/EDA_COMPLETE_2026-11-30.md) records findings for the 52 acquired files / 27 sources, covering 340 tables. Original databases live in `data/raw/`; notes and source inventories live in `research notes/`.

| Location | Contents |
|---|---|
| `scripts/` | Baseline, expanded and completion/export scripts, plus pinned EDA dependencies. |
| `tables/` | Derived CSVs by topic, file/table completion matrices and quality exceptions. |
| `figures/` | Exportable analysis figures. |
| `workbooks/` | Excel results and navigation. |
| `*.json` | Generated metrics, environment snapshots and completion counts. |

Generated outputs are ignored by Git; scripts and this guide remain tracked candidates. Download the source files with the [download workflow](../downloads/README.md), then run from the repository root:

```powershell
python EDA/scripts/eda.py
python EDA/scripts/complete_eda.py
python EDA/scripts/finish_eda.py
```

Use the [pinned EDA dependencies](scripts/requirements.txt) for these analyses. The root [req.txt](../req.txt) records the full default Python environment from `python -m pip freeze`; it is an environment snapshot, rather than a minimal project dependency list. The optional Access-reader packages came from an isolated installation and are included in the EDA dependency list.

Raw files are verified against the [acquisition manifest](<../research notes/acquisition/acquisition_manifest.csv>) before analysis. Preserve missing/qualified results, source-specific units and the distinction between measured observations, reference records, calculations and hypotheses. Further EDA follows defined questions and new data; no universal mixture-safety or human-harm predictor is implied by these outputs.
