# Data

Repository status reviewed: 6 December 2026.

| Folder | Contents |
|---|---|
| raw/DBxxx/ | Original scientific batch, grouped by source ID |
| raw/manufacturer_labels/ | Historical orange labels and treatment-study PDFs |
| raw/preharvest/ | Separate growth-period labels, equations and hazard-reference snapshots |
| raw/chemistry/ | PubChem property/synonym snapshots |
| [catalogues/](catalogues/README.md) | Curated products, declarations, source records and historical scenarios |
| templates/ | T1 retrieval and banana observation Excel templates |
| processed/t1/ | Generated consolidated research views |
| processed/t1_runs/ | Generated retrieval reports |

Raw and processed directories are ignored by Git. Preserve original downloads and their manifest hashes. Catalogues, acquisition manifests, source inventories and input templates remain versionable.

## What belongs in Git

| Keep versioned | Recreate locally |
|---|---|
| Curated product/ingredient CSVs and source reviews | Original downloads under raw/ |
| Acquisition plans/manifests with URLs and hashes | Consolidated tables and retrieval runs under processed/ |
| Blank input templates and schema documentation | EDA tables, required workbooks and metadata; charts stay inline |

The [ignore rules](../.gitignore) exclude local caches, temporary downloads, editor locks and credentials. Keep manifests and original units so ignored data can be recovered using the [acquisition commands](../downloads/README.md). Preserve example environment files without credentials.

Use the [download guide](../downloads/README.md) for separate batch manifests and the [EDA guide](../EDA/README.md) for generated outputs. The [existing T1 data contract](../docs/research/notes/T1_DATA_CONTRACT.md) preserves source fields, units and unresolved sampling/preparation state.

Chemical identity, product composition, applied quantity, measured crop concentration and human dose are separate records. Current research follows products, substances, interactions, growing food and human-health consequences from planting through harvest. Existing post-harvest orange scenarios remain background.

## Linked reference database

The [linked dataset findings](../docs/research/reports/LINKED_DATASET_FINDINGS.md) describe `raw/linked_databases/`, generated `processed/t1/linked_chemical_evidence.sqlite` and matching CSVs under `EDA/tables/linked_databases/`. Separate source IDs, native study/sample/reaction identifiers and checked foreign keys preserve evidence meaning. The acquisition manifest and dataset review remain versionable. Raw files and reproducible CSV/database outputs are already covered by `.gitignore`.
