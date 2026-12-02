# FairPrice gardening inputs and fruit catalogue pilot

Reviewed and acquired: 2 December 2026. This is a bounded source/selection prototype for gardening/farming inputs and fresh fruit. It supports later planting-through-harvest integration; retail handling instructions are background, not growing-condition inputs.

[Notebook](../../../EDA/notebooks/preharvest/02_retail_inputs_fruits.ipynb) | [Product selector](../../../T1_Pipeline/products.py) | [Source plan](<../../../research notes/acquisition/retail_source_plan.csv>) | [Manifest](<../../../research notes/acquisition/retail_source_manifest.csv>)

## Assessment of the proposed source

The supplied [RealdataAPI page](https://www.realdataapi.com/ntuc-fairprice-grocery-scraper.php) advertises grocery extraction and structured exports. Its published example is listing-oriented: names, prices, availability, descriptions and images. It has no ingredient extraction field or verified service API/credential contract in the reviewed example. We did not execute the vendor's code, purchase a service, contact anyone or configure a paid API.

Instead, the pilot verifies data against explicit public FairPrice and manufacturer pages. One successful representative input/manufacturer/fruit slice was checked before the remaining finite inventory. No catalogue-wide crawl, background schedule, checkout access or product-image download was performed.

The result is **7 selectable retail listings**, not a complete FairPrice catalogue: four growing-input listings and three fresh-fruit listings. Twelve original HTML snapshots were acquired and hash/size checked. Two are access probes: bare numeric URLs returned page shells without product records. Their original bytes remain preserved; canonical product URLs supplied the two usable records. Both route outcomes remain explicit in the plan's roles.

## What was extracted

| Product ID | Retail identity | Role / declared pack |
|---|---|---|
| FP_175093 | Horti Horti On Insecticide | Growing input; 100ml |
| FP_174508 | Horti Organic Fertiliser | Growing input; 250g |
| FP_175829 | Horti Gro-Plus Fertiliser - Gardens (General Purpose) | Growing input; 500g |
| FP_90045879 | Horti-On Insecticide, Marketplace listing | Growing input; 130 G |
| FP_13135270 | Fresh Cavendish Banana | Fruit; 1 per pack |
| FP_13098888 | Good Nature Organic Banana | Fruit; 500g |
| FP_13293397 | Vitor Australia High Brix Navel Oranges | Fruit; source-declared pack retained |

Names, retailer IDs, barcodes, brand, source category, declared pack, original ingredient field, origin/dietary claims and selected source statements are retained. Missing ingredients remain unknown. Availability and prices were not verified/normalised for this pilot; a public listing is not proof of present delivery availability.

There are 15 selected listing-statement rows, six reviewed partial declarations, one corroborated molecular CAS link and three pairwise fruit comparisons. Only one of the four retailer input listings supplies an Ingredients field. No fruit listing supplies a measured residue or growing history.

## Chemical link: what is verified

The [Horti-On 100ml manufacturer page](https://horti.sg/product/horti-on-insecticide-100ml/) and [FairPrice 175093](https://www.fairprice.com.sg/product/175093) share barcode **8888288360106**.

The manufacturer declares **500 g/L MALDISON** and **487 g/L LIQUID HYDROCARBON**. Maldison is corroborated as an exact synonym of malathion by the previously acquired PubChem CID 4004 synonym snapshot; CAS **121-75-5** is retained. The hydrocarbon declaration remains an unresolved mixture without an invented CAS or complete composition.

These are commercial-product declarations. They do not establish applied amount, crop conversion to malaoxon, harvest residue, ingested/internal dose or clinical risk. The selector can retrieve the existing [malathion/malaoxon chemical evidence](MALATHION_MALAOXON_FINDINGS.md), but it does not send product g/L to the laboratory assay model.

The Marketplace 130 G listing shares the manufacturer barcode but has a different pack-unit display. It remains a separate retailer SKU pending formulation/pack review; ingredient rows are not silently copied into it. An exact barcode is useful identity evidence, not a substitute for label version, current use authorisation or actual application records.

## Nutrients and variant differences

[FairPrice's 250g organic fertiliser](https://www.fairprice.com.sg/product/174508) declares Nitrogen 3%, “Phosohorus” 2%, Potassium 1% and Calcium 3%. Original spelling is retained. These nutrient statements do not disclose molecular salts, impurities or a complete formula; their percentage basis is not silently converted into product mass or crop exposure.

The [manufacturer's 600g organic fertiliser](https://horti.sg/product/organic-fertiliser-600g/) has a different barcode, **8888288050755**, and lists different phosphorus/calcium values: total phosphorus 1.60% and calcium 2.5%. It is retained as a separate manufacturer reference. Different pack/formulation/source versions must be reviewed before comparing declarations; matching names do not justify merging them or declaring one source wrong.

Retail metadata also contain fields such as 100ml versus “100 gm”, or one fruit pack versus “1 gm”. Those originals are retained, but no density or mass equivalence is inferred. Displayed pack labels are not silently replaced by questionable internal weight metadata.

## Plant effects and conditions

Retail/manufacturer benefit statements remain attributed claims, not controlled plant-growth observations. Application, weather, withholding and safety statements are retained verbatim with source locations and require context review. A broad fruit/vegetable statement is not verified suitability for a specific crop, formulation, location or application pattern.

Selecting Horti-On and a Cavendish banana therefore returns an incomplete evidence chain:

- Product identity -> manufacturer declaration: checked for the reviewed 100ml listing.
- Maldison -> malathion identity -> relevant chemical-health evidence: source-linked.
- Actual product use, crop-specific effects, uptake/transformation and residues at harvest: unknown.
- Compatible human exposure and a validated clinical risk level: unknown.

No application recommendation, legal-use certification, plant-health score or human-risk class is emitted.

## Fruit cross-comparison

The three fruit listings support three attribute comparisons, including a same-crop banana pair. The compared fields are source-declared crop/variety, brand/name, pack, origin and dietary claims.

Cavendish/Philippines and Good Nature Organic/Malaysia are listing attributes, not matched field-trial groups. A blank Organic field does not establish conventional farming; an Organic claim does not establish pesticide absence or lower health risk. The fruit in a retailer listing is not assumed to have received the selected gardening product.

Storage, peeling and other retail preparation text remain post-harvest background. No such statement becomes a cultivation baseline or growing-condition factor. Biological composition, nutrition or residues require separate applicable measurements; product text does not fill them in.

## Reproduce and use

From the repository root with the pinned EDA dependencies:

~~~powershell
python -B downloads/acquire_retail_catalogue.py --sample
python -B EDA/scripts/notebook_support.py retail_catalogue --rebuild --sample
python -B downloads/acquire_retail_catalogue.py
python -B EDA/scripts/notebook_support.py retail_catalogue --rebuild
python -B T1_Pipeline/products.py search Horti --role growing_input
python -B T1_Pipeline/products.py search banana --role fruit
python -B T1_Pipeline/products.py show FP_175093
python -B T1_Pipeline/products.py compare-fruits FP_13135270 FP_13098888
python -B T1_Pipeline/products.py trace --product FP_175093 --fruit FP_13135270
~~~

The original chemistry synonym snapshot and curated chemical evidence are prerequisites for declaration/trace validation; they retain their existing acquisition contracts. The downloader validates exact product schema/identity before publishing new snapshots, preserves existing matching snapshots, records per-source failures and never overwrites unrecognised raw bytes.

Generated CSV/JSON exports live under EDA/tables/retail_catalogue/, with sample/ separate. Curated declarations are in [retail_declarations.csv](../../../data/catalogues/retail_declarations.csv). Analysis code and the inline chart live only in the notebook; the terminal command loads tagged definitions without rebuilding EDA. It checks input fingerprints and refuses stale exports.

## What is still needed

Expand only through explicit inventories with source reconciliation and variant review. Additional manufacturer labels/SDS and precise composition are needed for the incomplete entries. Product-specific crop studies, actual application histories, harvest measurements and compatible health evidence are still required for the requested product -> plant -> human causal assessment. The source catalogue is an input/evidence layer, not proof that this causal chain has been measured.

## Verification

The sample and full retail notebooks were rebuilt in real Python kernels. All 70 repository tests passed, including eleven new synthetic catalogue checks; existing test sources remain unchanged. The selector was exercised against the acquired exports for search, every product ID, fruit comparison, product/chemical tracing, sample mode and rejected identities/roles. Sample records reconcile exactly to their full-run counterparts.

All twelve registered notebooks passed official v4.5 schema, code compilation and definition-only import checks; the eleven earlier notebooks were not reexecuted during this catalogue change. Across separate manifests, 124 acquired raw snapshots passed byte/hash checks. The original 302-table baseline retains the two metadata differences already verified in the preceding review, with no additional differences. The dated local audit is `EDA/metadata/retail_catalogue_review_2026-12-02.json`. Raw/generated outputs remain ignored, notebooks and curated declarations remain versionable, and no standalone chart files were created. No staging, commit or push was performed.

