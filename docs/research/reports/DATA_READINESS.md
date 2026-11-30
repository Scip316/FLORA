# EDA readiness and remaining data gaps

Current scope clarification: proceed with manufacturer-label composition and provisional usage baselines inferred from traceable online examples/videos. The uncertain human-health links below are FLORA's research targets, not reasons to defer the investigation. The [current T1 research/source policy](../../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy) distinguishes research hypotheses, scenario/model estimates and measured effects; registered labels are optional for now.

**Assessed:** 30 November 2026. Scope: current acquired files and the intended product/crop-to-human-health workflow.

**The comprehensive first EDA pass is complete for the acquired batch.** The next phase is to choose a bounded crop/product/health question and target the missing links identified below. The [complete EDA report](EDA_COMPLETE_2026-11-30.md) contains findings and the consolidated follow-up list. The present data do not yet support a general health-risk prediction from product and plant names alone.

Subsequent completed passes include [140 hypotheses](HYPOTHESIS_EDA_2026-11-30.md), [254 associations and K-means/EM](RAW_FRUIT_EDA_2026-11-30.md), and [reporting-state/origin/identity follow-up](MONITORING_FOLLOWUP_2026-11-30.md). The active assessment targets raw fruit before eating; broader EDA continues. The [report index](README.md) distinguishes these current extensions from historical batch snapshots.

## What is ready

Current acquisition comprises 52 source files from 27 source IDs. Forty-seven tabular files have been profiled across 340 sheets/tables. Five files are references/reports/metadata; the Access database is now extracted and its ten scientific/reference table counts are reconciled. The patulin report also contributes an explicitly transcribed aggregate table. These counts include related tables and alternative formats, rather than independent experiments.

| EDA stream | Available now | Suitable next analysis |
|---|---|---|
| Product composition | EPA pesticide formulations; 8,988 Taiwan fertiliser registrations and 33,818 declared components | Compare composition coverage, formulation identity, unknown constituents and quantity bases within comparable product categories. |
| Food residues | California and Canadian produce records; FDA food records; UK monitoring with 3,550 samples | Examine crop/matrix-specific distributions and co-occurrence, preserving tested scope, sample/portion identity and censoring. |
| Persistence and processing | 4,513 historical plant/matrix half-lives; chemical/commodity/process-specific factors | Investigate variation by substance, plant part, preparation and recorded conditions. Review study overlap before pooling. |
| Crop outcomes | Banana trial files and lettuce nutrient experiment | Describe treatment/plot outcomes and missingness without treating plants or repeated cycles as independent trials. |
| Mixtures and health references | PANORAMIX assays; OpenFoodTox; ICE endpoint/ADME records; candidate CAS bridges | Audit identity and endpoint coverage, then select a defined mixture or exposure question. Co-occurrence alone is not an interaction effect. |

The [complete EDA report](EDA_COMPLETE_2026-11-30.md) and [33-sheet Excel outputs](../../../EDA/workbooks/complete_eda_summary.xlsx) contain current findings and limitations. Earlier batch/follow-up reports remain historical snapshots.

## What is missing, and how to get it

