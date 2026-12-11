# Source inventories and research records

Updated: 11 December 2026.

Current research follows products -> components -> documented interactions -> growing food -> human health. The [T1 specification](../docs/specifications/T1_FOOD_ASSESSMENT.md) and [current work plan](../docs/TODO.md) define scope and remaining evidence gaps.

## Dataset downloads and locations

- [Excel catalogue](catalogues/research_catalog.xlsx): **Dataset downloads** lists exact download URLs, source websites, local files, categories and acquisition/local-size status; **Dataset outputs** locates generated CSV/SQLite/Excel files.
- [Download inventory CSV](catalogues/dataset_downloads.csv): consolidated records from all 12 source batches. Failed, unresolved and unattempted routes remain visible alongside acquired files.
- [Generated output inventory CSV](catalogues/dataset_outputs.csv): local outputs and locations. Locally generated datasets have no invented remote download URL.

Refresh these indexes with `python -B downloads/dataset_inventory.py`. Run `downloads\download_all.bat` to download/reuse the source batches and refresh the indexes afterwards. Use `--dry-run` for a preview. The [download guide](../downloads/README.md) describes per-batch options and retry handling.

| Folder | Role |
|---|---|
| `catalogues/` | Current download/output indexes, source discovery, literature and evidence reviews |
| `acquisition/` | Source-specific plans, immutable-source manifests, access records and relocation provenance |
| `notes/` | Curated composition, interaction, crop, health, lifecycle and source-study records |
| `hypotheses/` | Exploratory question register and source-qualified results |
| [papers/](papers/README.md) | Supplied source documents with their original names and content |

## Evidence owners

The [product/component/reaction database](../docs/research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md) combines current linked references, additional registered-product records, soil fate, PubChem annotations and labelled transformation/ADMET predictions. Its exported CSVs are separated into products, chemistry, reactions, health, soil and provenance. Original raw snapshots retain their acquisition locations.

The [product/fruit/health chain](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md), [reaction/health findings](../docs/research/reports/REACTION_HEALTH_FOOD_FINDINGS.md), [linked dataset report](../docs/research/reports/LINKED_DATASET_FINDINGS.md) and [report index](../docs/research/reports/README.md) own scientific methods, row meanings, source keys and applicability limits. Plans/manifests retain exact asset URLs, original byte hashes and acquisition dates. Inventory refreshes inspect local presence and size; they do not claim to recheck remote availability or revalidate study conclusions.

Discovery catalogues, the workbook's original discovery sheets and dated access reviews retain their source-time meaning. Use **Dataset downloads** and its backing source manifests for current recorded acquisition status. Authored curated CSVs are source inputs, not generated datasets; they remain versioned alongside inventories and manifests. Downloaded and generated data are ignored by the root `.gitignore`.

The active farming window ends at harvest. Post-harvest observations retain their original source context; washing is not a scenario baseline. Unknown ingredient identities, exact-mixture outcomes and applicable human-exposure links remain unknown.

Past project changes and agreements are recorded in [LEGACY.md](../docs/LEGACY.md).
