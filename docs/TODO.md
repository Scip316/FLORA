# FLORA: current work

Updated: 13 December 2026.

## Target

Given Product A and Product B: identify disclosed ingredients, compare each identified substance with human-health evidence, check documented ingredient interactions, and trace supported crop/human effects. Follow products -> substances -> interactions -> growing food -> human health from planting through harvest. The [T1 contract](specifications/T1_FOOD_ASSESSMENT.md) defines the inputs, outputs and evidence limits.

## Verified evidence and implementation

| Area | Current coverage |
|---|---|
| Retail collection | 223 records from four public FairPrice categories plus three historical SKUs; paid-vendor and other-retailer completeness unverified |
| Integrated inventory | 67 non-seed retail records plus three reviewed formulations; 122 declarations and eight named reference CAS identities; crop-use suitability is not assumed |
| General product pairs | 2,415 distinct pairs; fifteen have conditional class/candidate context and eight have related biological evidence; exact commercial-pair outcomes unestablished |
| Health and crop cases | Sixteen qualified cases linked to nineteen product contexts; thirteen point-level fruit-residue records across two source contexts |
| Structured outcomes | Eight extraction units from seven acquired assets: 83 crop/region rows, 929 source-list entries, fifteen clinical observations, two animal endpoints, fourteen harvested-fruit/context records and fourteen fitted field parameters |
| Linked source datasets | Twenty-four acquired assets from CPDat, ToxRefDB, eleven selected ToxValDB source tables (1,346 endpoint/reference records), USDA PDP and Rhea/ChEBI; CSV and SQLite reference joins retain applicability limits |
| Health references | Original OpenFoodTox extraction: 105 document entities and 32 reference-family records; additional clinical/crop observations remain separate |
| Product/reaction database extension | 24 additional assets; APVMA external components, soil fate, source annotations and a 38,828-entry reaction/context catalogue with predictions labelled; [coverage](research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md) |
| Analysis delivery | Nineteen topic notebooks with inline charts, maintained Markdown findings and source-qualified selector queries |
| Quantitative prototype | Two bounded malathion/malaoxon assay-response models; no validated human-risk or farm recommendation model |

See the [integrated findings](research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md), [report index](research/reports/README.md) and [notebook guide](../EDA/README.md). Counts describe their stated source grain, not independent experiments or complete recipes.

## Next work

1. Resolve undisclosed compositions, forms, grades and product identity conflicts. Twenty-six non-seed compositions and all 159 seed-treatment identities remain unresolved; no ingredient borrowing across incompatible packs or formulations.
2. Review [linked dataset](research/reports/LINKED_DATASET_FINDINGS.md) identity/form candidates and extend source-qualified human/crop outcomes, preserving units, populations, censoring, repeated/extrapolated trial lists and source vintage. Acquire underlying records where summaries or abstracts leave important gaps.
3. Obtain applicable exact-formulation interaction measurements and conditions. Keep chemical products, physical restrictions and biological effects separate; resolve the metaldehyde/PBO test-material identity discrepancy.
4. Link actual preharvest applications and growing conditions to measured crop/part outcomes and relevant transformation products. Retail fruit identity does not establish treatment or residue exposure.
5. Establish applicable exposure/health-endpoint links and independent validation before assigning risk levels or prevention recommendations. Crop injury or composition changes alone do not establish human harm or benefit.

## Deferred capabilities

Product substitution needs comparable effectiveness and health evidence. T2 crop planning and the web interface follow supported T1 outputs. Post-harvest washing/storage/preparation are outside active T1 scenario inputs.
