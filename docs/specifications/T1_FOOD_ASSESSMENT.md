# T1: chemical and human-health research

Updated: 2 December 2026. This specification separates the immediate research phase from later product/crop integration and the existing historical executable.

## 1 Purpose

Establish what the evidence says about individual chemicals, transformation products and mixtures affecting human health, including the conditions, magnitude and limits of those findings.

The chemical-health chain is **chemical -> human health**. Current bounded mapping also covers **product -> declared compounds**, **product-pair conditions** and **product -> growing-crop evidence**. The full **product -> chemicals -> crop/food -> human health** prediction chain remains to establish, supporting prevention during cultivation.

### 1.1 Immediate workflow

1. Identify each substance, preserving exact name, CAS/other identifiers, chemical form, molecular formula, structure and ambiguity.
2. Organise harmful, beneficial, unchanged and conflicting health findings by endpoint and test system.
3. Retain route, dose/concentration, units, duration, population/organism, effect size, uncertainty and source.
4. Record documented reactions, degradation, biological transformations and mixture responses with their conditions. Distinguish balanced equations, schematic pathways, model predictions and measured outcomes.
5. Conduct source-specific EDA on available, compatible records. Expose identity gaps, duplicate study exports, endpoint coverage and condition-dependent findings.
6. Develop a bounded algorithm or trained model only after its target, data suitability and validation are established. A .pkl file is a possible delivery format, not evidence of scientific validity.

### 1.2 Current research direction and source policy

Use acquired reference data and authoritative or primary sources with explicit review depth. Keep exact formulation/chemical species, source version, original fields and units. A reference row or flattened study-export row is not necessarily an independent experiment.

For the product layer, manufacturer labels supply declared composition. Published examples/videos can supply provisional usage assumptions if the URL, relevant passage/timestamp, original quantity basis and uncertainty are retained. User actual-use records, such assumptions and measured crop outcomes remain separate. Undisclosed coformulants remain unknown. A nutrient guarantee does not identify its molecular salts; an oil-spray restriction is not automatically applicable to every hydrocarbon solvent. Pair restrictions must retain exact products, partner identity/class, crop, concentration/pH/water context and mixture or sequential timing.

For health evidence, preserve human, animal, cell and computational evidence separately. An occupational inhalation reference cannot automatically become a dietary threshold. ADI, ARfD, AOEL and other values retain their endpoint, population, units and intended scope; do not average them into one universal toxicity score.

Chemical formula matches are identity evidence. Correlation, co-declaration, crop injury, precipitation, hazard classification and observed human illness are different outcomes. Missing interaction evidence means unknown.

## 2 Inputs and research records

### 2.1 Immediate chemical inputs

A chemical name or identifier starts lookup; unresolved names and multiple candidates need explicit review. Include species, salt/ion/form, purity or formulation context where known. A shared elemental formula cannot substitute for substance or species identity.

| Record | Required context |
|---|---|
| Chemical identity | Source ID, original name/identifiers, exact or ambiguous match, formula/structure source |
| Health finding | Chemical, endpoint, evidence/test system, route, dose, units, duration, result, source and limitations |
| Reference value | Authority/date, endpoint, type, species/population, original value/units and applicability |
| Transformation | Participants/products, equation or schematic status, mechanism, matrix, conditions, time, source and observed/predicted status |
| Mixture finding | Participants, concentrations/ratios, endpoint, conditions, reference model, observed result and uncertainty |
| Source provenance | Original file/URL, version/date, row/page/section, access/review depth and hash where acquired |

The broad research contract does not imply a universal health-risk engine. The separate [bounded AChE prototype](../research/reports/MALATHION_MALAOXON_FINDINGS.md) accepts an exact chemical CAS, deposited assay ID and molar assay concentration; it returns an assay-response estimate or unknown. It does not accept farm exposure as interchangeable with laboratory concentration.

### 2.2 Later cultivation inputs

