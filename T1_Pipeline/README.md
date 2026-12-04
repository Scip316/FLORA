# T1 evidence retrieval

The first terminal/Excel research prototype is implemented in [assess.py](assess.py). Select a fruit and optional manufacturer products to retrieve declared composition, source-labelled usage scenarios, observed concentration summaries, exploratory associations, reference/by-product coverage, paired-study measurements and explicit gaps. Immediate T1 research now focuses on chemicals to human health. Later product/crop integration covers planting through harvest, inclusive, with post-harvest factors excluded and no washing baseline.

**Implemented scope, checked 2 December 2026:** The existing orange example and all four curated usage scenarios are post-harvest. Commands below demonstrate the existing research-retrieval workflow; they do not implement or validate a pre-harvest assessment. Reviewed growth-period scenarios and outcome links remain to build. Existing source records and outputs are retained as historical/background evidence, not relabelled as pre-harvest. The current executable still retrieves that broader evidence; this documentation update does not add stage filtering. Do not use its output as a cultivation recommendation or assume stage-unknown monitoring samples represent harvest conditions.

This implements evidence retrieval and a limited applied-mass calculation. Product Substitution, a general product-to-fruit-residue model, dietary/internal-dose assessment, clinical prediction, T2 exchange and the web app remain future work. Monitoring samples are not attributed to the selected products.

## Inputs and worked case

The prototype consumes the validated full [consolidated tables](../docs/research/notes/T1_DATA_CONTRACT.md) in `data/processed/t1/`, curated manufacturer records in `data/catalogues/`, and orange treatment inventories in `research notes/notes/`. The [manufacturer/treatment review](../docs/research/notes/ORANGE_BACKGROUND.md) records provenance and access limits. If derived inputs are absent, run:

```powershell
python -B EDA/scripts/notebook_support.py consolidate_assessment --rebuild --sample
python -B EDA/scripts/notebook_support.py consolidate_assessment --rebuild
```

Orange is the worked case, with `US_DECCOZIL_EC289` (imazalil) and `US_CITRUSSTOR` (thiabendazole). These are reviewed source-label records, not a use recommendation or assertion of local availability. CitrusStor declares 22.8% w/w. Deccozil's reviewed percentage basis and label/reference CAS equivalence remain unresolved. Other-ingredient remainders remain undisclosed aggregates, not identified coformulants.

## Run from the repository root

Produce-only exploration requires no products:

```powershell
python -B T1_Pipeline/assess.py --crop orange
```

Select products to retrieve nominal ingredient findings and automatic label scenarios:

```powershell
python -B T1_Pipeline/assess.py --crop orange --products US_DECCOZIL_EC289 US_CITRUSSTOR
```

An actual user-reported product mass is an optional override:

```powershell
python -B T1_Pipeline/assess.py --crop orange --products US_CITRUSSTOR --product-mass-g US_CITRUSSTOR=100
```

Here 100 g is an illustrative explicit input, not a farming default. It gives 22.8 g of declared thiabendazole in that product quantity, not a fruit concentration or absorbed dose. Missing mass stays unknown. Negative, NaN and infinite inputs fail. Unspecified percentages, volume concentrations, density and salt/base equivalences are not inferred as mass fractions.

Use the [Excel template](../data/templates/t1_assessment.xlsx) for the same workflow:

```powershell
python -B T1_Pipeline/assess.py --input data/templates/t1_assessment.xlsx
```

The `Assessment` sheet has `crop`, `product_id`, `scenario_id` and `actual_product_mass_g`. Use one crop and one row per product. For produce-only lookup, keep one crop row and leave the other fields blank. A blank scenario retrieves applicable source directions; multiple Deccozil methods remain alternatives rather than stacked treatments. A specified scenario must match product and crop. Duplicate product rows are rejected because repeated-application histories are not implemented.

Crop matching uses explicit canonical fruit groups or exact source food labels, not substring matching: grape does not include grapefruit and orange does not include orange juice. Common plurals have explicit aliases. Unknown crop/product/scenario IDs fail clearly. A known product without a curated crop scenario still returns findings plus a usage gap.

## Outputs and limits

Each run writes `t1_assessment.json` and `t1_assessment.xlsx` to a unique UTC-stamped directory under `data/processed/t1_runs/`. Use `--output-dir` for a chosen fresh directory. Existing assessment files are not silently overwritten.

Concentration summaries retain programme, source food, matrix/portion and analyte separately. They describe exact reported positives; trace/nondetection states appear separately. Product identity links expose nominal-name matches, unresolved formulation identity and CAS conflicts. Groupings/correlations and parent/metabolite references do not establish chemical reaction, toxic synergy or human harm.

Paired-study rows preserve matrix, treatment, timing, temperature, qualifiers and original values. Printed `0.00` and below-detection results are not converted to exact concentration zeros. Experimental washing/storage conditions are not applied as generic factors to monitoring records. Washing and edible-flesh basis remain unresolved unless measured by a source.

The output includes the consolidated source manifest and SHA-256/byte fingerprints for the exact consolidated inputs, validation file, curated label/scenario/study CSVs and input workbook when used. These identify the source snapshot used by a run; they do not validate the applicability of every source.

Generated data and runs are ignored by Git; scripts, curated catalogues, template and documentation remain versionable. Existing EDA and raw measurements remain unchanged. See the [report index](../docs/research/reports/README.md), [T1 specification](../docs/specifications/T1_FOOD_ASSESSMENT.md) and [workflow](../docs/TODO.md).

## Targeted checks

```powershell
python -B -m unittest discover -s test_cases -p test_t1_assessment.py -v
```

