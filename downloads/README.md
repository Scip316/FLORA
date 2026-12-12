# Source acquisition

Updated: 13 December 2026.

From Windows, run `downloads\download_all.bat` to acquire/reuse all 12 dataset batches and refresh the CSV/Excel inventory. `downloads\download_all.bat --dry-run` previews every batch without network requests or inventory writes. The launcher works from another working directory, uses the project `.venv` when present and preserves failure exit codes. Individual inaccessible routes remain recorded; independent batches continue.

The [Excel catalogue](<../research notes/catalogues/research_catalog.xlsx>) has **Dataset downloads** and **Dataset outputs** sheets. The corresponding [download CSV](<../research notes/catalogues/dataset_downloads.csv>) and [output CSV](<../research notes/catalogues/dataset_outputs.csv>) record categories, websites, exact download URLs, local locations, status and provenance. Refresh them without downloading with `python -B downloads/dataset_inventory.py` (`--csv-only` skips Excel).

Use one command from the repository root: `python -B downloads/download.py BATCH [options]`. Implementations live under `sources/`; each keeps its source-specific schema, validation and resumable manifest. There are no duplicate downloader implementations.

```powershell
python -B downloads/download.py list
python -B downloads/download.py all --dry-run
python -B downloads/download.py linked --help
python -B downloads/download.py linked --assets LNK_CPDAT --dry-run
python -B downloads/download.py health-case --core
```

`--dry-run` previews without network requests or writes. Omit it only to acquire the selected batch. `all` runs batches sequentially, continues independent batches after an error, and returns a nonzero exit code if any batch fails. Source-specific flags such as `--assets`, `--sources`, `--sample` and `--core` must follow one batch name; they are not interchangeable. An acquisition plan may contain unresolved routes, so a full invocation can report failures even when existing acquired sources are usable.

## Sources and reproducibility

This table is the starting index. Linked CSV plans contain **all exact asset URLs**, filenames, source IDs and applicable validation markers; manifests record outcomes, original URLs, byte counts, hashes and acquisition dates. Those machine-readable records remain authoritative rather than duplicating hundreds of asset links in prose.

