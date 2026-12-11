# Shared derived datasets

Reusable identity, composition, crop, product and source-profile tables live in purpose folders here. Original downloads remain shared under `data/raw/`; curated, versioned declarations remain under `data/catalogues/`.

Use `combined/` for consolidated product tables. Rebuild them with `python -B EDA/scripts/notebook_support.py shared_datasets --rebuild`. Each table has a separate lineage file mapping its rows to input files and row numbers. Only explicitly compatible schemas are combined; source records, units, blanks and conflicting variants are preserved. Sample exports are excluded from the full dataset.

Other purpose folders are reproducible intermediate exports from the source-coverage and chemistry notebooks. See [EDA](../../../EDA/README.md) for their producers.
