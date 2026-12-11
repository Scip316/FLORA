# Pre-harvest research inventories

Scope reviewed: 6 December 2026. These source records support current Product A/B, substance, interaction and crop/health research from planting through harvest. Original source dates and measured findings retain their meaning; records do not provide complete recipes, universal risk scores or current-use authorisation.

| Inventory | Grain and role |
|---|---|
| [Source review](../catalogues/preharvest_source_review.csv) | One reviewed source/resource; overlaps earlier catalogues and distinguishes acquired snapshots from discovery. |
| [Product records](../../data/catalogues/preharvest_products.csv) | One exact manufacturer formulation/label snapshot, with market and use restrictions. |
| [Declared ingredients](../../data/catalogues/preharvest_ingredients.csv) | One label declaration; nutrient fractions, molecular ingredients and undisclosed remainders stay distinct. |
| [Hazard records](preharvest_hazards.csv) | One source-specific route/endpoint warning or reference; not a universal harmful/safe flag. |
| [Interaction records](preharvest_interactions.csv) | One condition-specific finding; general/citrus restrictions are separate records, not independent experiments. |
| [Acquisition plan](../acquisition/preharvest_source_plan.csv) | Expected assets, explicit routes, source-identity markers and request user agent where needed. |
| [Acquisition manifest](../acquisition/preharvest_source_manifest.csv) | Current outcome per asset with path, hash, byte count and errors; separate from earlier batches. |

Original source snapshots are under `data/raw/preharvest/`. Generated complete tables, provenance and validation are under `data/derived/T1/preharvest/`, with separate sample outputs. The workbook previews long tables and points to complete CSVs. Reproduce with the [download guide](../../downloads/README.md) and [EDA guide](../../EDA/README.md).

The [findings report](../../docs/research/reports/PREHARVEST_FINDINGS.md) documents coverage, equations, quality exceptions and next evidence needs. Keep source identifiers, original units, conditions, quantities and uncertainty. Missing evidence stays unknown; washing is not a baseline.
