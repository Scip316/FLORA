# Linked chemical, product, health and reaction datasets

Initial collection: 6 December 2026. Toxicology expansion: 12 December 2026. The deliverable is machine-readable source data, linked CSV exports and a SQLite reference database. Planting through harvest remains the T1 intervention boundary. Missing evidence stays unknown; a crop effect alone does not establish human harm.

## Files and reproduction

The canonical implementation is [05_linked_databases.ipynb](../../../EDA/notebooks/chemical_health/05_linked_databases.ipynb), module `linked_databases`. It exports tables to `data/derived/T1/linked_databases/` and `data/derived/T1/evidence/linked_chemical_evidence.sqlite`. These generated outputs and immutable raw downloads are ignored by Git; the notebook, acquisition script, curated review, plan and manifest remain versionable.

```powershell
python -B downloads/download.py linked --dry-run
python -B downloads/download.py linked
python -B EDA/scripts/notebook_support.py linked_databases --rebuild
python -B EDA/scripts/notebook_support.py linked_databases --rebuild --sample
```

Matching source snapshots are reused by SHA-256. Existing unmatched raw files are never overwritten. The acquisition helper checkpoints each completed asset, verifies archives and owner byte counts, and allows recovery of completed files from an interrupted pre-manifest batch only with an exact owner byte count and structural check. The initial eighteen planned assets were acquired; six additional ToxVal workbooks bring the current plan and manifest to 24 acquired assets. See [additional toxicology findings](TOXICOLOGY_EXTENSION_FINDINGS.md). The first ChemExpo transfer failed ZIP validation; a second transfer passed. Twelve completed files from the interrupted first batch were recovered with explicit provenance notes; unavailable original HTTP headers were not invented.

The [source plan](<../../../research notes/acquisition/linked_database_source_plan.csv>), [manifest](<../../../research notes/acquisition/linked_database_source_manifest.csv>) and [dataset review](<../../../research notes/catalogues/linked_database_review.csv>) establish source identity, versions, byte counts, hashes, keys and applicability. Older discovery catalogues retain their discovery-time status; this manifest establishes current acquisition.

## Acquired datasets and usable joins

