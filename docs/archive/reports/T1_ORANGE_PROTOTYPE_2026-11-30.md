# First T1 worked case: linked evidence and terminal prototype

> Historical report. Findings and original source scope are retained; earlier priorities and follow-up proposals describe this pass. Current work: [chemicals to human health](../../research/chemical_health/README.md).

> Scope update, 1 December 2026: Active T1 now covers planting through harvest. All four orange label scenarios and the treatment-study example below concern post-harvest conditions and remain a historical retrieval demonstration. They do not validate a growth-period assessment. Washing is not a baseline; scientific records, results and existing executable behaviour are unchanged.

Date: 30 November 2026. Three workstreams were completed in parallel: consolidation of existing research data, manufacturer-label/paired-study collection, and the first Excel/terminal T1 implementation. Orange is one worked case; broader crop research and EDA remain available.

## What now runs

[T1_Pipeline/assess.py](../../../T1_Pipeline/assess.py) accepts a crop and optional manufacturer product IDs, or an Excel `Assessment` sheet. It returns a source-linked JSON report and an Excel review workbook with declared ingredients, label-derived scenario alternatives, matching concentration observations, reporting states, existing associations, parent/by-product coverage, extracted treatment-study results, source provenance and explicit gaps.

The implemented function is **evidence retrieval and supported product-mass arithmetic**. It does not predict residue in a user's fruit from product selection, classify mixture safety, calculate disease probabilities, or recommend a replacement product. Product Substitution, T2 exchange and the web interface remain future implementation work.

Produce-only exploration works without product selection. Product-and-crop retrieval keeps manufacturer declarations and observed monitoring records separate; matching an ingredient name does not establish that a selected brand produced any monitoring result.

## 1. Consolidated research tables

[consolidate_assessment.py](../../../EDA/scripts/consolidate_assessment.py) builds `data/processed/t1/` from validated EDA exports. See the [data contract](../../research/notes/T1_DATA_CONTRACT.md).

| View | Rows |
|---|---:|
| Exact-positive measured analyte records | 20,943 |
| Reported analyte labels | 309 |
| Reported labels with a unique reference match | 181 |
| Sample/portion reporting units | 13,730 |
| Original concentration/metadata associations | 254 |
| Linked parent/metabolite measurement rows | 48 |
| Origin-label tests / group summaries | 37 / 79 |
| Existing K-means/EM fit summaries | 74 |

Stable observation, sample, chemical-definition and relation IDs retain original source keys and lexical values. Programme, commodity, portion, preparation uncertainty and provenance remain explicit. All original test results are retained rather than refitted. Thirteen provenance inputs and the original raw-file hashes are checked; exported foreign keys and source-column values reconcile.

The earlier target export's `decision` field remains its original `exact_positive_candidate` string. A separate `consolidation_status` records verification against the final audit's included results; source values are not silently rewritten.

The orange candidate view contains 292 California and 124 FDA exact-positive records across all reported chemicals. Selecting the two worked-case active ingredients retrieves **216 observations in four programme/food/matrix/analyte groups**, with eight existing matching association rows. These are detected-positive source records, not a prediction of washed edible pulp.

## 2. Manufacturer product catalogue

The [curated catalogue](../../../data/catalogues/README.md) contains two products, four ingredient statements and four label-derived method scenarios:

| Product ID | Declared active | Treatment context |
|---|---|---|
| `US_DECCOZIL_EC289` | Imazalil, 22.2% as printed; percentage mass basis unresolved | Commercial post-harvest citrus dip, spray or wax alternatives |
| `US_CITRUSSTOR` | Thiabendazole, 22.8% explicitly by weight | Commercial thermal fogging; separate from dipping or household washing |

Versions, source locations and limitations are retained in the [label review](../notes/ORANGE_PRODUCTS_AND_TREATMENTS.md). US source-label records do not establish registration or retail availability in every jurisdiction. Manufacturer-authored PDFs hosted by the regulator are used as the reviewed formulation sources.

The Deccozil label's printed CAS conflicts with the imazalil name/reference identity. The discrepancy is flagged and the source CAS is not silently replaced. Its unspecified percentage basis does not enable product-mass arithmetic. Both products retain an undisclosed remainder; missing coformulant identities are not zeros or identified chemicals.

