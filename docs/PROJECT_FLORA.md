# Project FLORA

Updated: 2 December 2026.

FLORA is an agricultural research and decision-support project. T1 investigates chemicals and potential human-health effects, with bounded product/compound/pair/crop evidence maps now implemented. Matched preventive cultivation predictions remain to validate. T2 is a deferred crop-planning workstream.

## Immediate research goal

Build a traceable **chemical -> human-health** evidence base before attempting the full product-to-food chain. For each substance, establish exact identity and structure, relevant health endpoints, exposure route, dose, duration, population or test system, source and uncertainty. Investigate transformation products and combined biological effects where applicable evidence exists.

A molecular formula identifies composition; it does not predict toxicity, reaction conditions or exposure. Correlation and shared product ingredients do not establish a causal reaction or human-health outcome. Hazard evidence is interpreted under its tested conditions.

## Later product and crop integration

The intended chain is products -> ingredients/contaminants -> crop uptake, transformation or accumulation -> harvest outcomes -> relevant human-health evidence. Support prevention during cultivation using compatible observations and explicit assumptions.

The agricultural assessment window is planting through harvest, inclusive. Future inputs include crop/cultivar and part, farming method, location, soil/substrate, water, weather, growth stage and product/application history. Exclude post-harvest washing, transport, storage, packaging, preparation and consumption behaviour as scenario factors. Health-reference route and dose still matter when interpreting evidence. Washing is not a standard baseline.

Manufacturer labels identify declared composition and formulation versions. Traceable published examples or videos may provide provisional usage assumptions, with URLs, passages/timestamps, original units and uncertainty. Such examples are not observed farm averages, measured food residues or validated exposure defaults.

## Existing implementation

The [product-chemistry notebook and CLI](research/reports/PRODUCT_CHEMISTRY_FINDINGS.md) map seven growing products to partial declarations, all 21 product pairs and source-qualified crop effects. Class restrictions, mechanisms and claims remain distinct from tested pairs and exact-product outcomes. Related field evidence for calcium nitrate on navel oranges and a banana/malathion publisher abstract do not identify the treatment or residues of a selected retail fruit.

The [T1 executable](../T1_Pipeline/README.md) retrieves source-linked evidence and performs limited declared-ingredient mass arithmetic. Its orange scenarios are post-harvest and remain historical demonstrations. It does not enforce the future pre-harvest scenario boundary or predict health risk.

A separate [malathion/malaoxon case](research/reports/MALATHION_MALAOXON_FINDINGS.md) now provides quantitative human AChE assay EDA and two bounded assay-response models with a terminal interface. These are laboratory-response prototypes, not human-health risk or cultivation recommendation engines.

The [retail input/fruit pilot](research/reports/RETAIL_CATALOGUE_FINDINGS.md) adds seven selectable listings (four growing inputs and three fruits), reviewed partial declarations and fruit attribute comparisons. The manufacturer-backed maldison/malathion identity link reaches chemical evidence; matched applications, plant-health measurements, harvest residues and human-risk outcomes remain missing. Retail storage/preparation and dietary claims are source background, not cultivation or safety defaults.

The [current research guide](research/chemical_health/README.md), [readiness assessment](research/reports/DATA_READINESS.md) and [work plan](TODO.md) distinguish acquired sources, completed analyses and gaps. Scientific findings and correlation records are maintained in the [findings index](research/reports/README.md); obsolete plans and chronological setup logs have been removed.

## Deferred capabilities

Product comparisons need evidence for both effectiveness and applicable health outcomes; less evidence is not evidence of a safer substitute. T2 may later plan three growing cycles using agronomic constraints, available products and supported T1 findings. A web interface follows validated terminal workflows. Database, UI, optimisation and model-format choices remain deferred until their inputs and tasks are established.

See the [T1 contract](specifications/T1_FOOD_ASSESSMENT.md) and [deferred T2 proposal](specifications/T2_PLANT_PLANNING.md).
