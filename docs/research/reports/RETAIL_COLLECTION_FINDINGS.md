# Expanded farming-product catalogue and composition collection

Collected/reviewed: 4 December 2026. This is the current expanded collection; the [2 December pilot](RETAIL_CATALOGUE_FINDINGS.md) and [seven-product interaction/crop pass](PRODUCT_CHEMISTRY_FINDINGS.md) retain their original scope and results.

[EDA notebook](../../../EDA/notebooks/preharvest/04_retail_catalogue_collection.ipynb) | [Category scope](<../../../research notes/acquisition/retail_collection_categories.csv>) | [Acquisition plan](<../../../research notes/acquisition/retail_collection_plan.csv>) | [Manifest](<../../../research notes/acquisition/retail_collection_manifest.csv>) | [Source declarations](../../../data/catalogues/retail_collection_declarations.csv) | [Direct declarations](../../../data/catalogues/retail_collection_direct_declarations.csv) | [Label reviews](../../../data/catalogues/retail_collection_label_transcriptions.csv)

## What is complete and what is partial

Every listing exposed by the four named FairPrice public guest categories was enumerated and its individual product page acquired. Page counts and unique SKU identities reconcile, including the API pages beyond the initial 20 results. This establishes completeness for those category snapshots, not every store, location, login state, delisted product, miscategorised product or paid vendor dataset.

| Category | Reported and collected unique products | Verified pages |
|---|---:|---:|
| Fertilisers | 34 | 2 |
| Pesticides | 16 | 1 |
| Potting soil | 14 | 1 |
| Gardening seeds | 159 | 8 |
| Current category total | 223 | 12 |

There is no cross-category SKU overlap in this snapshot. All 223 detail records reconcile to their category SKU/barcodes. Three previously reviewed pilot SKUs, FP_175093, FP_174508 and FP_175829, are retained as separately marked historical additions. They are not included in the 223 current-category denominator. The expanded selector therefore exposes **226 products**: 67 non-seed entries including the historical additions, plus 159 seed listings. Pots, tools, irrigation equipment, decorative plants and bouquets are outside this applied-input/seed collection. Category placement does not establish suitability or authorisation for food crops: household ant baits, termite products and mosquito control remain source-classified entries rather than agricultural recommendations.

Chemical collection remains **partial**. There are 144 reviewed manufacturer-source declaration rows and eleven additional direct retailer/manufacturer declarations. These produce **113 product/declaration links across 41 products**. Twenty-six non-seed products remain without resolved composition links; no chemical seed-treatment declaration was established for the 159 seed listings. All complete formulations remain unknown, including undisclosed coformulants, impurity profiles and material constituents. Declaration counts include nested nutrients, classes and materials, not 155 distinct molecules or independent experiments.

The additional label pass added fifteen original manufacturer gallery images and seventeen source declarations, increasing linked coverage by seven products and twelve product/declaration rows. Five newly recorded Indoor Plant Feeders nutrient rows remain unlinked because its retailer pack mass is unverified. Inventory size is unchanged.

## The supplied NTUC API link

