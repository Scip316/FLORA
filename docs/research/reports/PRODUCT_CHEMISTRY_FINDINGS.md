# Product compounds, incompatibilities and crop effects

Reviewed: 2 December 2026. Active window: planting through harvest. This pass implements the requested three mappings and their EDA; unknown fields remain explicit. It does not certify current local product use or predict human risk.

[Notebook](../../../EDA/notebooks/preharvest/03_product_compounds_crop_effects.ipynb) | [Terminal selector](../../../T1_Pipeline/products.py) | [Source plan](<../../../research notes/acquisition/product_chemistry_source_plan.csv>) | [Acquisition manifest](<../../../research notes/acquisition/product_chemistry_source_manifest.csv>) | [Crop evidence](<../../../research notes/notes/product_crop_effects.csv>)

## Scope and findings

The authoritative inventory is the union of the four retail growing-input listings and three reviewed pre-harvest formulation records. The three fruit listings supply banana/orange identity context. Duplicate banana listings are not independent crop studies. Historical post-harvest orange products remain outside this inventory.

| Requested outcome | Delivered evidence | Remaining gap |
|---|---|---|
| Product to compound | Seven products retained, 15 declaration rows, three exact molecular CAS links; two products have no reviewed declarations | Full formulations, coformulants, exact nutrient salts and pack-version resolution |
| Product versus product | All 21 distinct pairs, seven condition-specific partner-class records and an inline evidence matrix | No tested exact-pair compatibility dataset; no pair certified compatible or incompatible |
| Product to food/crop | Eleven sourced records, one related-chemical full field paper, one related-chemical publisher abstract and 21 product/fruit identity contexts | No exact-product matched crop outcome, harvest residue or clinical-risk data |

This is evidence-coverage and mapping EDA. There are no pooled numeric crop-response observations from which to calculate a defensible product-effect correlation, comparative safety ranking or T1 risk model.

## 1. Products and declared compounds

| Product | Reviewed mapping | Important limit |
|---|---|---|
| FP_175093, Horti-On 100ml | Maldison/malathion, CAS 121-75-5, 500 g/L; unresolved liquid hydrocarbon solvent, 487 g/L | Partial commercial-product declaration, not an applied dose or food residue |
| FP_174508, Horti Organic 250g | N 3%, phosphorus printed as Phosohorus 2%, K 1%, Ca 3% | Chemical forms and percentage basis unspecified; not four identified molecular compounds |
| FP_175829, Gro-Plus Gardens 500g | Composition unavailable | Lawn/flower/blood-and-bone variants were not used to fill the missing recipe |
| FP_90045879, Horti-On Marketplace 130 G | Composition unresolved for this pack | Barcode matches the 100ml reference, but the pack discrepancy prevents automatic ingredient copying |
| PH_YARA_CALCINIT_US | Total N 15.5%, comprising ammoniacal N 1% and nitrate N 14.5%; Ca 19%; ammonium calcium nitrate double salt | Total and component nutrient declarations overlap; no inferred molecular salt percentages or double counting |
| PH_BONIDE_SULFUR_US | Sulfur CAS 7704-34-9, 90%; undisclosed other ingredients 10% | Elemental sulfur is not sulfate fertiliser |
| PH_BONIDE_COPPER_US | Copper octanoate CAS 20543-04-8, 10%; undisclosed remainder 90% | The label's metallic-copper equivalent is not a separate ingredient |

The original [retail declaration review](RETAIL_CATALOGUE_FINDINGS.md) and [pre-harvest review](PREHARVEST_FINDINGS.md) remain authoritative for their original labels, quantity bases and identity limits. All seven formulations remain marked composition-incomplete.

## 2. Which products cannot be combined

The current sources support conditional restrictions against partner classes. They do not identify a verified incompatible exact pair among these seven product IDs. All 21 pair verdicts remain unknown. One pair, Calcinit plus the 250g organic fertiliser, is additionally flagged for partner-form review because nutrient phosphorus does not prove a soluble phosphate salt. Twenty other pairs have no established exact-pair result. Unknown is not permission to mix.

