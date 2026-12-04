# Data readiness and gaps

Updated: 2 December 2026. Immediate focus: **chemicals -> human health**.

## Available evidence

| Evidence | What it supports | Limit |
|---|---|---|
| Original 52-file / 27-source batch and completed EDA | Source-specific product, monitoring, crop and toxicology exploration | Heterogeneous tables and alternate formats are not independent experiments |
| DB005/OpenFoodTox | Identity, formula/structure and health-reference/study fields | Export rows repeat entities; reference values need endpoint/route/unit review |
| NIEHS ICE and other retained toxicology sources | Endpoint-specific and ADME context | Assay/cell/animal results are not interchangeable with human clinical outcomes |
| PubChem snapshots | Formula/structure lookup for 15 targets | Validated identity export; formulas alone do not establish harm |
| [First chemical-health EDA](CHEMICAL_HEALTH_FINDINGS.md) | 97 document entities, 51 reference-family records, two targeted endpoint reviews and context coverage | Heterogeneous reference/study records; no causal correlation or risk labels |
| [Quantitative malathion/malaoxon case](MALATHION_MALAOXON_FINDINGS.md) | 832 compatible AChE observations, 36 follow-up potency rows, six evidence records, four authority-specific reference values and two assay models | Internal SID validation only; no clinical or crop-exposure linkage; unresolved source fields retained |
| Maintained 18-source review and ten pathway notes | Source-linked formation, entry and health-relevance research | Qualitative mechanisms, not a measured dose-response table |
| [Pre-harvest EDA](PREHARVEST_FINDINGS.md) | Product declarations, identity gaps, 252 aqueous/phase equations and six condition records | Not a general farming-mixture reaction or risk dataset |
| Maintained monitoring/hypothesis findings | Residue occurrence, exploratory associations and reporting-state analysis | Unknown treatment stage and missing application/exposure links prevent causal attribution |
| Historical T1 retrieval | Traceable lookup and limited applied-ingredient mass arithmetic | Post-harvest orange examples; no validated health prediction |
| [Product/compound/pair/crop EDA](PRODUCT_CHEMISTRY_FINDINGS.md) | 15 declaration rows for seven products, 21 pair rows, seven class findings, eleven crop records; one related full field paper and one publisher abstract | Incomplete formulations; no proven compatible/incompatible inventory pair; no exact-product harvest outcomes or human-risk prediction |
| [Retail input/fruit pilot](RETAIL_CATALOGUE_FINDINGS.md) | Seven listings, six partial declarations, a reviewed product-to-malathion identity link and fruit attribute comparisons from twelve snapshots | No matched application histories, crop-health outcomes, harvest residues or human-risk labels; source marketing claims remain claims |

Separate batch manifests remain authoritative. Discovery counts and literature leads are not acquisition counts.

## Missing for quantitative chemical-to-health analysis

The first 15-target identity/health-coverage table and source-entity reconciliation exist. The new malathion/malaoxon case supplies source-qualified in-vitro concentration/response/protocol records and a bounded assay-response prototype. Still needed for human-risk analysis: independent study replication, exposure/internal-dose linkage, clinical endpoint validation, exact-form and impurity resolution, and applicable quantitative mixture data. Only one selected document reports all five screened route/species/duration/effect-value/unit fields; that original coverage export is not a validated dose-response dataset. The new case uses separate primary data rather than relabelling those document entities.

The existing residue concentration EDA does not answer this entire task. No general causal chemical-to-human-health model or validated risk-level algorithm has been trained.

## Missing for later product/crop integration

Matched formulation, application history, growing conditions and measured crop/part outcomes at harvest, plus applicable exposure/endpoint evidence and validation. Registrations do not disclose all coformulants; nutrient guarantees do not provide a full molecular recipe. Stage-unknown monitoring cannot be assumed to be harvest data.

The farming boundary is planting through harvest. Post-harvest treatments, washing, storage, transport, preparation and consumption behaviour are excluded as scenario factors. Washing is not a baseline.

Proceed with bounded research and EDA while preserving unknowns. See the [work plan](../../TODO.md), [chemical-health guide](../chemical_health/README.md) and [maintained findings](README.md).
