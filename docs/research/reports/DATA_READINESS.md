# Data readiness and gaps

Updated: 6 December 2026. Current focus: **products, substances, interactions, growing food and human-health consequences**.

## Product A/B capability

The current workflow retrieves disclosed ingredients, applicable substance health evidence, documented pair/context findings and supported crop/human links. Complete recipes, exhaustive reactions and validated safe/unsafe predictions remain unavailable. See the [T1 contract](../../specifications/T1_FOOD_ASSESSMENT.md).

## Available evidence

| Evidence | What it supports | Limit |
|---|---|---|
| Structured chemical outcomes | 83 crop/region rows, 929 source-list entries, fifteen clinical observations, two animal endpoints and separate harvested-fruit/model records | Repeated/extrapolated trial lists and overlapping cohorts are not independent samples; no exact retail-product or causal risk result |
| [Integrated product/fruit/health chain](PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md) | 70 products, 122 declarations, eight named reference CAS identities, 2,415 combination rows, original endpoint/reference records and source-qualified fruit-to-human links | No exact commercial-mixture outcome or complete causal product-to-human prediction; formulations, application and exposure remain incomplete |
| [Reaction/health/food pass](REACTION_HEALTH_FOOD_FINDINGS.md) | All 113 declaration links accounted for; four partial chemical-health profiles, six pair rows, 27 claims and seven source-specific numeric observations | Three pairs have nonhuman biological evidence; one named-pair identity discrepancy; no established binary chemical products, direct human pair outcomes, food-pair outcomes or risk score |
| Original 52-file / 27-source batch and completed EDA | Source-specific product, monitoring, crop and toxicology exploration | Heterogeneous tables and alternate formats are not independent experiments |
| DB005/OpenFoodTox | Identity, formula/structure and health-reference/study fields | Export rows repeat entities; reference values need endpoint/route/unit review |
| NIEHS ICE and other retained toxicology sources | Endpoint-specific and ADME context | Assay/cell/animal results are not interchangeable with human clinical outcomes |
| PubChem snapshots | Formula/structure lookup for 15 targets | Validated identity export; formulas alone do not establish harm |
| [First chemical-health EDA](CHEMICAL_HEALTH_FINDINGS.md) | 97 document entities, 51 reference-family records, two targeted endpoint reviews and context coverage | Heterogeneous reference/study records; no causal correlation or risk labels |
| [Quantitative malathion/malaoxon case](MALATHION_MALAOXON_FINDINGS.md) | 832 compatible AChE observations, 36 follow-up potency rows, six evidence records, four authority-specific reference values and two assay models | Internal SID validation only; no clinical or crop-exposure linkage; unresolved source fields retained |
| Maintained 18-source review and ten pathway notes | Source-linked formation, entry and health-relevance research | Qualitative mechanisms, not a measured dose-response table |
| [Pre-harvest EDA](PREHARVEST_FINDINGS.md) | Product declarations, identity gaps, 252 aqueous/phase equations and six condition records | Not a general farming-mixture reaction or risk dataset |
| Maintained monitoring/hypothesis findings | Residue occurrence, exploratory associations and reporting-state analysis | Unknown treatment stage and missing application/exposure links prevent causal attribution |
| [Expanded retail collection](RETAIL_COLLECTION_FINDINGS.md) | All 223 listings exposed in four named public guest categories plus three historical SKUs; 113 declarations linked to 41 products, fifteen label images reviewed and four CAS identities corroborated | 26 non-seed compositions and 159 seed-treatment records unresolved; no full recipes, paid vendor inventory or Cold Storage/Giant catalogue coverage established |
| [Product/compound/pair/crop EDA](PRODUCT_CHEMISTRY_FINDINGS.md) | 15 declaration rows for seven products, 21 pair rows, seven class findings, eleven crop records; one related full field paper and one publisher abstract | Incomplete formulations; no proven compatible/incompatible inventory pair; no exact-product harvest outcomes or human-risk prediction |
| [Retail input/fruit pilot](RETAIL_CATALOGUE_FINDINGS.md) | Seven listings, six partial declarations, a reviewed product-to-malathion identity link and fruit attribute comparisons from twelve snapshots | No matched application histories, crop-health outcomes, harvest residues or human-risk labels; source marketing claims remain claims |

Separate batch manifests remain authoritative. Discovery counts and literature leads are not acquisition counts.

## Missing for quantitative chemical-to-health analysis

The first 15-target identity/health-coverage table and source-entity reconciliation exist. The bounded malathion/malaoxon case supplies source-qualified in-vitro concentration/response/protocol records and a bounded assay-response prototype. Still needed for human-risk analysis: independent study replication, exposure/internal-dose linkage, clinical endpoint validation, exact-form and impurity resolution, and applicable quantitative mixture data. Only one selected document reports all five screened route/species/duration/effect-value/unit fields; that original coverage export is not a validated dose-response dataset. The new case uses separate primary data rather than relabelling those document entities.

The existing residue concentration EDA does not answer this entire task. No general causal chemical-to-human-health model or validated risk-level algorithm has been trained.

## Missing links in the current product/food/health chain

Matched formulation, application history, growing conditions and measured crop/part outcomes at harvest, plus applicable exposure/endpoint evidence and validation. Registrations do not disclose all coformulants; nutrient guarantees do not provide a full molecular recipe. Stage-unknown monitoring cannot be assumed to be harvest data.

The farming boundary is planting through harvest. Post-harvest treatments, washing, storage, transport, preparation and consumption behaviour are excluded as scenario factors. Washing is not a baseline.

Proceed with bounded research and EDA while preserving unknowns. See the [work plan](../../TODO.md), [chemical-health guide](../chemical_health/README.md) and [maintained findings](README.md).
