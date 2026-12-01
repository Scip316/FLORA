# Source inventories and research records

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
- [Earlier chemical-food study notes](notes/chemical_food_notes.csv), retaining source-specific scope.
- [Pre-harvest hazard/condition guide](notes/PREHARVEST_RESEARCH.md).

The exporter and two complete research tables were recovered from staged files. Formula exports and the first [chemical-health coverage EDA](../docs/research/reports/CHEMICAL_HEALTH_EDA_2026-12-01.md) are validated. [Targeted health-endpoint reviews](notes/health_endpoint_reviews.csv) retain original-source context and interpretation limits. Source access/review depth and failed dataset routes remain explicit.

## Acquisition and reproducibility

[Original acquisition manifest](acquisition/acquisition_manifest.csv), [pre-harvest manifest](acquisition/preharvest_source_manifest.csv), [chemistry manifest](acquisition/chemistry_formula_manifest.csv) and the [orange source manifest](../data/catalogues/manufacturer_source_manifest.csv) describe separate batches. Discovery-time access descriptions are historical; manifests establish local acquisition status.

Original downloads remain in data/raw/; curated manufacturer declarations in data/catalogues/; acquisition scripts in downloads/; analysis scripts and generated outputs in EDA/. Preserve source hashes, units, reporting qualifiers, licences and study identity. Related versions/alternate formats are not independent studies.

Use the [download guide](../downloads/README.md) and [EDA guide](../EDA/README.md) for commands and dependencies. [Current reports](../docs/research/reports/README.md) and the [dated archive](../docs/archive/README.md) distinguish present readiness from completed earlier analyses. The [cleanup audit](../docs/maintenance/README.md) records the new documentation locations.

Later crop integration covers planting through harvest. Post-harvest records remain background and washing is not a baseline. No source stage is changed by moving documentation.
