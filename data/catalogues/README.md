# Curated product and ingredient records

These are supporting records for later product-to-chemical integration. Immediate T1 work focuses on chemical identity and human-health evidence. The historical catalogue starts with a US-label orange worked case. The existing broader product registries and fruit research remain available; these records are not a complete shopping catalogue or evidence of current availability in every market.

**Scope/status reviewed, 2 December 2026:** the later cultivation boundary is planting through harvest. All four existing usage scenarios have `stage=postharvest` and are retained only as historical/background examples. They must not be used as growth-period defaults or recommendations. Reviewed pre-harvest product scenarios remain to collect; changing a scenario's stage without supporting source evidence is not permitted. Washing is not an active assessment baseline.

| File | Contents |
|---|---|
| [Products](manufacturer_products.csv) | Stable product IDs, exact manufacturer/formulation, reviewed label version and source links. |
| [Ingredients](manufacturer_ingredients.csv) | Declared amounts and quantity bases, chemical forms, unresolved identity issues and undisclosed aggregate ingredients. |
| [Retail declarations](retail_declarations.csv) | Six reviewed partial declarations for the separate FairPrice pilot; exact source quotes, barcodes, original quantity bases and unresolved identities. |
| [Usage scenarios](usage_scenarios.csv) | Source-qualified crop/method alternatives; not observed farmer applications or automatic food-residue estimates. |
| [Supplemental source manifest](manufacturer_source_manifest.csv) | Four pinned label/study PDFs, with version URLs, local paths, byte counts, SHA-256 and page counts. |

Reacquire or verify those PDFs with the [supplemental downloader](../../downloads/README.md#supplemental-manufacturer-and-study-pdfs). Its manifest is separate from the original 52-file scientific batch.

Unknown coformulants remain unknown. Preserve differences between mass percentages, volume bases, salt/base equivalents and source label discrepancies. Alternative application methods are separate scenarios, not a combined treatment history. See the [label and treatment review](../../docs/research/notes/ORANGE_BACKGROUND.md) and [T1 guide](../../T1_Pipeline/README.md).

## Separate pre-harvest formulation records

The [pre-harvest products](preharvest_products.csv) and [declarations](preharvest_ingredients.csv) add three reviewed growth-period formulations: Yara Calcinit, Bonide sulfur and Bonide liquid copper. Nutrient fractions, molecular ingredients, equivalent-metal statements and undisclosed remainders remain distinct. Label/version, market and use restrictions are retained; these records do not certify current legal use or define complete crop-specific application profiles.

They support the [pre-harvest findings](../../docs/research/reports/PREHARVEST_FINDINGS.md) and [condition/hazard inventories](<../../research notes/notes/PREHARVEST_RESEARCH.md>). The existing `T1_Pipeline/assess.py` still consumes the historical catalogue filenames; these separate records are not automatically integrated into that executable or presented as farming recommendations.

## Retail input and fruit pilot

The [product-chemistry EDA](../../docs/research/reports/PRODUCT_CHEMISTRY_FINDINGS.md) consumes these retail declarations and the three pre-harvest formulation records without changing their original grain or quantity bases. Its full inventory is seven growing products; two lack reviewed declarations. Compound, pair and crop-effect exports are separate from raw/curated inputs and the historical orange workflow.

The [retail notebook](../../EDA/notebooks/preharvest/02_retail_inputs_fruits.ipynb) builds seven selectable listings from twelve separate source snapshots. Its generated catalogue and fruit comparisons are under `EDA/tables/retail_catalogue/`. The [terminal selector](../../T1_Pipeline/products.py) uses those validated exports; it does not merge them into the historical orange catalogue. The [findings](../../docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md) retain missing ingredients, different pack/formulation declarations, retailer claims and crop/exposure gaps. Similar names or even matching barcodes do not automatically authorise borrowing composition across pack discrepancies.