The synthetic fixtures exercise source separation, exact crop matching, invalid/missing mass, compatible quantity bases, alternative/absent scenarios, unresolved coformulants/CAS identity, pilot-data refusal, Excel input, JSON/Excel output and qualified treatment measurements. They are not scientific observations.

## Pre-harvest research batch

The [1 December 2026 catalogue/reaction EDA](../docs/research/reports/PREHARVEST_FINDINGS.md) adds three reviewed pre-harvest formulation records, a reaction-equation export, condition-specific restrictions and route-specific hazard references. It uses separate [research inventories](<../research notes/notes/PREHARVEST_RESEARCH.md>) and a standalone EDA command. The documented orange commands retain their background retrieval behaviour; the new research records do not add pre-harvest stage enforcement, a general reaction predictor or a health-risk score to `assess.py`. Matched application-to-harvest outcomes and endpoint validation remain pending.

## Retained worked-case findings

The full consolidated export contains 20,943 exact-positive observations, 309 analyte labels (181 uniquely reference-matched), 13,730 reporting units, 254 associations, 48 linked parent/metabolite rows, 37 origin tests and 74 existing cluster-fit summaries. The orange product selection retrieves 216 observations in four programme/food/matrix/analyte groups and eight associations. These are commodity-monitoring findings; they are not predictions for a user's crop or washed edible pulp. The 26 extracted treatment results preserve 23 positive cells and three printed zero strings with unresolved qualifiers. Sources and matrix limits are in the [background review](../docs/research/notes/ORANGE_BACKGROUND.md).

## Bounded chemical-health assay prototype

[health_case.py](health_case.py) is a separate entry point for the [malathion/malaoxon AChE case](../docs/research/reports/MALATHION_MALAOXON_FINDINGS.md). It imports the case notebook definitions without recomputing EDA. The existing orange/Excel retrieval interface and consolidated-data contract remain unchanged.

Acquire the required case sources with python -B downloads/acquire_health_case.py --core and rebuild with python -B EDA/scripts/notebook_support.py malathion_case --rebuild. The generated model is EDA/tables/malathion_case/assay_response_model.json; no pickle or clinical-risk labels are needed for this transparent response algorithm.

~~~powershell
python -B T1_Pipeline/health_case.py --cas 1634-78-2 --evidence
python -B T1_Pipeline/health_case.py --cas 1634-78-2 --assay 1347397 --concentration 5 --unit uM
python -B T1_Pipeline/health_case.py --cas 1634-78-2 --assay 1347397 --concentration 5 --unit uM --purpose human_risk
~~~

Inputs specify one exact chemical CAS, deposited assay protocol and nominal molar concentration. Supported units are uM, nM and M; food concentrations and body doses are incompatible. Within supported assay/range contexts the result is assay_response_only, with normalised AChE inhibition and source conditions. Human-risk/mixture requests, unsupported contexts and extrapolation return unknown with human_risk_level=null. Changed inputs or analysis source require a rebuild.

Two malaoxon contexts pass internal held-out-SID comparisons against constant and log-linear baselines. This is one screening release with two source substance records per chemical, not independent clinical validation or a farming recommendation engine.

## Retail input selection and fruit comparison

[products.py](products.py) is a separate bounded catalogue interface: four gardening-input listings and three fresh-fruit listings, sourced from public FairPrice/manufacturer snapshots. Acquire and rebuild with the [retail downloader instructions](../downloads/README.md#retail-gardening-inputs-and-fresh-fruit). Its analysis implementation and EDA live in the [retail notebook](../EDA/notebooks/preharvest/02_retail_inputs_fruits.ipynb).

The same CLI now provides `compounds`, `compatibility` and `food-effects` for those four growing inputs plus the three reviewed pre-harvest label formulations. These commands consume the separate [product-chemistry notebook](../EDA/notebooks/preharvest/03_product_compounds_crop_effects.ipynb) exports. They retain partial/unknown recipes, conditional partner classes, crop-specific alternatives and related-chemical versus exact-product evidence. They do not turn missing evidence into permission to mix or a food/health prediction. Full source prerequisites, findings and commands are in the [mapping report](../docs/research/reports/PRODUCT_CHEMISTRY_FINDINGS.md).

~~~powershell
python -B EDA/scripts/notebook_support.py product_chemistry --rebuild
python -B T1_Pipeline/products.py compounds PH_YARA_CALCINIT_US
python -B T1_Pipeline/products.py compatibility PH_YARA_CALCINIT_US FP_174508
python -B T1_Pipeline/products.py compatibility PH_BONIDE_SULFUR_US FP_175093 --crop orange
python -B T1_Pipeline/products.py food-effects FP_175093 --fruit FP_13135270
~~~

~~~powershell
python -B T1_Pipeline/products.py search Horti --role growing_input
python -B T1_Pipeline/products.py show FP_175093
python -B T1_Pipeline/products.py compare-fruits FP_13135270 FP_13098888
python -B T1_Pipeline/products.py trace --product FP_175093 --fruit FP_13135270
~~~

Search is literal discovery; subsequent selection uses exact IDs. The CLI refuses stale source/code fingerprints. Fruit comparisons retain declared crop, variety, origin, pack and dietary claims; missing values stay unknown. A matching manufacturer barcode and corroborated maldison synonym link the reviewed 100 ml Horti-On listing to malathion evidence. Its declared 500 g/L is product composition, not a food concentration or an assay input. Selecting a fruit does not establish that a product was applied to it. The trace reports application history, crop-health effects and harvest residues as unknown, with `human_risk_level=null`. No current local use authorisation is certified. Pack discrepancies and retailer preparation/storage statements retain source context; no post-harvest factor enters a growing scenario. See the [findings and remaining links](../docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md).
