# Curated product and ingredient records

Current product comparison uses the reviewed preharvest formulations and expanded retail declaration/identity tables below. Preserve exact product, pack, formulation, grade and original quantity basis. Partial declarations and missing ingredients remain explicit. [Product A/B contract](../../docs/specifications/T1_FOOD_ASSESSMENT.md).

## Current comparison inputs

| Records | Role |
|---|---|
| [Reviewed products](preharvest_products.csv) and [ingredients](preharvest_ingredients.csv) | Three source-reviewed formulations and partial declarations |
| [Retail declarations](retail_collection_declarations.csv) and [direct declarations](retail_collection_direct_declarations.csv) | Exact source-linked ingredient/material statements and unresolved quantity bases |
| [Retail identity reviews](retail_collection_identity_reviews.csv) and [chemical identities](retail_collection_chemical_identities.csv) | Product/pack association decisions and corroborated substance references |
| [Label transcriptions](retail_collection_label_transcriptions.csv) | Statements tied to original label-image hashes |

The integrated notebook combines these with additional reviewed identity/evidence records under `research notes/`; it does not rewrite the original catalogues.

## Dated source-reproduction records

**Source-scope note:** the cultivation boundary is planting through harvest. The four legacy orange usage scenarios have `stage=postharvest` and are retained only as historical/background examples. They must not be used as growth-period defaults or recommendations. Reviewed pre-harvest product scenarios remain to collect; changing a scenario's stage without supporting source evidence is not permitted. Washing is not an active assessment baseline.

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

The current [expanded collection](../../docs/research/reports/RETAIL_COLLECTION_FINDINGS.md) adds versionable [manufacturer declarations](retail_collection_declarations.csv), [direct source declarations](retail_collection_direct_declarations.csv), [conflict reviews](retail_collection_identity_reviews.csv) and [chemical identity targets](retail_collection_chemical_identities.csv). Original pilot/pre-harvest CSVs retain their original values. Public-category completeness is separate from chemical-composition completeness. The current Gro-Plus Gardens source resolves its former missing nutrient declaration; other source/pack discrepancies remain explicit.

[Label transcriptions](retail_collection_label_transcriptions.csv) retain fifteen manual visual reviews, original-language excerpts, image/parent SHA-256, observed barcode/pack and limitations. Six images provide additional composition excerpts; unresolved pack evidence blocks linking Indoor Plant Feeders nutrients. The notebook checks gallery provenance and hashes, without claiming automated verification of transcribed text. Fertiliser grade and nutrient reporting terms do not identify molecular salts.

The [product-chemistry EDA](../../docs/research/reports/PRODUCT_CHEMISTRY_FINDINGS.md) consumes these retail declarations and the three pre-harvest formulation records without changing their original grain or quantity bases. Its full inventory is seven growing products; two lack reviewed declarations. Compound, pair and crop-effect exports are separate from raw/curated inputs and the historical orange workflow.

The [retail notebook](../../EDA/notebooks/preharvest/02_retail_inputs_fruits.ipynb) builds seven selectable listings from twelve separate source snapshots. Its generated catalogue and fruit comparisons are under `data/derived/T1/retail_catalogue/`. The [terminal selector](../../T1_Pipeline/products.py) uses those validated exports; it does not merge them into the historical orange catalogue. The [findings](../../docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md) retain missing ingredients, different pack/formulation declarations, retailer claims and crop/exposure gaps. Similar names or even matching barcodes do not automatically authorise borrowing composition across pack discrepancies.

The integrated [product-chain EDA](../../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md) reuses these reviewed preharvest formulations and expanded retail declarations without changing either source table. Additional exact-name identity checks, reporting-term role reviews, material/fruit/health cases and a web-only residue transcription live under `research notes/`. Composition completeness remains unknown; nutrient guarantees do not become molecular recipes.
