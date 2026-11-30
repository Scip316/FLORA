# Research notes and source inventories

Current research direction follows the [current T1 research/source policy](../docs/specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy): manufacturer product labels provide composition, and online examples/videos can provide provisional usage baselines. The central investigation is chemical-food-human health and the extent of single/combined effects; missing dose-response or interaction evidence becomes a research question and validation task.

The [topic hub](../docs/research/README.md) holds research notes. Read the [complete acquired-data EDA](../docs/research/reports/EDA_COMPLETE_2026-11-30.md). All 52 acquired files / 27 sources have a first descriptive/structural EDA pass: 47 tabular files, 340 sheets/tables and five reference/report/metadata files. Earlier batch reports remain historical snapshots.

Current priority is fresh fruit through ordinary washing, immediately before eating. Cooking and manufactured fruit products remain background; human-health research interprets the substances present in raw fruit. Start with the [whole-fruit lifecycle review](../docs/research/notes/FRUIT_LIFECYCLE_RESEARCH.md) and [13-stage coverage CSV](notes/fruit_lifecycle_coverage.csv). The catalogues now hold 128 literature/reference records and 104 database/reference candidates. The latest additions include the supplied sources and non-pesticide research; DB104's aggregate Singapore Total Diet Study supplement remains unacquired. Source discovery and completed raw-data EDA are separate statuses.

| Location | Contents |
|---|---|
| `catalogues/` | Database/literature inventories, crop coverage and their Excel view. An entry does not mean a dataset was acquired. |
| `acquisition/` | Download candidates, access checks, acquisition manifest, follow-up plan and the file-relocation audit. The manifest records original URLs, timestamps, local paths, byte sizes and SHA-256 checksums. |
| `notes/` | Structured qualitative chemical/food research notes. |
| `papers/` | Supplied full-text research documents, with original filenames preserved. |
| `hypotheses/` | 140 questions, selected concentration target, methods and result/gap statuses. |
| `../downloads/` | API/HTTPS acquisition script and download instructions. |
| `../data/raw/DBxxx/` | Original downloaded databases, grouped by catalogue ID. Never clean these files in place. |
| `../EDA/scripts/` | Reproducible EDA and export commands, plus pinned analysis dependencies. |
| `../EDA/tables/` | Derived CSVs grouped by topic, including completion and quality checks. |
| `../EDA/figures/` | Exportable descriptive-analysis plots. |
| `../EDA/metadata/` | Global baseline/expanded findings, environment and completion JSON; per-pass JSON stays beside its tables. |
| `../EDA/workbooks/` | Latest monitoring follow-up plus concentration, hypothesis, complete-baseline and original product workbooks; see the report index. |

Catalogue access descriptions reflect discovery-time reviews. Use the acquisition manifest and EDA completion matrices for current local availability and analysis status.

Use the [EDA report index](../docs/research/reports/README.md) for current findings, workbook links and historical snapshots. The [latest cleanup audit](acquisition/workspace_cleanup_2026-11-30.csv) records seven byte-checked relocations. The supplied PDF is now under `papers/`; the test-folder purpose note is now `test_cases/README.md`. Original source datasets and completed EDA results remain intact.

The former `research/` folder is now `research notes/`. Databases moved to `data/raw/`, download logic to `downloads/`, and analysis scripts/results to `EDA/`. The [workspace relocation audit](acquisition/workspace_relocations_2026-11-30.csv) records the moves and hashes. Documentation remains under `docs/specifications/` and `docs/research/`; the blank workbook remains under `data/templates/`. Start with the [complete EDA report](../docs/research/reports/EDA_COMPLETE_2026-11-30.md) for findings and follow-up needs.

The [hypothesis EDA report](../docs/research/reports/HYPOTHESIS_EDA_2026-11-30.md) extends the original batch with residue associations, K-means/GMM diagnostics and explicit by-product/health-reference links. Browse [all 140 questions](hypotheses/HYPOTHESES.md) by topic.

