# Source inventories and research records

Repository status reviewed: 4 December 2026.

Current focus: products -> substances -> interactions -> growing food -> human health. The [integrated findings](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md), [T1 specification](../docs/specifications/T1_FOOD_ASSESSMENT.md) and [work plan](../docs/TODO.md) identify delivered evidence and remaining gaps.

| Folder | Role |
|---|---|
| catalogues/ | Database/literature discovery, crop coverage, source reviews and Excel navigation |
| acquisition/ | Source plans, access checks, separate acquisition manifests and dated relocation records |
| notes/ | Structured pathway, hazard, interaction, lifecycle and historical orange-study records |
| hypotheses/ | Historical 140-question concentration/mixture EDA register and results |
| [papers/](papers/README.md) | Supplied documents with original filenames/content |

## Chemical-health records

- [Reaction/health/food claims](notes/reaction_health_evidence.csv), [numeric observations](notes/reaction_health_observations.csv), [health reference values](notes/reaction_health_reference_values.csv), [source reviews](catalogues/reaction_health_source_review.csv), [pair searches](catalogues/reaction_health_pair_searches.csv) and [four exact-CAS targets](acquisition/reaction_health_targets.csv). The separate [plan](acquisition/reaction_health_source_plan.csv) and [manifest](acquisition/reaction_health_source_manifest.csv) retain 21 acquired assets and nine failed routes. [Findings](../docs/research/reports/REACTION_HEALTH_FOOD_FINDINGS.md) distinguish complete bounded inventory from incomplete scientific coverage.
- [18 chemistry source reviews](catalogues/chemistry_source_review.csv).
- [Ten formation/entry pathway notes](notes/chemistry_formation_pathways.csv).
- [15 chemical targets](acquisition/chemistry_formula_targets.csv) and [30-asset property/synonym manifest](acquisition/chemistry_formula_manifest.csv).
- [Malathion/malaoxon evidence](notes/malathion_case_evidence.csv) and [reference context](notes/malathion_reference_context.csv), with separate [case acquisition manifest](acquisition/chemical_health_case_manifest.csv).
- [Earlier chemical-food study notes](notes/chemical_food_notes.csv), retaining source-specific scope.
- [Pre-harvest hazard/condition guide](notes/PREHARVEST_RESEARCH.md).

The notebook exporter and complete source/pathway research tables are maintained in this repository. Formula exports and the first [chemical-health coverage EDA](../docs/research/reports/CHEMICAL_HEALTH_FINDINGS.md) are validated. [Targeted health-endpoint reviews](notes/health_endpoint_reviews.csv) retain original-source context and interpretation limits. Source access/review depth and failed dataset routes remain explicit.

## Acquisition and reproducibility

The [expanded retail category scope](acquisition/retail_collection_categories.csv), [finite source plan](acquisition/retail_collection_plan.csv) and [manifest](acquisition/retail_collection_manifest.csv) support the [4 December collection](../docs/research/reports/RETAIL_COLLECTION_FINDINGS.md). All 223 exposed current-category SKUs reconcile over twelve pages; the three historical pilot additions do not inflate that count. Manufacturer sources, failed discovery probes and exact product detail records remain separate source assets. This does not establish the supplied vendor service's authenticated NTUC inventory or a complete molecular recipe for every product.

Product mapping uses a separate [chemistry/crop source plan](acquisition/product_chemistry_source_plan.csv), [manifest](acquisition/product_chemistry_source_manifest.csv), [additional chemical-stability rule](notes/product_chemistry_rules.csv) and [eleven crop-evidence records](notes/product_crop_effects.csv). Existing six pre-harvest interaction records are referenced rather than copied. Full paper, publisher abstract, product claims and historical label precautions retain distinct evidence types; failed and alternate routes remain explicit.

The separate retail [source plan](acquisition/retail_source_plan.csv) and [manifest](acquisition/retail_source_manifest.csv) preserve twelve HTML snapshots, including two unsuccessful numeric-route product probes. Seven usable retail listings support the [input/fruit pilot](../docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md). Manufacturer declarations and retail listings retain distinct source identities; no fruit growing history or measured residue is inferred.

[Original acquisition manifest](acquisition/acquisition_manifest.csv), [pre-harvest manifest](acquisition/preharvest_source_manifest.csv), [chemistry manifest](acquisition/chemistry_formula_manifest.csv) and the [orange source manifest](../data/catalogues/manufacturer_source_manifest.csv) describe separate batches. The [AChE case plan](acquisition/chemical_health_case_plan.csv) defines 12 required assets plus two optional assessment-PDF routes with explicit access failures. Discovery-time access descriptions are historical; manifests establish local acquisition status.

Original downloads remain in data/raw/; curated manufacturer declarations in data/catalogues/; acquisition scripts in downloads/; topic analysis notebooks and generated outputs in EDA/. Preserve source hashes, units, reporting qualifiers, licences and study identity. Related versions/alternate formats are not independent studies.

Use the [download guide](../downloads/README.md) and [EDA guide](../EDA/README.md) for commands and dependencies. The [maintained findings](../docs/research/reports/README.md) preserve correlation and source-evidence tracking. Dated relocation/review CSVs in acquisition/ are provenance snapshots, not the current file inventory.

Current crop evidence integration covers planting through harvest. Post-harvest records remain background and washing is not a baseline. No source stage is changed by moving documentation.

## Current product-to-fruit-to-health chain

The [database review](catalogues/product_chain_database_review.csv), [additional identity checks](notes/product_chain_identity_links.csv), [substance reporting roles](notes/product_chain_substance_roles.csv) and [qualified chain evidence](notes/product_chain_evidence.csv) support all five current research questions. [Fruit contexts](notes/product_chain_fruit_contexts.csv) and [observations](notes/product_chain_fruit_observations.csv) retain tissue, analyte, time, formulation and nondetect qualifiers. Twelve rows represent one newly transcribed trial, not twelve independent trials. Its [web-only source review](catalogues/product_chain_web_source_review.csv) explicitly records the unavailable local original. Source acquisition has a separate plan/manifest. [Integrated findings](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md).

The [follow-up review inventory](catalogues/product_chain_followup_review.csv) records ten new routes (eight acquired, two failed), a web-only salicylic-acid study and unresolved Antslayer/metaldehyde-PBO identity searches. Nine cases were appended to the existing chain evidence, plus one tomato residue context/observation. Human cohorts retain overlap and formulation uncertainty; crop-quality changes do not become health benefits.

The [outcome extraction plan](catalogues/product_chain_outcome_extraction_plan.csv) identifies eight source units, table selectors, dimensions and scope. The [human outcome review](notes/product_chain_human_outcomes_review.csv) records fifteen narrative values with populations, original units, short source anchors and cohort-overlap IDs. All original scientific source bytes and earlier curated rows are retained; canonical extraction code and inline EDA remain in `product_chain`. [Structured findings](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md#structured-outcome-extraction-6-december-2026).

## Linked database acquisition

The [linked source plan](acquisition/linked_database_source_plan.csv), [manifest](acquisition/linked_database_source_manifest.csv) and [dataset review](catalogues/linked_database_review.csv) track eighteen acquired machine-readable assets from CPDat, ToxRefDB, selected ToxValDB sources, USDA PDP and Rhea/ChEBI. These supersede discovery-time acquisition status for these specific files without rewriting historical catalogue snapshots. The [linked findings](../docs/research/reports/LINKED_DATASET_FINDINGS.md) document actual CSV/SQLite outputs, identifiers, conditional species mappings and limits.
