# FLORA

Updated: 11 December 2026.

FLORA researches how products used during cultivation, their components and documented interactions may affect growing food and human health. T1 compares Product A and Product B from planting through harvest. Missing compositions, reaction conditions and exposure links stay unknown. The [T1 specification](docs/specifications/T1_FOOD_ASSESSMENT.md) defines the current contract; [TODO](docs/TODO.md) records outstanding work.

## Start here

- [Dataset Excel catalogue](<research notes/catalogues/research_catalog.xlsx>): **Dataset downloads** contains source websites, exact download URLs, local locations and recorded status; **Dataset outputs** locates generated files.
- [Download inventory CSV](<research notes/catalogues/dataset_downloads.csv>) and [local output inventory CSV](<research notes/catalogues/dataset_outputs.csv>).
- [Product/component/reaction database](docs/research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md): 70 FLORA products, 122 declarations, all 2,415 product combinations and source-qualified reaction/health links. External registers and model predictions remain distinct evidence.
- [Current findings](docs/research/reports/README.md), [notebooks](EDA/README.md) and [terminal queries](T1_Pipeline/README.md).

## Download and run

Use the existing Python 3.10+ project environment with [EDA/requirements.txt](EDA/requirements.txt). From Windows, run:

```powershell
downloads\download_all.bat --dry-run
downloads\download_all.bat
```

The real run downloads/reuses all 12 source batches and refreshes the Excel/CSV inventory. It reports failed or unresolved routes and returns a failure code when needed. A preview performs no network requests or inventory writes. For one batch, use `python -B downloads/download.py evidence-extension`; see the [download guide](downloads/README.md).

```powershell
python -B downloads/dataset_inventory.py
python -B T1_Pipeline/products.py --chain compounds FP_175093
python -B -m unittest discover -s test_cases -p "test_*.py"
```

## Repository layout

| Folder | Contents |
|---|---|
| [docs/](docs/README.md) | Current requirements, work plan and research findings |
| [research notes/](<research notes/README.md>) | Versioned source catalogues, download plans/manifests and curated evidence |
| [data/](data/README.md) | Immutable raw sources, authored inputs and ignored generated datasets |
| [downloads/](downloads/README.md) | Batch launcher, inventory builder and source-specific download adapters |
| [EDA/](EDA/README.md) | Topic notebooks and their execution helper |
| [T1_Pipeline/](T1_Pipeline/README.md) | Product comparison queries and bounded assay prototype |
| [test_cases/](test_cases/README.md) | Offline regression checks |
| [T2_Pipeline/](T2_Pipeline/README.md), [app/](app/README.md), [code_template/](code_template/README.md) | Deferred planning/UI and reserved shared-code locations |

The extension exports live under `data/derived/T1/product_reaction_database/`, grouped into `products`, `chemistry`, `reactions`, `health`, `soil` and `provenance`. SQLite files remain under `data/derived/T1/evidence/`. Other analysis outputs keep their established purpose folders. Raw datasets and generated outputs are excluded in the root [.gitignore](.gitignore); authored inputs, inventories, manifests and templates stay versioned.

The farming boundary excludes post-harvest washing, transport, storage and preparation as scenario inputs. Source-study route, dose and matrix still matter. Ingredient overlap, biochemical reactions, biological mixture effects and human-health outcomes are separate claims. T2 and the web interface remain deferred.

Past changes, previous paths and agreements are recorded in [LEGACY.md](docs/LEGACY.md).
