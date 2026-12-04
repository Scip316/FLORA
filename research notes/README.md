# Source inventories and research records

Repository status reviewed: 2 December 2026.

Immediate focus: [chemicals -> human health](../docs/research/chemical_health/README.md). Current requirements live in the [T1 specification](../docs/specifications/T1_FOOD_ASSESSMENT.md); progress and gaps live in the [work plan](../docs/TODO.md).

| Folder | Role |
|---|---|
| catalogues/ | Database/literature discovery, crop coverage, source reviews and Excel navigation |
| acquisition/ | Source plans, access checks, separate acquisition manifests and dated relocation records |
| notes/ | Structured pathway, hazard, interaction, lifecycle and historical orange-study records |
| hypotheses/ | Historical 140-question concentration/mixture EDA register and results |
| [papers/](papers/README.md) | Supplied documents with original filenames/content |

## Chemical-health records

- [18 chemistry source reviews](catalogues/chemistry_source_review.csv).
- [Ten formation/entry pathway notes](notes/chemistry_formation_pathways.csv).
- [15 chemical targets](acquisition/chemistry_formula_targets.csv) and [30-asset property/synonym manifest](acquisition/chemistry_formula_manifest.csv).
- [Malathion/malaoxon evidence](notes/malathion_case_evidence.csv) and [reference context](notes/malathion_reference_context.csv), with separate [case acquisition manifest](acquisition/chemical_health_case_manifest.csv).
- [Earlier chemical-food study notes](notes/chemical_food_notes.csv), retaining source-specific scope.
- [Pre-harvest hazard/condition guide](notes/PREHARVEST_RESEARCH.md).

The notebook exporter and complete source/pathway research tables are maintained in this repository. Formula exports and the first [chemical-health coverage EDA](../docs/research/reports/CHEMICAL_HEALTH_FINDINGS.md) are validated. [Targeted health-endpoint reviews](notes/health_endpoint_reviews.csv) retain original-source context and interpretation limits. Source access/review depth and failed dataset routes remain explicit.

## Acquisition and reproducibility

Product mapping uses a separate [chemistry/crop source plan](acquisition/product_chemistry_source_plan.csv), [manifest](acquisition/product_chemistry_source_manifest.csv), [additional chemical-stability rule](notes/product_chemistry_rules.csv) and [eleven crop-evidence records](notes/product_crop_effects.csv). Existing six pre-harvest interaction records are referenced rather than copied. Full paper, publisher abstract, product claims and historical label precautions retain distinct evidence types; failed and alternate routes remain explicit.

The separate retail [source plan](acquisition/retail_source_plan.csv) and [manifest](acquisition/retail_source_manifest.csv) preserve twelve HTML snapshots, including two unsuccessful numeric-route product probes. Seven usable retail listings support the [input/fruit pilot](../docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md). Manufacturer declarations and retail listings retain distinct source identities; no fruit growing history or measured residue is inferred.

[Original acquisition manifest](acquisition/acquisition_manifest.csv), [pre-harvest manifest](acquisition/preharvest_source_manifest.csv), [chemistry manifest](acquisition/chemistry_formula_manifest.csv) and the [orange source manifest](../data/catalogues/manufacturer_source_manifest.csv) describe separate batches. The [AChE case plan](acquisition/chemical_health_case_plan.csv) defines 12 required assets plus two optional assessment-PDF routes with explicit access failures. Discovery-time access descriptions are historical; manifests establish local acquisition status.

Original downloads remain in data/raw/; curated manufacturer declarations in data/catalogues/; acquisition scripts in downloads/; topic analysis notebooks and generated outputs in EDA/. Preserve source hashes, units, reporting qualifiers, licences and study identity. Related versions/alternate formats are not independent studies.

Use the [download guide](../downloads/README.md) and [EDA guide](../EDA/README.md) for commands and dependencies. The [maintained findings](../docs/research/reports/README.md) preserve correlation and source-evidence tracking. Dated relocation/review CSVs in acquisition/ are provenance snapshots, not the current file inventory.

Later crop integration covers planting through harvest. Post-harvest records remain background and washing is not a baseline. No source stage is changed by moving documentation.