Crop/cultivar, plant part, farming method, location, soil/substrate, irrigation/water, temperature/light/weather, season, growth stage and product/application history. Product identity includes formulation/version, amount, quantity basis, dilution, application method, frequency, timing and relevant combinations.

The agricultural window is **planting through harvest, inclusive**. Exclude post-harvest washing, coatings, packaging, transport, storage, cooking and consumption behaviour as scenario factors. Washing varies by product/method and is not a baseline. Health route/dose evidence remains necessary for interpreting potential consequences; it does not add downstream farming inputs.

The intended later interface lets the user select products and a crop, with sourced assumptions and optional actual-use details. It cannot infer missing exposure links from selection alone.

## 3 Expected outputs

A traceable chemical evidence profile: identity resolution, documented health endpoints under applicable conditions, supported transformation/mixture findings, contradictions, missing fields and explicit unknowns. Source citations and quantity bases accompany conclusions.

EDA should report coverage, missingness, duplicate/export grain, exact identity matches, compatible endpoint distributions and condition-specific relationships. Clusters and associations remain exploratory. Risk levels need a defined outcome, exposure basis, justified decision rule and validation; presence or hazard alone does not determine them.

## 4 Existing implementation and limits

The [product/compound/pair/crop EDA](../research/reports/PRODUCT_CHEMISTRY_FINDINGS.md) now maps the seven reviewed growing products, all 21 distinct pairs, seven conditional partner-class findings and eleven crop records. One original related-chemical field paper and one publisher abstract supply different evidence depths. Product/fruit rows supply identity context only; composition remains partial, pair verdicts remain unknown and no exact-product harvest outcome or risk prediction is inferred. New `products.py` commands expose these qualified maps separately from the historical assessment.

[assess.py](../../T1_Pipeline/assess.py) is an existing terminal/Excel **evidence-retrieval prototype** with limited declared-product-mass arithmetic. Its orange scenarios are post-harvest examples. It retrieves broad monitoring/reference evidence without enforcing the later cultivation boundary.

[Pre-harvest EDA](../research/reports/PREHARVEST_FINDINGS.md) adds catalogue/identity analysis, aqueous equations, formulation declarations and condition/hazard records. It does not supply a general reaction database or validated chemical-to-human health model.

The separate [retail catalogue pilot](../research/reports/RETAIL_CATALOGUE_FINDINGS.md) now supports selecting gardening inputs and fresh-fruit listings and comparing declared fruit attributes. Reviewed composition may link an exact product to chemical evidence. Retail fruit identity is not a measured farm/harvest sample: product application, crop-health effects, residues and human risk remain unknown unless compatible evidence is acquired. Retail preparation/storage text remains background and does not change the cultivation boundary.

[Formula snapshots and research notes](../research/chemical_health/README.md) support identity and pathway review. Formula exports are validated. The [first chemical-health coverage EDA](../research/reports/CHEMICAL_HEALTH_FINDINGS.md) preserves original study/reference fields, resolves source entities and critical-endpoint links, and retains two targeted source reviews. A separate [quantitative malathion/malaoxon case](../research/reports/MALATHION_MALAOXON_FINDINGS.md) now fits two bounded assay-response models from primary data. Human-risk interpretation and a validated T1 risk model remain pending.

The [existing data contract](../research/notes/T1_DATA_CONTRACT.md) remains the contract for the historical consolidation; this specification does not silently change its fields or source stages.

## 5 Completion evidence for the immediate phase

A bounded chemical/endpoint question has reviewed identity, source-linked health evidence and applicable route/dose/duration context. EDA reconciles source grain, missingness and findings. Any algorithm/model has a stated target, baseline, leakage-aware evaluation and documented limitations. Unsupported or incompatible cases return unknown with a reason.

Product-to-harvest integration, product substitution, T2 and the web interface remain later work. See [current status and pending work](../TODO.md).
