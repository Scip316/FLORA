# Data

The source boundary is shared raw data, versioned curated inputs, and reproducible derived datasets. Original downloaded bytes, units, qualifiers, product identities and scientific evidence scopes are preserved.

```text
data/
  raw/                 shared original sources, grouped by source/batch
  catalogues/          versioned product declarations and identity reviews
  templates/           versioned blank input workbooks
  derived/
    Shared/            reusable source profiles, identity and composition
      combined/        consolidated product tables and row lineage
    T1/                product, interaction, health and monitoring exports
      evidence/        consolidated historical T1 retrieval tables
      runs/            generated terminal and Excel retrieval reports
    T2/                destination for future T2-specific derived datasets
```

## Start EDA with one compatible dataset

The [shared-datasets notebook](../EDA/notebooks/source_coverage/04_shared_datasets.ipynb) combines explicitly compatible product views. It writes one CSV per entity under `derived/Shared/combined/`: `products.csv`, `ingredients.csv`, `product_pairs.csv`, `product_outcomes.csv` and `retail_products.csv`. Read those files directly for cross-purpose EDA.

```powershell
python -B EDA/scripts/notebook_support.py shared_datasets --rebuild
```

Exact duplicate product/entity records share one row with all original row links retained in a separate lineage CSV. Differing values for the same entity remain separate and appear in a conflict CSV. Columns must match; original strings, leading zeros, blanks, units and qualifiers are retained. Full and sample exports are separate. Purpose-specific intermediate exports remain available to reproduce each analysis, rather than becoming extra independent observations in the combined dataset.

Matching column names alone do not justify combining different products, formulations, experiments, populations, quantity bases or source scopes. The curated CSVs have different contracts and remain separate. Original raw CSVs are not edited or concatenated in place.

## Shared raw source index

All originals are shared by T1 and T2; task-specific copies are unnecessary. The many original scientific source IDs already have separate `raw/DBxxx/` directories. Other batches have descriptive folders:

| Raw folder | Sources and acquisition index |
| --- | --- |
| `raw/DBxxx/` | Original scientific datasets; [explicit routes](<../research notes/acquisition/scientific_source_plan.csv>) and [manifest](<../research notes/acquisition/acquisition_manifest.csv>) |
| `raw/chemistry/`, `raw/chemical_health/` | PubChem identity snapshots and the bounded AChE case |
| `raw/manufacturer_labels/`, `raw/preharvest/` | Historical orange originals and separately reviewed cultivation/hazard references |
| `raw/retail_catalogue/`, `raw/retail_collection/` | Pilot and expanded source snapshots, including original label evidence |
| `raw/product_chemistry/`, `raw/reaction_health/`, `raw/product_chain/` | Separate source-qualified chemical/crop/health batches |
| `raw/linked_databases/` | Actual CPDat, ToxRefDB, ToxValDB, PDP and Rhea/ChEBI exports |

The [single download command and source table](../downloads/README.md) link every batch's plan, manifest and options. Failed/unresolved routes remain explicit; raw sources are not mixed with derived CSV exports.

## What belongs in Git

| Versioned | Recreated locally |
| --- | --- |
| Curated [catalogues](catalogues/README.md), source reviews and blank templates | Original snapshots under `raw/` |
| Acquisition plans/manifests with original URLs, hashes and dates | Datasets and retrieval reports under `derived/Shared`, `derived/T1`, `derived/T2` |
| Notebook code and the small derived-folder guides | EDA workbooks, generated metadata and inline charts |

[Shared](derived/Shared/README.md), [T1](derived/T1/README.md) and [T2](derived/T2/README.md) have their own guides. T2 currently has no implemented dataset-producing pipeline. Do not copy sample rows into full data. See [.gitignore](../.gitignore), [EDA](../EDA/README.md) and the [current T1 specification](../docs/specifications/T1_FOOD_ASSESSMENT.md).

Chemical identity, composition, applied quantity, crop concentration and human dose remain different entities. Post-harvest orange scenarios retain their background scope. The [linked dataset report](../docs/research/reports/LINKED_DATASET_FINDINGS.md) documents source keys and applicability; its database now lives at `derived/T1/evidence/linked_chemical_evidence.sqlite`, with source-specific CSVs in `derived/T1/linked_databases/`.

## Dataset categories and download locations

The [current download inventory](<../research notes/catalogues/dataset_downloads.csv>) records every planned/manifest route, source website, download URL, local file and recorded acquisition/local-size status. The [output inventory](<../research notes/catalogues/dataset_outputs.csv>) lists generated datasets; generated files have no invented download URL. Both are available in the [Excel catalogue](<../research notes/catalogues/research_catalog.xlsx>).

| Extension folder | Contents |
|---|---|
| `derived/T1/product_reaction_database/products/` | Product records, declarations, uses, pairs and coverage |
| `derived/T1/product_reaction_database/chemistry/` | Constituent and reference-identity tables |
| `derived/T1/product_reaction_database/reactions/` | Reaction catalogue, associations, qualified impacts and model links |
| `derived/T1/product_reaction_database/health/` | Health records, annotations and explicitly labelled ADMET predictions |
| `derived/T1/product_reaction_database/soil/` | Soil fate measurements, summaries and identity candidates |
| `derived/T1/product_reaction_database/provenance/` | Source and build-input records |

The SQLite database remains `derived/T1/evidence/product_component_reactions.sqlite`; table names and scientific values are preserved. Acquisition raw paths remain stable. Use [LEGACY.md](../docs/LEGACY.md) for previous locations and past verification runs.