The [continued EDA report](../docs/research/reports/RAW_FRUIT_EDA_2026-11-30.md) and [new workbook](../EDA/workbooks/raw_fruit_eda.xlsx) extend the concentration target across four programmes, with 254 association tests and 74 K-means/EM fits. Broader acquired-data EDA continues in its own context; raw-fruit priorities do not discard processing, growth, mixture or health-reference results. Run instructions are in the [EDA guide](../EDA/README.md#continued-eda-and-concentration-clustering).

## Reproduce

From the repository root, use Python with the [pinned EDA dependencies](../EDA/scripts/requirements.txt). The root [req.txt](../req.txt) is the full current-environment `pip freeze` snapshot. API/file downloads use the standard library; the separate legacy form-export route requires Beautiful Soup. Acquisition is already complete for the present batch; the download commands below are optional refresh/recovery steps:

```powershell
python downloads/acquire.py --dry-run
python downloads/acquire.py --sample
python downloads/acquire.py
python EDA/scripts/eda.py
python EDA/scripts/complete_eda.py
python EDA/scripts/finish_eda.py
```

The acquisition script uses standard-library HTTPS with system certificate verification, four download workers, timeouts and a 100 MiB limit per file. It verifies ZIP/XLSX/PDF signatures, rejects HTML download responses and records failures. Existing downloads are reused only when their manifest hashes match. It does not run code from downloaded repositories. The Excel export, rather than the redundant 1.1 GB IUCLID archive, is selected for OpenFoodTox. Legacy FTP and discovery entries without a verified file URL remain recorded gaps.

The FDA attachment query strings must match the published links exactly (`?attachment`). Its public file server also returned 404 to the custom research user agent; the standard urllib user agent succeeds. Earlier reader/TLS failures are historical; the acquired files were retrieved through Python's system-trust HTTPS path without disabling certificate checks.

`python downloads/acquire.py --sources DB097` retries selected source IDs. `--fertilizers` separately attempts the public WSDA search/export form after a small grade query; this attempt returned HTML and is recorded as failed. It has not populated a fertiliser catalogue. The EPA product catalogue covers pesticides across all use sectors.

The follow-up populated a separate Taiwan fertiliser catalogue through its public JSON export. To reproduce only the additional batch, run `python downloads/acquire.py --plan "research notes/acquisition/followup_plan.csv"`, then `python EDA/scripts/eda.py --analyses fertilizer_catalogue pesticide_dissipation uk_residues`. The updated default commands also include the new catalogue routes/analyses. The exact published UK URL with literal `+` characters succeeds; its earlier encoded-route failure remains in the manifest.

ODS is read directly from occupied XML cells without an additional package. Source row positions, continuation blanks and sample annotations remain explicit; styled empty repetitions are not expanded. JSON reference metadata is separated from tabular JSON observations. The UK adapter reconciles sample counts against all 57 summary tables and preserves the one source identifier-year anomaly.

EDA checks every raw file's checksum and scans every readable workbook sheet and delimited archive table. Profiles use the first occupied row as a **candidate header**; presentation layouts, notes, footers and fixed-width files need the explicit adapters in `eda.py`. They are not automatically treated as observations. Completed file profiles are checkpointed and reused only for matching hashes. Analysis errors stop execution; no skipped bad rows or guessed numeric replacements are used. Malformed PPIS physical lines are retained separately and excluded from identity matching.

The ACCDB now has ten extracted scientific/reference tables, each reconciled with its source header row count. A native Access ODBC driver was found, but connection attempts stalled and were stopped. The pure-Python `access-parser==0.0.6` reader succeeds with a narrow correction resolving primary-key metadata through column IDs rather than positions; the upstream row decoder is unchanged. A system UI attachment is excluded. The initial isolated reader installation can be selected with `complete_eda.py --access-package-path`; install the pinned requirements in the chosen Python environment for durable reproduction. PDF/Markdown files are references. Broad structural profiling and the focused quantitative analyses are distinguished in the report. Generic numeric-cell profiles describe native Excel numbers; delimited text retains strings and its numeric meaning is handled by the explicit adapters. No risk model is trained, no unmeasured residues are imputed, and no universal mixture-safety verdict is calculated.

Preserve source-specific licences and attribution. In particular, OpenFoodTox lists CC BY-ND, FCCdb lists CC BY-NC, and the PANORAMIX archive's readable record does not establish reuse terms. Acquisition does not resolve permission for downstream redistribution or model training.