The supplied [RealdataAPI page](https://www.realdataapi.com/ntuc-fairprice-grocery-scraper.php) requires an account/token for its actor examples. Its execution example calls `junglee/amazon-crawler` with Amazon URLs, despite the NTUC page title. The reviewed page does not establish a working NTUC actor ID, authenticated export, ingredient-complete schema or service catalogue denominator. No vendor account, payment, proxy service, actor execution or credentials were configured. A token/verified NTUC actor or an actual export is still needed to reconcile that specific service's inventory. Do not send secrets through source files or chat.

The working source is FairPrice's own publicly used guest catalogue API, identified from its page runtime and product-collection code: `https://website-api.omni.fairprice.com.sg/api/product/v2`. Category and URL parameters, grid layout, requested page and delivery order context match the website's request shape. No identity headers or authentication tokens were fabricated. The category HTML's `?page=2` route still embeds page one; treating that as pagination would have missed 14 fertiliser listings. The saved API response explicitly reports page two and 14 distinct additional SKUs. Discovery probes and empty success shells remain raw source evidence; they are not catalogue records.

## Product-to-chemical associations

Sixty-six Horti product pages were acquired from eight relevant manufacturer category branches. One lacks a unique readable SKU; it remains an unlinked reference. Dr Greenthumbs' public product JSON supplies a Fruit Roids variant barcode and pack. The valid UPC12 `769807377271` and its zero-padded GTIN13 `0769807377271` identify the same 100g variant; checksum validation precedes that equivalence. Merely similar product names or invalid barcodes are not equivalent. Both manufacturers' original source texts are retained with exact declaration excerpts.

| Example | Source-qualified mapping |
|---|---|
| Historical Gro-Plus Gardens 500g | The matching [manufacturer page](https://horti.sg/product/groplus-for-garden/) now resolves the earlier missing recipe to N 15%, phosphate reported as P2O5 15%, potassium reported as K2O 15%, plus unspecified trace elements. This is a nutrient/oxide guarantee, not three molecular salt percentages. |
| Horti-On 100ml and separately matched 500ml | Maldison/malathion 500 g/L and unresolved liquid hydrocarbon solvent 487 g/L. The 130 G retail SKU remains blocked from copying the 100ml formulation. |
| Horti-Po 100ml and 500ml | Manufacturer declares dimethoate 400 g/L. |
| Hi-Kil Sucking Insect Spray | Manufacturer declares pyrethrins 0.3 g/L, piperonyl butoxide 1.2 g/L and garlic extract 15 g/L. Pyrethrins and garlic extract remain mixtures/classes. |
| Anti Scales | Source declares petroleum oils/mineral oils 97%, with the original percentage basis unspecified. |
| Snail & Slug Killer | Source declares metaldehyde 30 g/kg. |
| Fruit Roids 100g | Proprietary enzymes, growth-hormone classes, minerals, amino acids and carbohydrates, with named constituent statements. Individual concentrations remain unknown. |
| Bulrush compost listings | Retailer-declared peat, trade materials or mixtures; maximum peat percentages remain maximum values, not exact fractions or identified compounds. |
| Emit Termite Foam Killer 450ml | Manufacturer declares a named active at 0.03% w/w and an undisclosed aggregate at 99.97% w/w. This association uses reviewed exact manufacturer product name/pack, with no barcode claim. It is an indoor/structural pest product, not a crop-use instruction. |

Four exact chemical CAS links are corroborated against acquired PubChem synonym records: maldison/malathion 121-75-5, dimethoate 60-51-5, piperonyl butoxide 51-03-6 and metaldehyde 108-62-3. The [identity inventory](../../../data/catalogues/retail_collection_chemical_identities.csv) records the three new CID/synonym assets; malathion reuses its original chemistry snapshot. Exact names and CAS must coexist in the same expected CID record. No CAS is invented for nutrient guarantees, unresolved oils, extracts, polymers, chemical families or truncated source names.

Retail ingredient fields stay available even when unparsed. The historical Organic Fertiliser 250g retailer values and the newly acquired exact-barcode 250g manufacturer page differ in phosphorus/calcium reporting. Both source records remain attributed; the manufacturer statement does not overwrite the retailer's 2% P and 3% Ca. The original 600g variant review remains a separate historical finding.

## Additional label evidence

Fifteen gallery images were visually reviewed; six contain new composition excerpts. The curated review CSV binds each original image and parent page to SHA-256, records observed barcode/pack where legible, and explicitly identifies manual transcription. The notebook verifies hashes, gallery membership, parent identity and observed barcode/pack consistency. Those checks establish provenance; they do not independently certify transcription accuracy or current pack revision. Known parent formulation conflicts also apply to image evidence. Illegible or absent statements create no chemical rows.

| Newly linked product | Additional source disclosure and limits |
|---|---|
| Rooting Powder 15g | The [back label](https://horti.sg/wp-content/uploads/2017/02/8888288640017_0002.jpg) names 萘乙酸 and 吲哚乙酸, translated as naphthaleneacetic acid and indoleacetic acid. Positional isomer, form and concentration are unspecified; no CAS or indolebutyric-acid substitution is assigned. Barcode and 15g pack are visible. |
| Houseplant and Orchid Food 250ml | The [label](https://horti.sg/wp-content/uploads/2017/02/8888288150257_0002.jpg) reports nitrogen 10%, phosphorous 3% and potassium 6%, with matching barcode and volume. Percentage basis remains unspecified. |
| Foliar Fertiliser 250g | The [front image](https://horti.sg/wp-content/uploads/2017/04/Foliar_grande.jpg) reports nitrogen, phosphoric acid and potash at 21% each. These are retained as fertiliser reporting terms; no free-acid fraction, oxide conversion or molecular salt is inferred. Identity comes from the parent gallery SKU/pack. |
| Groplus for Fruits 500g | The [front label](https://horti.sg/wp-content/uploads/2017/02/8888288561039_0001.jpg) supplies a literal NPK 12-12-17 plus 2 MgO grade. Units/reporting basis remain unspecified and the grade stays together as one declaration. |
| Groplus for Flowers 500g | The [front label](https://horti.sg/wp-content/uploads/2017/02/Groplus-for-Flowers-Front-300ppi.jpg) supplies NPK 13-13-21 plus 0.5Mgo as printed, retained as one grade without invented units or salts. |
| Leafgloss Spray 500ml | The already acquired [manufacturer text](https://horti.sg/product/leafgloss/) names unspecified gentle oils. This is a material mixture, not an identified oil or proof of the manufacturer's safety marketing claims. |
| Sphagnum Moss 100g | The [manufacturer text](https://horti.sg/product/sphagnum-moss/) names the botanical growing-medium material. Its chemical constituents and purity remain unknown. |

Indoor Plant Feeders' [back image](https://horti.sg/wp-content/uploads/2017/02/Indoor-Plant-Feeders-back.jpg) reports N 14.0%, P 2.63%, K 4.98%, S 2.21% and Ca 2.18%. Its front shows 20 feeders, whereas the retailer reports 45 G and the parent page supplies no mass pack. These source declarations are retained but not copied into the retail product. The other reviewed photos contribute no additional transcribed composition. Exact CAS coverage remains four identities; the new grades, generic acid names and materials do not increase that count.

## Conflicts and missing composition

Seven manufacturer associations are blocked by explicit review or pack conflict:

- Vermiculte 2 L: the barcode matches a Perlite manufacturer page, creating a name/material conflict.
- Moss 1 KG: the barcode matches Vermiculite 2 L, creating both identity and quantity conflicts.
- Captan 40Wp: the manufacturer source states an active constituent at 50%, with a truncated chemical name. It is not silently treated as the 40WP formulation.
- Horti-On 130 G versus the 100ml manufacturer pack.
- Anti Mozzie 250 G versus the manufacturer's 220 gram pack.
- Plant Hormone 1 KG versus the manufacturer's 100ml pack.
- African Violet Potting Mix 1.5 L versus the manufacturer's 2 L pack.

Some other barcode matches lack a verified pack, and some matching pages disclose no molecular recipe. The new rooting-powder and Foliar image declarations resolve earlier missing source statements while preserving unknown isomer/form and nutrient-reporting basis. Candidate sources remain in the identity audit while unresolved links remain in `composition_gaps.csv`.

## Cold Storage and Giant

Both official sites were investigated. [Cold Storage](https://coldstorage.com.sg/) exposes public category/product data; its [Outdoor & Sundries page](https://coldstorage.com.sg/category/outdoor-sundries) and a Horti search probe were retained. These did not establish a complete farming-input category or composition feed. No farming-product inventory or zero-product claim is asserted for Cold Storage.

[Giant](https://giant.sg/) exposes a public storefront, but the acquired page contains unresolved catalogue widget placeholders and no verified farming feed. The tested search route returned 404. No Giant catalogue or API integration is claimed. A documented export, verified endpoint or accessible farming category is still needed for either retailer. Unrelated cold-chain/storage APIs were excluded.

The acquisition manifest preserves three unsuccessful exploratory routes: a Horti category-root probe, an initial Emit Potion route and the Giant search route. Actual Horti category branches succeeded. A link from the manufacturer page led to the correct Emit Bedbug Potion page; that page was acquired but did not disclose an ingredient list in its readable text. These failures do not replace or remove successful product records.

## Reproduce and query

Raw snapshots are immutable and separate from all earlier batches under `data/raw/retail_collection/`. The finite plan preserves every route. It is a dated snapshot, not an automatic live refresh. Re-running acquisition reuses matching snapshots and retains failures; use explicit asset IDs when only one route needs attention. The helper uses up to three independent download workers only through its batch function, with a single manifest writer. No downloaded script is executed. Fifteen original manufacturer label images are retained as source bytes in `.dat` assets; these are distinct from generated EDA charts, which remain inline with no standalone chart duplicates.

~~~powershell
python -B downloads/acquire_retail_collection.py --dry-run
python -B downloads/acquire_retail_collection.py
python -B EDA/scripts/notebook_support.py retail_collection --rebuild --sample
python -B EDA/scripts/notebook_support.py retail_collection --rebuild
python -B T1_Pipeline/products.py --collection search Horti
python -B T1_Pipeline/products.py --collection show FP_90042985
python -B T1_Pipeline/products.py --collection compounds FP_175829
python -B T1_Pipeline/products.py --collection compounds FP_90045879
~~~

Rebuilds require the pinned EDA dependencies and the earlier malathion synonym snapshot. Source declarations, direct declarations, label transcriptions, category scope, source plan/manifest, chemical identities and conflict reviews are versionable; raw files, generated tables and audit metadata remain ignored. Complete outputs are in `EDA/tables/retail_collection/`, with separate `sample/` results. Analysis code and charts live in the notebook. The `--collection` option supports search/show/compounds; existing pair/crop queries retain their original reviewed seven-product scope and are not automatically expanded into unsupported interactions.

## Remaining collection requirements

The named public-category inventory is reconciled. The broader request for all products in the supplied paid NTUC service and complete chemical recipes remains unverified: a verified service export/connection and manufacturer labels/SDS or ingredient disclosures are still needed. Resolve the seven identity/pack/formulation conflicts, the other missing composition records and seed-treatment status before claiming complete product chemistry. No new crop-effect, reaction or health-risk inference is made from this catalogue.

## Verification

Sample and full expanded notebooks rebuilt in real Python kernels. Collection and label-provenance regression checks passed; earlier scientific test sources were unchanged. The [test guide](../../../test_cases/README.md) records the maintained suite. Actual terminal checks cover expanded search/show/compounds, representative missing/conflicting compositions, sample mode, invalid IDs and refused expanded interactions. Legacy fruit search/trace and the reviewed pair query remain covered by the earlier verified collection checks. Exact sample/full product and declaration records reconcile by their authoritative keys; the sample now includes Rooting Powder to exercise image evidence.

All fourteen notebooks pass official v4.5 schema, code compilation and definition-import checks. Earlier thirteen notebooks were not reexecuted in this change. Across separate manifests, 479 acquired raw snapshots passed hash/size verification, including the 352 acquired collection assets; three additional exploratory collection routes remain failed. Earlier scientific tables, notebook sources and curated catalogues remain unchanged. Raw/generated files remain ignored, canonical sources remain versionable, and no standalone chart files were created. The local dated audit is `EDA/metadata/retail_collection_review_2026-12-04.json`. No staging, commit or push was performed.