| Dataset | Acquired data | Keys and scope |
|---|---|---|
| [EPA ChemExpo / CPDat](https://comptox.epa.gov/chemexpo/get_data/) | Bulk composition CSV inside a ZIP | Curated CAS and DTXSID; external document/product groups use source + document ID + product name. That composite is not a native retailer SKU. All disclosed co-ingredient rows in selected groups are retained, including repeated product-use-category contexts. |
| [EPA ToxRefDB](https://www.epa.gov/comptox-tools/downloadable-computational-toxicology-data) | Version 3.0 POD CSV, study/chemical workbook and dictionary | Study ID + DTXSID joins POD records to the CAS-bearing study table. Purity, source-chemical and protocol comments remain intact. Animal study points of departure are not human safe doses. |
| [EPA ToxValDB](https://www.epa.gov/comptox-tools/downloadable-computational-toxicology-data) | Version 9.7.0 OPP, EFSA, ToxRefDB, ECOTOX, WHO IPCS, IRIS, HESS, PPRTV, ATSDR MRLs, ChemIDplus and ECHA IUCLID workbooks, dictionary and source information | CAS, DTXSID, source hash, original source URL and workbook row. These are eleven source workbooks, not the whole release. Overlapping source studies are not pooled into independent experiments. |
| [USDA Pesticide Data Program](https://www.ams.usda.gov/datasets/pdp/pdpdata) | Complete 2024 and 2025 ZIPs containing sample/result text files, reference workbooks and dictionaries | Year + sample key links analytical results to samples. Year + pesticide code links to reference names. Five parent names have an explicit reviewed CAS crosswalk; metabolites are not substituted for parents. Monitoring is background, excluded from preharvest training and treatment inference. |
| [Rhea](https://www.rhea-db.org/help/download) and its synchronized ChEBI snapshot | Reaction RDF, ChEBI OWL, direction-ID crosswalk and pH 7.3 microspecies mapping | Master reaction IDs, sides, participants, compound IDs, ChEBI and source registry cross-references. This is biochemical chemistry, not arbitrary product-mixing prediction. Enzyme/organism applicability, farm conditions and crop/human consequences require separate evidence. |

The extraction targets the eight named reference CAS already linked to FLORA declarations. External ChemExpo products are separate from the 70 integrated FLORA products. Their ingredients are not borrowed to fill unknown NTUC formulations. Co-ingredient names and source CAS are retained without asserting new resolved FLORA identities or health profiles for all of them.

ChemExpo is a broad chemical/product reference and includes personal-care and other non-farming products. Use its original product-use-category fields to select agriculture contexts; category membership alone still does not establish permitted edible-crop use. The broad reference count must not be reported as a farming-product inventory.

## Exported coverage

| Evidence grain | Rows or source groups |
|---|---:|
| Target reference chemicals / existing FLORA products / declarations | 8 / 70 / 122 |
| External CPDat document/product groups containing a target CAS | 4,497 |
| Associated CPDat composition/PUC rows, including disclosed co-ingredients | 75,222 |
| Groups with an original Agriculture category / composition rows in that category | 535 / 1,860 |
| Selected ToxVal endpoint/reference records | 1,346 |
| Selected ToxRef studies / POD records | 42 / 458 |
| USDA samples / selected parent-chemical analytical results | 19,780 / 81,050 |
| Rhea master reactions / participant-side links | 19,005 / 92,281 |
| ChEBI registry-reference candidates / pH-specific mapping rows | 9 / 8 |
| Reused clinical narrative records / point-level fruit observations | 15 / 13 |
| Reused crop/region summaries / source-list residue tokens | 83 / 929 |

The 81,050 selected monitoring results comprise 79,576 nondetections, 199 below-quantification records and 1,275 other source-reported detections. These are analytical records, not counts of affected people, unsafe foods or independent preharvest experiments. The source dictionaries describe each code and qualifier.

Source selection was reconciled against 3,574,049 CPDat rows, 182,115 rows across the eleven selected ToxVal workbooks, 6,341 ToxRef study/chemical rows, 42,435 POD rows and 5,783,839 USDA analytical results. Full raw files remain available; the exported toxicology/monitoring tables are target-specific subsets. Salicylic acid now has thirteen exact-CAS records from the added sources. Copper octanoate still has no matching ToxVal endpoint rows; that is a coverage gap, not evidence of safety. Six point-level fruit observations concern a metabolite outside the eight declared reference identities and are not silently reassigned to the parent.

## Database contract

Every exported CSV has the same table in SQLite. `source_assets` contains provenance for the 24 acquired files; reused outcomes retain their original source IDs, URLs and hash/review limitations. `input_files` fingerprints derived inputs, and source records retain row/member locations. `extraction_coverage` reconciles source and selected counts. `chemical_coverage` reports each target's available evidence without assigning a risk score.

ToxVal's original `CASRN` column is exported as `source_casrn`, with the same value in the join column `casrn`, because SQLite column names ignore case. Other source units, qualifiers, comments and missing-value strings remain available; numeric helper columns do not replace original values.

Primary and foreign keys enforce ingredient-to-product, chemical-to-reference, POD-to-study, residue-to-sample/pesticide, and reaction-participant-to-compound joins. Existing `product_outcome_links` are checked against their named destination table and ID. SQLite integrity and foreign-key checks must pass before a staged database replaces the published output.

Useful SQL examples:

```sql
-- Select source-labelled agriculture contexts from the broader reference.
SELECT DISTINCT p.* FROM cpdat_products p
JOIN cpdat_ingredients i USING (external_product_key)
WHERE i."PUC General Category" = 'Agriculture';

-- Ingredient-associated endpoints retain species, route, units and evidence type.
SELECT * FROM product_toxval WHERE product_id = 'FP_90170634';

-- Actual human case context remains separate from food exposure and guidance.
SELECT * FROM product_clinical_context WHERE casrn = '138261-41-3';

-- Inspect the exact identity reference before using a reaction candidate.
SELECT * FROM chebi_cas_links WHERE casrn IN ('138261-41-3','7704-34-9');

-- Equations involving a source-linked reference species, not a tank-mix verdict.
SELECT * FROM product_biochemical_reaction_candidates
WHERE product_id = 'FP_90091003';

-- A pH-specific microspecies bridge is explicit and remains conditional.
SELECT * FROM product_microspecies_reaction_candidates
WHERE product_id = 'FP_90091003';

-- Nondetections and BQL values retain original concentrations and qualifiers.
SELECT result_state, COUNT(*) FROM pdp_results GROUP BY result_state;
```

## Interpretation limits

- ToxVal's human-target guidance values are not clinical observations. Its selected ECOTOX target rows concern mammals; they do not supply new crop-injury measurements.
- ChEBI source registry cross-references map sulfur to atomic and polysulfur entries and imidacloprid to unspecified and E-specific entries. Multiple forms remain separate candidates requiring review. No stereochemical or sulfur-form equivalence is assumed.
- Rhea's pH 7.3 mapping does not establish the pH of a user's field or spray. Reaction coefficients, directions, citations and source comments remain available; human and crop effects remain unknown unless another applicable source establishes them.
- PDP records preserve original concentration, LOD, annotation, quantitation, mean-result codes and units. ND/NP and below-quantification Q/QV values do not become measured zero or exact concentration points. Codebooks remain available. Farm treatments, preharvest growth effects and human harm cannot be inferred from monitoring alone.
- Existing qualified clinical, crop-residue, composition, metabolism and field-parameter tables are reused without pooling cohorts, expanding multiplicities into invented trials or transferring commercial formulation claims. Their original limits remain applicable.
- No new tested exact Product A + Product B outcome, safe-mixture verdict, human-risk score or complete product -> reaction -> affected fruit -> human outcome is established by these joins.

## Current verification (13 December 2026)

Full and separate sample outputs were rebuilt through the canonical notebook definitions using direct Python execution. All 41 linked CSVs and 29 extension CSVs match their SQLite tables/views; full/sample CSV hashes agree. Source-cell reconciliation checks all eleven ToxVal tables and preserves the original values and context. One existing undetermined human record receives a documented scope-only correction. The 196-test offline suite passes. Current kernel startup remains blocked by missing `wcwidth`; no current rendered-notebook acceptance is claimed. See `EDA/metadata/toxicology_extension_validation_2026-12-12.json` and the [extension findings](TOXICOLOGY_EXTENSION_FINDINGS.md).

## Initial verification (6 December 2026)

The full and separate sample-namespace notebook rebuilds executed successfully in real Python kernels; sample mode deliberately retains the complete reference graph. All 41 CSV tables match their SQLite tables row for row, and full/sample CSV hashes agree. SQLite integrity and foreign-key checks pass, covering 28 declared relationships; all 1,061 reused product-outcome references resolve to their named destination records. Censored monitoring results have no derived exact numeric concentration.

The offline suite passes 164 checks, including ten new regressions. All seventeen notebooks pass format validation and their 340 code cells compile. The changed helper's `reaction_health` and `product_chain` dependencies were rebuilt in sample/full modes; other notebook analyses were not re-executed in this pass. All 539 acquired raw files match their manifest hashes and sizes. Of the original 302 scientific CSVs, only two previously documented metadata changes differ from the older baseline; this pass changes none of those scientific results. No standalone chart files are generated.

Local audit records are under `EDA/metadata/linked_database_*_2026-12-06.json`. The final database remains a qualified research reference, not a validated clinical or farm-risk engine.
