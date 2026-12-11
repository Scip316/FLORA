# Chemicals -> human health

Repository status reviewed: 6 December 2026.

T1 follows the [Product A/B comparison contract](../../specifications/T1_FOOD_ASSESSMENT.md): disclosed ingredients -> substance health evidence -> documented interactions -> supported crop/human consequences. The integrated inventory and structured outcome extraction are in the [current findings](../reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md). Earlier chemical and assay studies remain bounded supporting evidence; exact-product and fruit-to-human causal predictions remain unvalidated.

## Start here

| Resource | Contents |
|---|---|
| [Product, fruit and health chain](../reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md) | Current integrated EDA, general combination table, original endpoint/reference extraction and fruit-to-human evidence gaps |
| [Reactions, health and growing food](../reports/REACTION_HEALTH_FOOD_FINDINGS.md) | Current four-profile/six-pair EDA, condition-dependent transformations, food effects, named-pair identity discrepancy and source-access limits |
| [T1 research contract](../../specifications/T1_FOOD_ASSESSMENT.md) | Inputs, evidence context and expected outputs |
| [Formula and formation research](CHEMISTRY_FORMULA_RESEARCH.md) | Validated formula exports, formation records and identity gaps |
| [Chemical-health EDA](../reports/CHEMICAL_HEALTH_FINDINGS.md) | 15-target evidence coverage, context gaps and targeted source reviews |
| [Malathion/malaoxon quantitative case](../reports/MALATHION_MALAOXON_FINDINGS.md) | 832 compatible observations, source conditions, model limits and terminal examples |
| [Earlier chemical-food-health review](chemical_food_health.md) | Dated pathway/source review; downstream food-contact and processing sections are background |
| [Health endpoints topic](../topics/t06_cells_genetics_health.md) | Cellular, genetic, organ and human evidence |
| [Exposure/metabolism topic](../topics/t05_human_exposure_metabolism.md) | Route, dose, duration, internal exposure and evidence limits |
| [Mixtures/transformations topic](../topics/t03_mixtures_transformations.md) | Reactions, incompatibility and joint biological effects as distinct outcomes |
| [Readiness](../reports/DATA_READINESS.md) | Available evidence and unresolved links |

## Existing records

[Chemistry source reviews](<../../../research notes/catalogues/chemistry_source_review.csv>) retain 18 sources and their review/access limits. [Formation-pathway notes](<../../../research notes/notes/chemistry_formation_pathways.csv>) retain ten records covering chemical transformation, microbial/plant/fungal biosynthesis, contamination entry and uptake. They are qualitative research records, not a kinetic model or harmonised toxicity dataset.

The [PubChem targets](<../../../research notes/acquisition/chemistry_formula_targets.csv>) and [30-asset manifest](<../../../research notes/acquisition/chemistry_formula_manifest.csv>) describe the bounded 15-substance acquisition. The [formula exporter](../../../EDA/notebooks/chemical_health/01_chemical_identity.ipynb) now has validated outputs: 7,890 reference rows, 15 CAS-corroborated PubChem candidates and 464 pesticide-code coverage records. The [health-evidence builder](../../../EDA/notebooks/chemical_health/02_health_evidence.ipynb) adds raw-source-preserving document/reference views and [two targeted endpoint reviews](<../../../research notes/notes/health_endpoint_reviews.csv>).

Existing [pre-harvest hazards and conditions](<../../../research notes/notes/PREHARVEST_RESEARCH.md>) are supporting records. Their handling-route hazards, plant-injury cautions and aqueous equations do not automatically describe consumer health risk.

## Next analysis

For each chemical, review source-linked endpoints, affected systems/mechanisms, acute and repeated-exposure context, route, dose, duration and evidence system. For each pair, maintain separate fields for chemical transformations/products and joint biological effects, with source conditions and uncertainty. Treat physical incompatibilities separately too. Relevant transformation products extend the case evidence without being counted as original retail ingredients. Record unknown and contradictory results explicitly; reaction occurrence, hazard and real-world human risk require different evidence. Collect physical/chemical properties where they help interpret these questions.

The first coverage EDA and a [quantitative malathion/malaoxon AChE case](../reports/MALATHION_MALAOXON_FINDINGS.md) are complete. The case adds 832 compatible dose-response observations, 36 separate follow-up potency rows, six qualified evidence records, current EU/JMPR reference context and two assay-response models. These are in-vitro endpoint models. Next obtain independent assay/study replication, resolve impurity/protocol gaps, and establish applicable exposure/internal-dose and clinical-outcome links before human-risk prediction. Formula strings, reference-value coverage, residue correlations and fitted groups do not by themselves quantify harm.

Product/crop evidence covers planting through harvest. Washing and other post-harvest factors are excluded as farming scenario inputs. See [current work](../../TODO.md) for delivery order.

[Linked datasets and SQL examples](../reports/LINKED_DATASET_FINDINGS.md) add acquired product composition, toxicology, residue monitoring and biochemical reaction files. The canonical implementation is the linked-datasets topic notebook; endpoint and identity provenance remain separate from exposure and causal claims.