| Batch | Source links and purpose | Plan / targets | Manifest | Shared raw location and important options |
| --- | --- | --- | --- | --- |
| <a id="original-scientific-acquisition-batch"></a> `scientific` | Original multi-source batch: [CIRAD](https://dataverse.cirad.fr/), [EPA PPIS](https://www.epa.gov/ingredients-used-pesticide-products/ppis-download-product-information-data), [ICE](https://ice.ntp.niehs.nih.gov/), FDA, nutrition and monitoring exports | [Explicit routes](<../research notes/acquisition/scientific_source_plan.csv>); [additional plan](<../research notes/acquisition/followup_plan.csv>) | [Scientific outcomes](<../research notes/acquisition/acquisition_manifest.csv>) | `data/raw/DBxxx/`; `--sources DB021 DB101`, `--sample`, `--plan PATH` |
| <a id="chemical-formula-snapshots"></a> `chemistry` | [PubChem PUG REST](https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest): formula, structure and synonym snapshots; ambiguous identities stay candidates | [Chemical targets](<../research notes/acquisition/chemistry_formula_targets.csv>) | [Formula outcomes](<../research notes/acquisition/chemistry_formula_manifest.csv>) | `data/raw/chemistry/`; `--sample` |
| <a id="supplemental-manufacturer-and-study-pdfs"></a> `manufacturer` | Historical orange labels and study PDFs; source URLs and pinned versions are in the manifest | [Pinned four-PDF inventory](../data/catalogues/manufacturer_source_manifest.csv) | [PDF outcomes](../data/catalogues/manufacturer_source_manifest.csv) | `data/raw/manufacturer_labels/`; `--sample`; SHA/size/page checks require existing `pypdf` |
| <a id="pre-harvest-research-sources"></a> `preharvest` | [USGS PHREEQC](https://www.usgs.gov/software/phreeqc-version-3), [NOAA CAMEO](https://cameochemicals.noaa.gov/), NIOSH and reviewed manufacturer labels/pages | [Source plan](<../research notes/acquisition/preharvest_source_plan.csv>) | [Outcomes](<../research notes/acquisition/preharvest_source_manifest.csv>) | `data/raw/preharvest/`; `--assets ID ...`, `--sample` |
| <a id="malathionmalaoxon-chemical-health-case"></a> `health-case` | [PubChem](https://pubchem.ncbi.nlm.nih.gov/), original AChE supplements and mechanistic/assessment documents | [Case plan](<../research notes/acquisition/chemical_health_case_plan.csv>) | [Outcomes](<../research notes/acquisition/chemical_health_case_manifest.csv>) | `data/raw/chemical_health/`; `--core` excludes optional blocked/timed-out assessment PDFs; `--sources ID ...` |
| <a id="retail-gardening-inputs-and-fresh-fruit"></a> `retail` | [FairPrice](https://www.fairprice.com.sg/) pilot listings and exact manufacturer references; numeric-route probes are distinct from usable records | [Pilot plan](<../research notes/acquisition/retail_source_plan.csv>) | [Outcomes](<../research notes/acquisition/retail_source_manifest.csv>) | `data/raw/retail_catalogue/`; `--assets ID ...`, `--sample`; serial requests |
| <a id="product-chemistry-and-growing-crop-evidence"></a> `product-chemistry` | Reviewed product labels, reaction restrictions and crop-evidence sources | [Source plan](<../research notes/acquisition/product_chemistry_source_plan.csv>) | [Outcomes](<../research notes/acquisition/product_chemistry_source_manifest.csv>) | `data/raw/product_chemistry/`; `--assets ID ...` |
| <a id="expanded-fairprice-farming-product-collection"></a> `collection` | Expanded public [FairPrice gardening categories](https://www.fairprice.com.sg/) and source-linked manufacturer pages/label images | [Collection plan](<../research notes/acquisition/retail_collection_plan.csv>) and [category scope](<../research notes/acquisition/retail_collection_categories.csv>) | [Outcomes](<../research notes/acquisition/retail_collection_manifest.csv>) | `data/raw/retail_collection/`; `--assets ID ...`; `--url URL` explicitly adds a discovery route |
| <a id="reaction-health-and-growing-food-sources"></a> `reaction-health` | Primary articles, assessments and [PMC](https://pmc.ncbi.nlm.nih.gov/) alternatives for chemical pairs and growing-food effects | [Source plan](<../research notes/acquisition/reaction_health_source_plan.csv>) | [Outcomes](<../research notes/acquisition/reaction_health_source_manifest.csv>) | `data/raw/reaction_health/`; `--assets ID ...`, `--sample`; failed alternatives remain recorded |
| <a id="integrated-productfruithealth-sources"></a> `product-chain` | Crop/fruit/clinical evidence, database-owner pages and source-qualified follow-up articles | [Source plan](<../research notes/acquisition/product_chain_source_plan.csv>) | [Outcomes](<../research notes/acquisition/product_chain_source_manifest.csv>) | `data/raw/product_chain/`; `--assets ID ...`; a full run also retries known failed routes |
| <a id="joinable-machine-readable-datasets"></a> `linked` | Actual [ChemExpo CPDat](https://comptox.epa.gov/chemexpo/get_data/), [EPA toxicology data](https://www.epa.gov/comptox-tools/downloadable-computational-toxicology-data), [USDA PDP](https://www.ams.usda.gov/datasets/pdp/pdpdata) and [Rhea/ChEBI](https://www.rhea-db.org/help/download) files | [24-asset plan](<../research notes/acquisition/linked_database_source_plan.csv>) | [Checkpointed outcomes](<../research notes/acquisition/linked_database_source_manifest.csv>) | `data/raw/linked_databases/`; `--assets ID ...`; `--recover-complete` requires exact owner byte count and structural validation |
| `evidence-extension` | [APVMA PUBCRIS](https://www.apvma.gov.au/registrations-and-permits/search-registered-chemical-products-and-permits), [Eawag soil fate](https://zenodo.org/records/18983830), [insecticide transformation models](https://zenodo.org/records/18530567) and [PubChem](https://pubchem.ncbi.nlm.nih.gov/docs/pug-view) | [24-asset plan](<../research notes/acquisition/evidence_extension_source_plan.csv>) | [Outcomes](<../research notes/acquisition/evidence_extension_source_manifest.csv>) | `data/raw/evidence_extension/`; `--assets ID ...`; two workers, source checksums and immutable snapshots |

The [product/component/reaction report](../docs/research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md) documents the new CSV/SQLite exports, source grains, exclusions and model-versus-measurement distinctions.

## Source and failure handling

Original source snapshots remain shared under `data/raw/`, grouped by source ID or acquisition purpose. Matching hashes are reused; unmatched original bytes are not overwritten. Existing HTTPS/certificate verification, signature/identity markers, staged publication, per-source errors and bounded workers remain in the source implementations. The normal shared downloader retains its 100 MiB file cap; specialised source policies retain their own existing bounds. No downloaded source code is executed. There is no implicit image, paid-service or full-inventory collection.

A matching name, category or barcode does not justify borrowing a different pack's formulation. Discovery metadata, owner pages, full-text articles, abstracts, web-only manual transcriptions and locally hash-verified originals remain distinct. Reaction candidates, monitoring records, animal studies and human guidance are not product-specific clinical outcomes. Source alternatives do not become independent studies. Unknown composition and unsupported crop-to-human links remain unknown.

To retry, select the affected IDs in one batch. Acquisition manifests stay separate because their asset identifiers, schemas and retry policies differ. The master command changes how a batch is selected; it does not merge incompatible provenance records. The [EDA guide](../EDA/README.md) lists rebuilds and dependencies. Raw bytes and generated datasets remain ignored; plans/manifests are versioned.

## Analysis references

| Purpose | Findings and prerequisites |
| --- | --- |
| Identity and human-health coverage | [Chemical-health findings](../docs/research/reports/CHEMICAL_HEALTH_FINDINGS.md); PubChem formulas are identity evidence, not reaction equations or toxicity labels |
| Pre-harvest and product chemistry | [Pre-harvest findings](../docs/research/reports/PREHARVEST_FINDINGS.md), [product chemistry](../docs/research/reports/PRODUCT_CHEMISTRY_FINDINGS.md) |
| Quantitative AChE case | [Case findings](../docs/research/reports/MALATHION_MALAOXON_FINDINGS.md); assay responses do not predict human clinical risk |
| Pilot and expanded retail inventory | [Pilot](../docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md), [expanded collection](../docs/research/reports/RETAIL_COLLECTION_FINDINGS.md); earlier malathion synonyms and reviewed declarations are reused |
| Reactions and integrated chain | [Reaction findings](../docs/research/reports/REACTION_HEALTH_FOOD_FINDINGS.md), [chain findings](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md); rebuild retail inputs before their consumers |
| Linked database | [Dataset grains and SQL examples](../docs/research/reports/LINKED_DATASET_FINDINGS.md); requires current full product-chain exports; its sample retains the complete reference graph |
