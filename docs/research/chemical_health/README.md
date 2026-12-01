# Chemicals -> human health

This is the immediate T1 research focus. Establish chemical identity and applicable health evidence before connecting products to crop/food outcomes.

## Start here

| Resource | Contents |
|---|---|
| [T1 research contract](../../specifications/T1_FOOD_ASSESSMENT.md) | Inputs, evidence context and expected outputs |
| [Formula and formation research](CHEMISTRY_FORMULA_RESEARCH.md) | Acquired formula sources, recovered records and remaining validation |
| [Earlier chemical-food-health review](chemical_food_health.md) | Dated pathway/source review; downstream food-contact and processing sections are background |
| [Health endpoints topic](../topics/t06_cells_genetics_health.md) | Cellular, genetic, organ and human evidence |
| [Exposure/metabolism topic](../topics/t05_human_exposure_metabolism.md) | Route, dose, duration, internal exposure and evidence limits |
| [Mixtures/transformations topic](../topics/t03_mixtures_transformations.md) | Reactions, incompatibility and joint biological effects as distinct outcomes |
| [Readiness](../reports/DATA_READINESS.md) | Available evidence and unresolved links |

## Existing records

[Chemistry source reviews](<../../../research notes/catalogues/chemistry_source_review.csv>) retain 18 sources and their review/access limits. [Formation-pathway notes](<../../../research notes/notes/chemistry_formation_pathways.csv>) retain ten records covering chemical transformation, microbial/plant/fungal biosynthesis, contamination entry and uptake. They are qualitative research records, not a kinetic model or harmonised toxicity dataset.

The [PubChem targets](<../../../research notes/acquisition/chemistry_formula_targets.csv>) and [30-asset manifest](<../../../research notes/acquisition/chemistry_formula_manifest.csv>) describe the bounded 15-substance acquisition. The [formula exporter](../../../EDA/scripts/chemistry_formulas.py) was recovered from a complete staged file; its generated outputs still need verification.

Existing [pre-harvest hazards and conditions](<../../../research notes/notes/PREHARVEST_RESEARCH.md>) are supporting records. Their handling-route hazards, plant-injury cautions and aqueous equations do not automatically describe consumer health risk.

## Next analysis

Resolve identities and source conflicts; extract endpoint, route, dose, duration and test-system context; reconcile source/study grain; then conduct a bounded chemical-to-health EDA. Formula strings, reference-value coverage, residue correlations and fitted groups do not by themselves quantify harm.

Later product/crop integration covers planting through harvest. Washing and other post-harvest factors are excluded as farming scenario inputs. See [current work](../../TODO.md) for delivery order.
