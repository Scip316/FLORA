# T1: Product A/B, chemical interactions and health evidence

Updated: 6 December 2026. This is the current T1 contract.

## 1 Purpose

Support prevention during cultivation by investigating products -> substances -> interactions -> growing fruit/crops -> human health. Retain direct chemical/product and mixture health effects alongside the food-mediated pathway. The agricultural window is planting through harvest, inclusive.

### 1.1 Product A/B workflow

1. Identify the exact products, formulation/version and all source-disclosed ingredients. Preserve amounts, original units, chemical form, identifiers and undisclosed portions. A partial label is not a complete recipe.
2. Compare identified substances with applicable human-health evidence. Keep endpoint, route, dose, duration, population/species, evidence system, authority/date and uncertainty. Unresolved substances remain unresolved.
3. Check documented interactions between ingredients in A and B, including relevant coformulants and known transformation products. Record reactants/products or schematic status, source conditions, timing and evidence strength. Distinguish chemical conversion, physical incompatibility and biological interaction. Formula matching or co-occurrence does not establish a reaction.
4. Trace supported effects to growing fruit/crops and humans, both directly and through affected food. Keep plant injury, yield/composition changes, residues, exposure and clinical outcomes as different endpoints. Explain which links are established and which are unknown.

This workflow defines the research target. Current tools provide linked evidence queries and a general pair table; they do not exhaustively predict arbitrary reactions or provide a validated safe/unsafe verdict.

### 1.2 Current research direction and source policy

Use manufacturer labels/SDS and authoritative or primary scientific sources, retaining exact product/chemical identities, source dates, review depth and original fields. Published usage examples may supply explicitly sourced assumptions, never invented exposure defaults. Retail category placement is not evidence of edible-crop suitability. Unknown coformulants remain unknown, and nutrient guarantees do not identify molecular salts or free reactive oxides.

Keep human clinical, animal, cell, computational, authority-assessment and manufacturer-claim evidence separate. Handling-route references are not dietary thresholds. ADI, ARfD, AOEL and other values retain their original population, endpoint, units and purpose. Source restrictions and biological synergism are not themselves measured human harm or new chemical products.

Preserve source row/entity grain, censoring, actual zeros, missingness, repeated trial lists, crop extrapolation and cohort overlap. A source summary is not necessarily an independent experiment. Unsupported or incompatible comparisons return unknown with a reason. Source-specific uncertainty and contradictory findings remain visible.

## 2 Inputs and evidence records

### 2.1 Products and chemical records

Exact product IDs or names, manufacturer, market, pack/formulation/version and declared composition start lookup. Include CAS or other identifiers only when corroborated. Salts, ions, stereochemistry, material grade and purity may matter. An unresolved ingredient class must not be replaced with a convenient single compound.

| Evidence | Required context |
|---|---|
| Ingredient | Product/source identity, original name, quantity basis, resolved or ambiguous identity, undisclosed portions |
| Health finding | Substance, endpoint, evidence system, route, dose, units, duration, population/organism, result and limits |
| Interaction | Participants, products/equation or schematic status, medium, pH, temperature, concentration/ratio, light, time and source |
| Crop finding | Crop/cultivar, part, treatment/formulation, application context, stage, endpoint, measurement and source |
| Fruit-to-human link | Applicable measured residue/analyte basis, exposure and health-endpoint context; distinguish observed and assessed results |
| Provenance | Original source/URL, authority/version/date, row/page/section, acquisition/review status and hash where acquired |

### 2.2 Cultivation inputs

Crop/cultivar, plant part, farming method, location, soil/substrate, irrigation/water, temperature/light/weather, season, growth stage and product/application history. Application details include amount, quantity basis, dilution, method, frequency, timing and whether products were mixed or applied sequentially.

Exclude post-harvest washing, coatings, packaging, transport, storage, preparation and consumption behaviour as scenario factors. Washing is not a baseline. Source toxicology/exposure context remains necessary to interpret human-health evidence and does not add downstream farming inputs. Stage-unknown samples stay stage-unknown.

## 3 Expected outputs

A source-linked comparison of A and B: declared ingredients and gaps; individual substance health findings; documented ingredient-pair interactions and conditions; supported crop/human effects; uncertainty, contradictions and missing causal links. Distinguish tested commercial formulations, related substances/materials, class restrictions and unresolved cases.

The general combination table preserves every distinct inventory pair, including unknown pairs. More rows or missing adverse findings do not establish compatibility. Risk levels require an applicable exposure basis, a defined outcome and independent validation. No universal toxicity score or automatic reaction/harm prediction is implemented.

## 4 Current implementation

The [integrated notebook and findings](../research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md) cover 70 inventoried products: 67 non-seed retail records plus three reviewed formulations. They contain 122 declaration links, eight named reference CAS identities, all 2,415 distinct product pairs, 16 qualified cases and 19 product-context links. Complete formulations remain unknown. Seeds with undisclosed treatment identities are excluded from chemical pairing.

Structured extraction adds 83 crop/region summary rows, 929 source-list entries, fifteen clinical observations, two animal inhalation endpoints, fourteen harvested-fruit/context records, fourteen source-fitted field parameters and metabolism context. These counts have different grains; they are not combined into independent trial or patient totals. The thirteen point-level fruit-residue observations retain their separate source grain.

The [selector guide](../../T1_Pipeline/README.md) documents product declarations, individual health evidence, pair context and crop traces. The separate AChE prototype models a measured laboratory endpoint under its supported protocols. No validated cultivation-to-human-risk model is implemented. T2 and the web interface remain deferred.

## 5 Outstanding evidence

Resolve 26 non-seed compositions, undisclosed coformulants, exact forms/material grades and seed treatments. Acquire applicable exact-formulation pair measurements, matched preharvest application/fruit-part data and compatible human exposure/endpoint evidence. Retain unresolved source access and identity conflicts. The [work plan](../TODO.md) and [readiness report](../research/reports/DATA_READINESS.md) track the gaps.