| Missing piece | How to obtain or derive it | What it blocks |
|---|---|---|
| A common research view of chemical, crop, edible part, preparation and units | Build explicit mappings from existing CAS/PC identifiers, crop labels and source definitions. Retain original records, unknown mappings, qualifiers and provenance. Separate declared composition, measured residues and health endpoints. | Reliable cross-source joins and pooled estimates. This harmonisation is part of EDA, rather than a reason to postpone it. |
| Manufacturer composition and provisional crop/product usage profiles | Match the manufacturer's product/formulation and retain label composition with quantity bases. Infer initial rates, dilution, method, timing and frequency from traceable online examples/videos, recording original values, URL, date/timestamp and inference. Existing registered-label resources are optional references. | Reviewable automatic scenarios; farmer calculations are unnecessary. Example-based baselines are not observed farm averages, actual applications or measured food residues. |
| Application-to-edible-residue observations under known conditions | Extract suitable supervised residue trials from [FAO/WHO JMPR evaluations](https://www.fao.org/pest-and-pesticide-management/guidelines-standards/faowho-joint-meeting-on-pesticide-residues-jmpr/reports/en/) and primary study supplements. Retain formulation, rate, repeated applications, interval to harvest, crop/site, edible matrix, parent/metabolite definition and reporting limits. Some underlying records may require requests or licensed access. [FAO's trial guidance](https://www.fao.org/pesticide-registration-toolkit/registration-tools/data-requirements-and-testing-guidelines/study-detail/en/c/1186786/) explains the relevant conditions. | Estimating a food concentration from selected farming products. A product percentage and a half-life do not provide an initial edible-part concentration. |
| Consumption and population context | Select an appropriate regional food-consumption source and age/body-weight scenarios, matched to the food preparation basis. [EFSA DietEx](https://www.efsa.europa.eu/en/science/tools-and-resources/dietex) uses food concentrations and individual consumption records for chronic exposure estimation. Summary statistics and access-limited individual data have different uses. | Dietary exposure assessment from measured food concentrations. Residue monitoring by itself is not an individual's intake. |
| Applicable health reference values and mixture endpoints | Resolve exact substance/residue definitions; select route, species/population, endpoint and acute/chronic timescale. Review original assessments behind the acquired reference tables. Use shared-endpoint mixture dose-response data where applicable. Keep tank compatibility, plant damage, cell activity and human dietary risk distinct. | Supported health comparisons and interaction findings. Missing coformulants or untested combinations remain unknown. |
| A validation and reuse plan for a defined model task | Select one measurable endpoint and establish a baseline. Keep repeated plants, study references and overlapping datasets together when evaluating performance. Check dataset-specific licences and intended use; current resources include non-commercial/no-derivatives terms and unresolved permissions. | Trustworthy model training, generalisation claims and downstream redistribution. Internal descriptive EDA can continue while these are resolved. |

For broader monitoring coverage, [USDA PDP](https://www.ams.usda.gov/datasets/pdp/pdpdata) is a targeted acquisition option with sample, analytical and reference data. It can improve residue coverage, but should not be mistaken for paired records of the commercial products and application history that caused a sample's residues.

## Existing quality issues to carry into EDA

- EPA: 171 active-formulation percentage fields remain unresolved; four parsed product totals exceed 100. Check labels/bases before quantitative use. Malformed identity lines and invalid CAS values are retained separately.
- Fertilisers: total N and its forms can overlap; nitrate-N is different from nitrate mass. Oxide equivalents and soluble fractions remain distinct. Ninety-seven component declarations have missing values; an undeclared constituent is not zero.
- Monitoring: preserve detection/quantification limits, trace findings, sample/portion identity, method scope and targeted sampling. California's source-report risk-flag and commodity-count differences remain unresolved.
- Crop trials: substantial banana cycle-2 harvest missingness and no cycle-3 harvest sheet limit comparison. Do not impute these as observed yields.
- UK: retain the one identifier-year anomaly and original organic annotations. All 57 sample-detail counts reconcile with the source summaries.
- Persistence: blank condition flags do not establish field conditions. Source overlap, storage and plant part matter; the global median is not a universal application default.
- Access: the previous reader gap is resolved. Ten scientific/reference tables reconcile exactly with source row counts; system objects and one UI attachment are excluded. Historical failed/unresolved acquisition routes remain recorded separately.

## Recommended next phase

1. Review the completed file/table and crop-candidate matrices, select the first market/products/crops and one assessment endpoint. Original food and matrix labels remain available; candidate retrieval is not a validated taxonomy.
2. Harmonise identifiers and compatible units into derived research tables. Keep raw files unchanged and distinguish unknown, not tested, below-limit and measured-zero states.
3. Use the completed residue, co-occurrence, persistence/processing, composition and source-quality EDA to select a bounded hypothesis. Further EDA should follow that question or newly acquired data, using correct sample/plot/study denominators.
4. Produce a gap-ranked shortlist of crop/chemical/formulation scenarios. Acquire manufacturer-label records and online/video usage examples for the most tractable case; use paired trials and experiments to investigate and validate the health pathway.
5. Evaluate an exposure or interaction method only after that case has sufficient conditions and outcome data. The extent of human harm remains an active research target; any scenario estimate, hypothesis or validated result must state its evidence status and uncertainty.

**Readiness decision:** the first acquired-batch EDA is complete. Targeted manufacturer/usage, application-to-edible-residue, consumption and endpoint-specific work is needed before quantitative T1 health-risk prediction. No risk model has been trained.
