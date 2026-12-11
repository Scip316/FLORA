# Project FLORA

Updated: 6 December 2026.

FLORA is an agricultural research and decision-support project. T1 follows products, declared substances, chemical/biological interactions, growing food and human-health consequences. The integrated evidence map is implemented; matched preventive predictions remain to validate. T2 is deferred crop planning.

## Immediate research goal

Given Product A and Product B, identify disclosed ingredients and gaps, compare substance health evidence, check documented ingredient interactions, then trace supported crop and human effects. Follow the full product -> substances -> interactions -> growing food -> human-health chain. The [T1 contract](specifications/T1_FOOD_ASSESSMENT.md) is authoritative; current tools retrieve linked evidence rather than validated arbitrary-mixture risk predictions.

The [integrated pass](research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md) covers all 67 collected non-seed retail products plus three reviewed formulations, 122 declaration links and all 2,415 product pairs. Eight named reference CAS identities support endpoint lookup. The earlier four-chemical/six-pair review is retained as supporting evidence, with animal/cell biology distinct from chemical transformations and exact commercial-mixture outcomes.

A molecular formula identifies composition; it does not predict toxicity, reaction conditions or exposure. Correlation and shared product ingredients do not establish a causal reaction or human-health outcome. Hazard evidence is interpreted under its tested conditions.

## Product and crop integration

The current research chain is products -> ingredients/contaminants -> crop uptake, transformation or accumulation -> harvest outcomes -> relevant human-health evidence. Support prevention during cultivation using compatible observations and explicit assumptions.

The agricultural assessment window is planting through harvest, inclusive. Cultivation records include crop/cultivar and part, farming method, location, soil/substrate, water, weather, growth stage and product/application history. Exclude post-harvest washing, transport, storage, packaging, preparation and consumption behaviour as scenario factors. Health-reference route and dose still matter when interpreting evidence. Washing is not a standard baseline.

Manufacturer labels identify declared composition and formulation versions. Traceable published examples or videos may provide provisional usage assumptions, with URLs, passages/timestamps, original units and uncertainty. Such examples are not observed farm averages, measured food residues or validated exposure defaults.

## Existing implementation

The [product-chain notebook and selector](research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md) join the expanded inventory, partial declarations, original OpenFoodTox endpoints/references, conditional product-pair context and fruit evidence. A source-reviewed malathion citrus field trial retains 12 parent/metabolite/tissue records as one trial, with its historical dietary assessment and different formulation. No selected retail fruit is assigned that treatment.

The [reaction/health/food review](research/reports/REACTION_HEALTH_FOOD_FINDINGS.md) adds four partial health profiles, all six distinct resolved-chemical pairs and source-qualified growing-food findings. Twenty-seven claim rows retain evidence systems and conditions. Three pairs have nonhuman biological evidence; an additional snail named-pair record has an unresolved CAS discrepancy. No pair-specific chemical product, direct human pair outcome or harvest-food pair outcome is established. The notebook accounts for all 113 retail declaration links while preserving unresolved ingredient forms.

The [expanded collection](research/reports/RETAIL_COLLECTION_FINDINGS.md) reconciles 223 public FairPrice category listings, retains three historical pilot additions and links 113 declarations to 41 products. Fifteen manufacturer label images were reviewed alongside source text. All complete formulations remain unknown; identity/pack conflicts block borrowing. The paid vendor dataset and Cold Storage/Giant farming feeds are not verified. The existing seven-product interaction/crop pass retains its own scope and does not inherit unsupported pair verdicts for the larger catalogue.

The [product-chemistry notebook and CLI](research/reports/PRODUCT_CHEMISTRY_FINDINGS.md) map seven growing products to partial declarations, all 21 product pairs and source-qualified crop effects. Class restrictions, mechanisms and claims remain distinct from tested pairs and exact-product outcomes. Related field evidence for calcium nitrate on navel oranges and a banana/malathion publisher abstract do not identify the treatment or residues of a selected retail fruit.

A separate [malathion/malaoxon case](research/reports/MALATHION_MALAOXON_FINDINGS.md) now provides quantitative human AChE assay EDA and two bounded assay-response models with a terminal interface. These are laboratory-response prototypes, not human-health risk or cultivation recommendation engines.

The [retail input/fruit pilot](research/reports/RETAIL_CATALOGUE_FINDINGS.md) adds seven selectable listings (four growing inputs and three fruits), reviewed partial declarations and fruit attribute comparisons. The manufacturer-backed maldison/malathion identity link reaches chemical evidence; matched applications, plant-health measurements, harvest residues and human-risk outcomes remain missing. Retail storage/preparation and dietary claims are source background, not cultivation or safety defaults.

The [current research guide](research/chemical_health/README.md), [readiness assessment](research/reports/DATA_READINESS.md) and [work plan](TODO.md) distinguish acquired sources, completed analyses and gaps. Scientific findings and correlation records are maintained in the [findings index](research/reports/README.md); obsolete plans and chronological setup logs have been removed.

## Deferred capabilities

Product comparisons need evidence for both effectiveness and applicable health outcomes; less evidence is not evidence of a safer substitute. T2 may later plan three growing cycles using agronomic constraints, available products and supported T1 findings. A web interface follows validated terminal workflows. Database, UI, optimisation and model-format choices remain deferred until their inputs and tasks are established.

See the [T1 contract](specifications/T1_FOOD_ASSESSMENT.md) and [deferred T2 proposal](specifications/T2_PLANT_PLANNING.md).