CitrusStor supports a narrow arithmetic check: a user-reported 100 g product amount contains a declared **22.8 g thiabendazole** under its explicit mass basis. This calculation describes ingredient mass in that product amount, not retained fruit concentration, ingested dose or proof of actual application. Volume-to-mass and salt/base equivalences are not guessed.

When a product has several possible application methods, the output lists them as alternatives and marks the method unresolved unless a matching scenario is selected. They are not stacked into a presumed application history. Actual-use quantities remain optional; farmer-side conversions are not required for evidence retrieval.

## 3. Raw-fruit treatment evidence

Three source records and 26 result rows are retained in the [study inventory](<../../../research notes/notes/orange_treatment_studies.csv>) and [measurement extraction](<../../../research notes/notes/orange_paired_measurements.csv>):

- A small 2007 experiment contributes peel/pulp/whole-fruit results and wash-method comparisons. Table-level observations and technical subdivisions are not independent individual before/after fruit pairs.
- A JMPR evaluation contributes two trial aggregates measuring imazalil and metabolite `R014821` in raw and commercially washed whole oranges after specified storage. The underlying trial reports were not independently inspected; wash time/temperature are incomplete.
- A further primary publisher abstract is retained as an application/retention research lead; no paywalled numeric table is fabricated.

There are 23 exact-positive result cells and three printed `0.00` cells whose exact interpretation is not established. The latter retain original strings, qualifiers and blank exact concentrations. A below-detection result is not substituted with zero.

The JMPR parent concentrations are 0.972 → 0.908 mg/kg in one trial and 0.636 → 0.680 mg/kg in the other. These are conditions-specific observations, not a universal household-washing factor. No study factor is applied to monitoring records. Peel and whole-fruit values are not converted into edible-pulp exposure.

Four supplemental PDFs have a [separate source manifest](../../../data/catalogues/manufacturer_source_manifest.csv) with URLs, paths, checksums and page counts. They are additional label/study sources, distinct from the original 52-file scientific acquisition batch.

The [supplemental downloader](../../../downloads/acquire_manufacturer_sources.py) verifies or reproduces those pinned files independently of the original manifest. Representative and full four-file reuse checks and targeted path/hash/version tests pass.

## Run the worked case

From the repository root:

```powershell
python EDA/scripts/consolidate_assessment.py --sample
python EDA/scripts/consolidate_assessment.py
python T1_Pipeline/assess.py --input data/templates/t1_assessment.xlsx
python T1_Pipeline/assess.py --crop orange --products US_DECCOZIL_EC289 US_CITRUSSTOR
python T1_Pipeline/assess.py --crop grape
```

The [Excel template](../../../data/templates/t1_assessment.xlsx) has `crop`, `product_id`, `scenario_id` and optional `actual_product_mass_g` fields. The CLI also accepts optional product-mass overrides and an output directory; see the [prototype guide](../../../T1_Pipeline/README.md). Default runs use unique output folders under `data/processed/t1_runs/`. Existing reports are not silently overwritten. Generated consolidation and report files are ignored by Git; curated catalogues, scripts and templates remain source artefacts.

Reviewed example outputs: [product-selection JSON](../../../data/processed/t1_runs/orange_final_product_assessment/t1_assessment.json), [product-selection workbook](../../../data/processed/t1_runs/orange_final_product_assessment/t1_assessment.xlsx), and [Excel-input workbook](../../../data/processed/t1_runs/orange_final_excel_assessment/t1_assessment.xlsx). Each contains 216 matching monitoring observations, four stratified summaries, eight associations, three study records, 26 extracted treatment results and 17 workbook sheets. Input fingerprints include the exact consolidated/curated files and the input workbook where used.

## Validation and remaining work

Validation includes a representative consolidation before the full build, source-value/foreign-key checks, targeted prototype tests, real CLI and Excel runs, produce-only crop retrieval and comparison against original concentration records. Printed qualifiers and unquantified values remain intact. Unknown inputs and incompatible quantity bases fail clearly or produce an explicit unresolved finding, rather than invented measurements.

The first case still lacks commercial product/application histories linked to those monitoring batches, complete coformulants, representative ordinary-washing trials, sufficient separately measured by-products and suitable ingestion/internal-dose outcomes. Supported interaction calculations, validated health prediction, alternative-product comparisons and T2 integration remain pending. Existing EDA and new data collection continue alongside those gaps.
