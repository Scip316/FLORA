# Exploratory data analysis

Latest extension: [reporting states, origin and full-reference by-products](../docs/research/reports/MONITORING_FOLLOWUP_2026-11-30.md), with a [17-sheet workbook](workbooks/monitoring_followup.xlsx). It distinguishes nondetection/trace states, adds 37 origin-label tests, expands exact identities to 181 labels and describes origin composition for the 74 existing cluster fits. The earlier concentration/cluster outputs are preserved.

After `raw_fruit_eda.py` outputs exist, reproduce this follow-up with:

```powershell
python EDA/scripts/monitoring_followup.py --sample
python EDA/scripts/monitoring_followup.py
```

Outputs are under `tables/monitoring_followup/` and `figures/monitoring_followup/`; sample runs use their own subfolders. Named-result counts can be zero within a reporting scope; no missing or nondetected concentration is replaced with zero. Origin contrasts are conditional on positive concentrations, and exact identity matches do not establish exposure or harm.

Analysis scripts and generated results live here. The [complete EDA report](../docs/research/reports/EDA_COMPLETE_2026-11-30.md) records findings for the 52 acquired files / 27 sources, covering 340 tables. Original databases live in `data/raw/`; notes and source inventories live in `research notes/`.

| Location | Contents |
|---|---|
| `scripts/` | Baseline, expanded and completion/export scripts, plus pinned EDA dependencies. |
| `metadata/` | Global baseline/expanded metrics, environment snapshots and acquired-batch completion JSON. |
| `tables/` | Derived CSVs by topic, file/table completion matrices and quality exceptions. |
| `figures/` | Exportable analysis figures. |
| `workbooks/` | Excel results and navigation. |
| `tables/<pass>/*.json` | Per-pass run summaries, clustering diagnostics and validation beside the corresponding tables. |

Generated outputs are ignored by Git; scripts and this guide remain tracked candidates. Download the source files with the [download workflow](../downloads/README.md), then run from the repository root:

```powershell
python EDA/scripts/eda.py
python EDA/scripts/complete_eda.py
python EDA/scripts/finish_eda.py
```

Use the [pinned EDA dependencies](scripts/requirements.txt) for these analyses. The root [req.txt](../req.txt) records the full default Python environment from `python -m pip freeze`; it is an environment snapshot, rather than a minimal project dependency list. The optional Access-reader packages came from an isolated installation and are included in the EDA dependency list.

Raw files are verified against the [acquisition manifest](<../research notes/acquisition/acquisition_manifest.csv>) before analysis. Preserve missing/qualified results, source-specific units and the distinction between measured observations, reference records, calculations and hypotheses. Further EDA follows defined questions and new data; no universal mixture-safety or human-harm predictor is implied by these outputs.


## Hypothesis-driven pass

The user selected measured residue concentration, with by-products and human-health links, as the first target. The [140-hypothesis register](<../research notes/hypotheses/HYPOTHESES.md>) has a result or explicit data gap for every question. Read the [findings report](../docs/research/reports/HYPOTHESIS_EDA_2026-11-30.md) and [review workbook](workbooks/hypothesis_eda.xlsx): 77 association/descriptive analyses, 10 coverage audits, 25 insufficient comparisons and 28 paired-data requirements. Three of 88 inferential contrasts pass the global BY screen. K-means/GMM fits are exploratory joint concentration profiles, with fragile partitions; they are not a health-risk predictor.

After the baseline tables above exist, run:

```powershell
python EDA/scripts/hypothesis_eda.py --sample
python EDA/scripts/hypothesis_eda.py
```

Results are under `tables/hypotheses/`, the figure under `figures/hypotheses/`, and the workbook under `workbooks/`. The tracked register and target contract stay in `research notes/hypotheses/`. Current source raw data and earlier scientific outputs are preserved.

## Continued EDA and concentration clustering

The [continued EDA report](../docs/research/reports/RAW_FRUIT_EDA_2026-11-30.md) extends all four acquired monitoring programmes: UK, FDA, California and Canada. The first-pass EDA of every acquired source and the 140-hypothesis pass remain available. Fresh fruit before eating is the assessment priority; broader vegetable, processed-food, growth, composition, mixture and health-reference EDA continues in its own source context.

```powershell
python EDA/scripts/raw_fruit_eda.py --sample
python EDA/scripts/raw_fruit_eda.py
```

The script reuses existing source tables, strict numeric parsing, rank-correlation and explicit metabolite-link adapters. It adds California/Canada concentration extraction, all-cohort distributions, eligible within-cohort associations, K-means and EM/GMM, resampling diagnostics, origin/influence sensitivities and cross-programme comparison tables. Programmes, commodity labels and FDA portion codes remain separate. No missing or nondetected concentration is filled with zero.

K-means uses standardised log10 joint concentrations and searches k=2–6 by silhouette. Full-covariance EM/GMM searches 1–5 components by BIC. Both methods receive twenty 80% subsample refits including preprocessing. Candidate groups under five samples or with median ARI below 0.7 are flagged; these are exploratory checks, not validated safety thresholds. Both concentration axes define the clusters; separate association tests quantify field relationships. Preparation and washing are unresolved unless measured by the source.

Outputs: [review workbook](workbooks/raw_fruit_eda.xlsx), `tables/raw_fruit/` and `figures/raw_fruit/`. Sample outputs have their own `sample/` subfolders. The full run includes background-food analyses while keeping their scope labels distinct from the raw-fruit target. Detailed source and stage coverage identify measurements still unavailable for further EDA.