| Anchor product/class | Documented concern | Scope and interpretation |
|---|---|---|
| Calcinit with phosphate/sulfate-containing stock solutions | Manufacturer excludes these stock combinations | Applies to concentrated stock solutions. Candidate precipitation equations do not prove formation or human toxicity in every mixture. Organic P and elemental sulfur are not automatically confirmed partners. [Manufacturer](https://www.yara.us/crop-nutrition/fertilizer-products/yaraliva/yaraliva-calcinit15.5-0-0/) |
| Declared ammoniacal-N material with alkaline inputs | pH affects ammonia speciation | Requires actual formulation, pH, temperature, water chemistry and exposure context. No universal harmful threshold or fertiliser-pair verdict. [Original equation/condition review](PREHARVEST_FINDINGS.md) |
| Reviewed sulfur product and oil sprays | Historical label interval restriction: two weeks generally; three weeks on citrus | Citrus overrides the general interval. A hydrocarbon solvent is not enough to identify an oil spray. No oil partner is verified in this inventory. High-temperature precaution has no numeric threshold in this label. [Label, physical PDF page 4](https://www3.epa.gov/pesticides/chem_search/ppls/000004-00062-20210401.pdf#page=4) |
| Reviewed copper octanoate and lime | Grape directions prohibit the mixture | Exact product/grape restriction; lime form and reaction mechanism are unspecified. It is not generalised to every copper product or every crop. [Label, physical PDF page 16](https://files.plytix.com/api/v1.1/file/public_files/pim/private/assets/43/37/8d/5e/5e8d3743202d9eba64d3af60/texts/23/9b/42/60/60429b2369f6e37cd386c0ca/l811.pdf#page=16) |
| Reviewed malathion product and alkaline aqueous conditions | Hydrolysis favoured under neutral/alkaline conditions | Related chemical-stability evidence; possible activity loss is not proof of a more harmful product mixture. No pH treatment direction, universal half-life or acidification recommendation is inferred. [Health Canada](https://www.canada.ca/en/health-canada/services/publications/healthy-living/guidelines-canadian-drinking-water-quality-supporting-documents-malathion/exposure-considerations.html) |

Seven records include separate calcium/phosphate and calcium/sulfate findings and separate general/citrus sulfur intervals. They are not seven independent mixing experiments. Existing PHREEQC equations retain their dissolution/speciation basis. The CLI returns pair evidence and partner-class findings separately, with optional crop context.

## 3. How products may influence food during growth

The map distinguishes pest/disease control, soil/water/nutrient context, plant growth, crop injury, pre-harvest fruit drop and residue-study protocols. Manufacturer/retailer benefit statements remain claims. The copper citrus label also warns of possible phytotoxicity under conducive conditions, mixtures or greenhouse/shadehouse seedling contexts; it does not name an incompatible partner in this inventory.

The [2016 Thompson Navel paper](https://doi.org/10.1515/opag-2016-0015), acquired as the original article through the [German National Library](https://d-nb.info/1376980347/34), reports a pre-harvest fruit-drop reduction for its calcium-nitrate treatment compared with water control. The study solution is 0.25% w/v; the method describes November 2012 and a repeat one month later, roughly 3 L/tree until runoff, surfactant and six tree replicates per treatment in an Iranian orchard. Those details describe the experiment, not an application recommendation. The paper does not verify the Calcinit double-salt formulation. No numeric calcium-nitrate effect size was digitised from its graph. Storage/decay/consumer-quality outcomes are excluded even though treatment occurred before harvest. The source's eight-group statement and its listed treatment alternatives warrant design clarification before extracting a quantitative dataset.

The [1998 banana publisher abstract](https://www.actahort.org/books/490/490_40.htm) includes malathion 50% EC among degradation trials in Canary Islands plantations, under open-air and greenhouse conditions and different crop stages. It describes fruit sampling before/after treatment through 28 days. It supplies no malathion-specific numeric residue result or full trial dataset. The formulation is not verified Horti-On; its percentage is not assumed equivalent to 500 g/L. Historical Spanish MRL exceedances in that abstract concern other named pesticides and are not converted into malathion or current-market conclusions. Exact harvest stage, fruit portion and treatment dose remain unresolved.

The first ISHS route timed out. The alternate public publisher route succeeded and is a separate source asset for the same study, not an independent second study. The failed route remains in the manifest. No paid access or access-control bypass was used. The Horti search did not establish a matching Gro-Plus Gardens composition; that gap remains explicit.

Each product can be selected against the existing fruit IDs, but the resulting 21 rows are identity contexts, not observations that these retail fruits received those products. Banana and orange links do not infer actual application, chemical uptake, nutritional change, harvest residue or human risk.

## Run and inspect

Prerequisites: existing retail/pre-harvest raw snapshots, curated catalogues, the malathion synonym snapshot and pinned EDA dependencies. The new acquisition plan adds three acquired assets and one failed route. To reproduce required new sources without retrying the known failed route:

~~~powershell
python -B downloads/download.py product-chemistry --assets HC_MALATHION_FATE STUDY_NAVEL_2016 STUDY_BANANA_1998_ABSTRACT
python -B EDA/scripts/notebook_support.py product_chemistry --rebuild --sample
python -B EDA/scripts/notebook_support.py product_chemistry --rebuild
python -B T1_Pipeline/products.py compounds FP_175093
python -B T1_Pipeline/products.py compounds PH_YARA_CALCINIT_US
python -B T1_Pipeline/products.py compatibility PH_YARA_CALCINIT_US FP_174508
python -B T1_Pipeline/products.py compatibility PH_BONIDE_SULFUR_US FP_175093 --crop orange
python -B T1_Pipeline/products.py food-effects PH_YARA_CALCINIT_US --fruit FP_13293397
python -B T1_Pipeline/products.py food-effects FP_175093 --fruit FP_13135270
~~~

The sample uses three products covering active ingredient, nutrient-only composition and a conditional class concern; the full pass includes missing recipes and unresolved pack identity. Generated tables/validation live under `data/derived/T1/product_chemistry/`, with separate `sample/` outputs. Notebook figures are inline only. `compounds`, `compatibility` and `food-effects` accept both retail and reviewed-label growing-product IDs; the earlier retail search/show/trace commands retain their existing scope. Changed source fingerprints require rebuilding.

## Next evidence needed

Resolve the Gro-Plus Gardens recipe, the 130 G pack/version and nutrient chemical forms; acquire exact-product mixing/formulation evidence under specified pH, concentration and water conditions; obtain primary banana trial data and exact-formulation crop studies with compatible treatment/control, yield, injury, plant part and harvest measurements. These gaps prevent a quantitative food-effect or human-risk model. No fabricated measurements or safe-pair defaults fill them.

## Verification

The sample and full notebook were rebuilt in real Python kernels. All 82 repository unit tests passed, including twelve new mapping regressions; earlier test sources were not changed. Source excerpts are checked on their exact physical PDF page or retail section. Expected product, pair and product/fruit identities reconcile without duplicate keys. A dated local audit under `EDA/metadata/product_chemistry_review_2026-12-02.json` records sample/full parity, raw-file checks, notebook schema/import checks, terminal examples and source-preservation checks. No staging, commit or push was performed.
