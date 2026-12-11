# Acquired-data findings

Repository review: 2 December 2026. Original acquired-data assessment: 30 November 2026. Source dates, values and limitations are retained; notebooks provide the maintained implementation.


## Completion and outputs

The first comprehensive descriptive and structural EDA of **all 52 acquired files from 27 source IDs is complete**. This includes 47 tabular files containing **340 sheets/tables**, plus five reference/report/metadata files. The previously unread Access database is now extracted and analysed. The apple-patulin PDF also contributes an explicitly transcribed aggregate results table. Reference sheets, alternative views and calculation tools are classified according to their role, rather than counted as independent experiments.

“Complete” refers to this acquired batch and this first EDA pass. It does not mean every discovery-catalogue entry has been downloaded, every possible correlation has been tested, or a general health predictor has been validated. Acquisition failures and unresolved routes remain visible in the manifest.

- [33-sheet complete EDA workbook](../../../EDA/workbooks/complete_eda_summary.xlsx): results, file/table completion, crop candidates and an index of derived CSVs.
- [File completion matrix](../../../data/derived/Shared/profiles/eda_file_completion.csv): all 52 files, original URLs, hashes, analysis stream and output locations.
- [Table completion matrix](../../../data/derived/Shared/profiles/eda_table_completion.csv): all 340 profiled tables, their role and analysis references.
- [Derived-table index](../../../data/derived/Shared/profiles/eda_artifact_index.csv): navigation to the other 106 CSV exports; long-form records remain outside Excel where appropriate.
- [Baseline metrics](../../../EDA/metadata/metrics.json), [expanded metrics](../../../EDA/metadata/complete_metrics.json), [completion counts](../../../EDA/metadata/completion.json) and [environment](../../../EDA/metadata/complete_environment.json).

All 52 raw-file SHA-256 hashes were verified. No source observations were overwritten, and no missing residues, unreported constituents or health outcomes were invented. Earlier acquisition drafts have been consolidated here; the final acquired-file inventory is authoritative.

## Findings by topic

### Farming products and declared ingredients

**EPA PPIS, DB044:** 19,629 registrations have active status in the acquired export. Of these, 19,409 have formulation records: 27,605 ingredient rows covering 1,220 PC codes; 5,459 products list multiple active ingredients. These are registrations across use sectors, not a produce-only catalogue or proof of current manufacturer directions.

The site analysis covers 1,053,302 associations for 18,380 active-status products. Selected banana/apple/tomato/lettuce/cucumber/strawberry keywords retrieve 23,406 candidate associations, with no unmapped site codes in the analysed active subset. The original descriptors remain available for review. A site association does not establish an appropriate application rate or exact market formulation.

Composition quality remains a real constraint: 220 active-status products lack a formulation record; 171 percentage strings remain unresolved; four parsed totals exceed 100. Malformed name/CAS lines and invalid CAS entries are isolated. Declared active ingredients are not necessarily a complete account of coformulants.

**Taiwan fertilisers, DB101:** 8,988 registrations, 614 company labels and 33,818 component declarations across 45 component labels. Total nitrogen is declared for 6,259 products and nitrate-N for 1,014. Ninety-seven component values are missing. These declarations provide a useful starting catalogue; manufacturer-label matching and quantity bases still need confirmation. Total N, its forms, soluble fractions and oxide equivalents cannot all be added together. Nitrate-N is not nitrate mass.

### Chemicals actually found in food

| Monitoring source | Denominator used | Samples/portions with multiple named residues | Interpretation |
|---|---:|---:|---|
| California 2023, DB099 | 3,544 original produce sample IDs | 1,536 | Source-specific sample co-occurrence. |
| FDA FY2024, DB097 | 3,558 original-food portions from 3,528 sample IDs | 1,626 | Portion identity matters; food scope extends beyond fresh produce. |
| Canada, DB098 | 3,078 sample IDs | 598 | All source screening-count checks agree. |
| UK 2025, DB090 | 3,550 sample IDs | 1,292 | All 57 sample-detail counts reconcile with source summaries. |

These datasets establish that residues can be present together. They do not establish that a pair reacts, causes synergistic toxicity, or arose from particular commercial products. Sampling designs, methods, crops and periods differ; the table is not a ranking of countries or consumer risk.

California's maximum is 16 named residues per sample and the UK's is 22 parsed residue definitions. California contains 1,380 exact duplicate rows and 1,292 IDs with both a NONDETECT record and a named detection; distinct sample/analyte handling prevents naïve double counting. Its 18 source health-risk-flagged samples differ from the accompanying report's 20; this disagreement remains unresolved. FDA includes 2,583 trace-flagged named rows, 2,580 named rows without numeric concentrations and 12 portions with a generic positive flag but no named analyte. Unknown coverage is retained.

Observed pairs worth investigating include imazalil–thiabendazole and boscalid–pyraclostrobin. Pair frequency is a prioritisation signal, not an interaction coefficient. Original crop/matrix context is required before selecting a pair for further work.

**Historical FDA Total Diet Study, DB057:** all 46 archived text tables were analysed: 1,334,642 analytical rows, comprising 231,813 element, 1,087,302 pesticide and 15,527 radionuclide rows. These source-row counts include 765 exact duplicates, including 750 in the 2013 pesticide file; duplicates are flagged rather than silently removed. The 1,131,696 source-zero records are retained as reporting states rather than chemical absence. Analyte/year/unit summaries and food coverage are exported. The 2003–2017 files change method/schema and reporting scope; they cannot be pooled into a simple modern trend or detection prevalence. FDA also identifies quality concerns affecting nickel reporting in 2014–2016. [FDA historical study notes](https://www.fda.gov/food/fda-total-diet-study-tds/fda-total-diet-study-tds-1991-2017) and its [file key](https://www.fda.gov/media/93359/download) explain reporting conventions.

**FDA PFAS 2024, DB058:** 90 food rows × 28 analytes = 2,520 result cells. There are 2,350 below-MDL cells, 156 not-reported cells and 14 numeric findings across six food labels. Eleven numeric findings carry the source's italic trace flag. These flags distinguish detection from reliable quantification; the limited food basket does not establish general dietary prevalence or farm-product causation.

**BfR prepared-food metals, DB096:** 869 pooled-food records per substance. Lower/upper-bound results differ in 279 cadmium and 333 arsenic records. Food-group distributions retain their bounds and mg/kg basis. These are composite food pools; total arsenic cannot be relabelled as inorganic arsenic.

### Persistence, processing and an existing exposure case

**Plant dissipation, DB102:** 4,513 half-life records across 346 substance labels and 183 plant labels, linked to 811 references. The pooled descriptive median is 3.83 days, with a 0.02–918.4 day range. The extreme record concerns cold-stored pepper fruit. Storage, matrix, conditions and source overlap matter; this median is unsuitable as a universal default. There are 4,011 reported and 502 calculated values; 23 records have missing/invalid CAS values. Identity matching retrieves candidates for 169 active-product PC codes, without establishing an exposure relationship.

**Processing, DB040:** 22,880 individual evaluation rows with 2,838 study-reference labels, alongside 4,564 aggregated median-factor records. Among 2,132 reliable, unqualified median factors, 1,439 are below one, 30 equal one and **663 exceed one (31.1%)**. Processing can therefore reduce or increase concentration depending on the chemical, commodity and process. A concentration factor alone does not measure consumed dose or harm. Qualified factors and unacceptable/indicative studies remain separate from exact reliable values.

[Processing-factor directions (inline notebook chart)](../../../EDA/notebooks/source_coverage/03_coverage_findings.ipynb)

**FSANZ apple patulin, DB085:** the 2023 report summarises 299 Australian samples collected in 2021–2022; 193 were above its 5 µg/kg reporting limit. Its maximum was 532 µg/kg. Table 3 was transcribed with explicit subset/subtotal labels so cloudy juice and all-juice totals are not added again. Page 10 reverses the cloudy-juice LB/UB means; the table's LB 35 / UB 37 µg/kg values are retained and the disagreement recorded.

The report combines food concentrations with consumption and a health reference value, concluding no food-safety concern for its assessed general-food-supply scenarios. This is an existing worked exposure-assessment example, not a demonstration of a fertiliser/pesticide interaction or a transferable verdict for every consumer. See the [original report](../../../data/raw/DB085/Survey-of-patulin-in-apple-juice-and-other-apple-products_Report.pdf).

### Growth conditions and crop outcomes

**Banana, DB021:** 200 plant IDs, five treatment bundles and four plots per treatment. Harvest data contain 400 plant-cycle rows; cycle 1 treatment means range from 21.93 to 23.31 kg and cycle 2 from 30.24 to 33.14 kg. However, 98/200 cycle-2 bunch weights are missing, compared with 4/200 in cycle 1; cycle 3 has no harvest table. Repeated plants and plots are not independent experiments, and differing N rates/cover crops prevent a simple causal ranking of fertiliser products.

The expanded pass also covers 690 climate rows, 4,400 growth observations, 600 flowering rows, soil/cover-crop summaries, 20 dry-matter plant records and 151 dated treatment/practice entries. Cycle 3 lacks 197/200 flowering dates. Source plant-density units and treatment bundles need review before quantitative scenario reuse. These files contain growth and management information, not measured edible pesticide residues or human outcomes.

**NRCB banana workbook, DB012:** six cultivar sheets with 90 formula cells. This is a calculator, not a dataset of observed farmer applications or residue outcomes.

**Lettuce, DB079:** 379 parsed harvest plant rows across three systems per treatment. Treatment 1 system means are 57.01–58.58 g fresh yield, versus 46.78–47.01 g for Treatment 2. Nutrient-solution EDA adds 756 recorded cells and 252 matched pre/post-dose comparisons. Solution nitrate-N profiles differ across series; dates, systems and treatments remain separate. Concentrations in solution are not concentrations in the edible lettuce.

[Lettuce solution series (inline notebook chart)](../../../EDA/notebooks/source_coverage/03_coverage_findings.ipynb)

Some dilution entries were stored as Excel times, and EC units are unresolved in the extracted layout. The economic worksheet's calculations are preserved as source claims; its plant-level significance tests have not been adopted as validated treatment effects. No control harvest block was recovered; control solution readings remain separate.

### Mixtures, cells, toxicology and human internal exposure

**PANORAMIX, DB001:** 80,738 response rows across eight assay sheets and 823 endpoint/chemical/unit response groups. The 29 defined mixtures have 696 component rows; all checked composition fractions sum to one. There are 534 published model-statistic rows. Dose-range, response-range and endpoint coverage are exported. These data can support defined mixture-method research; a synergy claim still requires an explicit null model, aligned assay conditions and uncertainty analysis.

**EPA mixture inputs, DB004:** 21 input mixtures are checked for aliquot/component structure. Other sheets and the PFAS CSV describe preparation and identity. They are not experimental outcome labels and are not combined with unrelated food-monitoring samples.

**ICE, DB028:** 3,654 ADME, 10,352 cancer, 138,326 developmental/reproductive, 2,268 in-vivo endocrine and 12,477 in-vitro endocrine records. Numerical summaries retain species, routes, endpoints, assays and units. Coverage of a chemical or endpoint is not proof of a harmful effect at dietary doses.

**OpenFoodTox, DB005:** 7,890 reference-substance rows support chemical matching. Separately, there are 19,747 toxicological-reference-value export rows and 38,808 human-health study export rows. The latter resolve to 16,089 distinct document UUIDs: flattened rows must not be counted as independent studies. Reference-value field coverage and study/entity repetition are exported, without averaging incompatible health thresholds. Existing exact-CAS candidates connect active-product PC codes to OpenFoodTox (477 codes) and ADME (273 codes); these are identity links requiring applicability checks.

**IARC Exposome Explorer, DB060:** 13,676 aggregate biomarker records across 68 biospecimen labels, 60 unit labels and 1,045 biomarker labels; 5,692 records are linked subgroups. Another file contains 457 microbial-metabolite records. These are published summaries, not 13,676 independent participants or product-specific exposure histories. Different matrices and units remain separate.

**DILIrank, DB054:** 1,336 drugs in the latest acquired reference release. This provides related liver-injury research context; it does not supply food-dose or farming-product outcome labels. Releases are not pooled.

### Natural food composition and other contact chemicals

**CoFID, DB070:** 2,887 food rows in each of 13 component tables, but only 2,886 distinct food codes. Code `13-669` is reused for roasted aubergine and raw watercress. A join on food code alone would be unsafe. Fatty-acid tables use different denominators from per-100-g-food tables; their values remain separate.

**West African table, DB067:** 1,028 food records. The 39- and 57-component views refer to the same food-ID set and are not added together. The supporting EDA includes 440 yield-factor entries, 58 retention-factor rows and 195 recipe headers, treated as calculation/reference context.

**FAO phytate collection, DB066:** 3,377 food records across 18 food-group sheets, retaining processing, component definitions and fresh/dry basis information. Values/ratios with different definitions are not pooled into a single phytate score.

**USDA flavonoids, DB068:** ten scientific/reference tables were extracted and reconciled exactly to the database's table-header row counts: 512 food descriptions, 3,641 summary values and 24,130 individual-value records. Six food descriptions also appear in the separate raspberry/cranberry reference table. Summary, individual, converted and special-reference records remain distinct. The reader needed a narrow primary-key metadata correction for edited column IDs; upstream row decoding was retained. System objects and one Access UI attachment are excluded from scientific tables. See [USDA's release documentation](https://www.ars.usda.gov/northeast-area/beltsville-md-bhnrc/beltsville-human-nutrition-research-center/methods-and-application-of-food-composition-laboratory/mafcl-site-pages/flavonoids/) for interpretation.

**Food-contact chemicals, DB086–DB087:** 5,061 migration-inventory identifier rows and 12,285 FCCdb inventory rows; 1,378 validated CAS numbers overlap. The acquired S112 files are chemical inventories rather than a table of migration concentrations. Their presence does not establish dose, migration into a particular fruit or harmful dietary interaction.

## What the combined EDA supports

We have substantial, complementary information for a research system: declared ingredients, food co-occurrence, persistence, processing, crop outcomes, food composition, toxicology endpoints and biomarker summaries. The [crop-candidate matrix](../../../data/derived/Shared/crops/crop_source_candidate_coverage.csv) locates banana, apple, tomato, lettuce, cucumber and strawberry streams while retaining original labels and preparation context. It is keyword retrieval, not a validated crop taxonomy or a matched sample cohort.

The central missing bridge is still **application history → edible-food concentration → consumed dose → endpoint-specific response**, with mixture composition and timing represented along that path. Matching CAS numbers or crop names does not create those observations. A manufacturer's composition and an online usage example can define a provisional scenario; neither establishes its resulting food residue.

The EDA therefore supports selecting bounded hypotheses and building traceable scenario calculations. It does not support a universal “these products make this food poisonous” rule, an estimate of individual disease probability, or training a general human-harm predictor from the current heterogeneous rows. The extent of harm remains a research target, rather than an assumed conclusion.

## Current interpretation and next research

These source-specific findings support the current product/substance/interaction/food/human-health evidence chain. Compatible application, crop/part, exposure and endpoint observations remain necessary to establish missing causal links. Post-harvest preparation is background and washing is not a baseline. See the [current work plan](../../TODO.md).

## Source-specific checks retained from acquisition follow-up

Taiwan's acquired snapshot has 97 missing component values, no unparsed nonempty component values or repeated product/component keys, and no unparseable validity dates. Forty-three records had validity dates before 30 November 2026; this is a dated snapshot flag, not current market authorisation. Nutrient percentages retain their original mass/volume uncertainty, nitrogen forms, oxide equivalents and microbial-declaration units.

The historical dissipation collation has 2.5th/97.5th percentiles of 0.608/28.14 days. Forty-eight records carry a cold-storage flag and 21 a greenhouse flag; blanks mean unrecorded conditions. The workbook identifies version 1.1, built 3 January 2013, with publisher checksum corroboration. These summaries are not farm-specific prediction intervals.

The acquired UK workbook contains 115 sheets: an introduction, 57 sample-detail tables and 57 analytical summaries. Of 3,550 sample IDs, 2,628 are Great Britain and 922 Northern Ireland; 6,685 result entries include 5,059 named residue-definition entries. All 57 sample counts reconcile. Original qualifiers remain intact: 452 samples carry Organic in the ID field, 52 named results say No MRL, and strawberry ID 5730/2026 has a source sampling date of 2 September 2025. That identifier is retained with an anomaly flag. An absent result does not imply the analyte was tested or absent.

The [original acquisition manifest](<../../../research notes/acquisition/acquisition_manifest.csv>) retains successful routes, earlier failures, source dates, byte counts and hashes. The complete derived CSVs retain the detailed observations underlying these findings.

## Reproduction

Use the [pinned research dependencies](../../../EDA/requirements.txt) in the chosen project Python environment, then run from the repository root:

```powershell
python EDA/scripts/notebook_support.py eda --rebuild
python EDA/scripts/notebook_support.py complete_eda --rebuild
python EDA/scripts/notebook_support.py finish_eda --rebuild
```

The source-profile notebook supports extra analysis options after the helper's `--`: `--only GROUP ...` for selected groups and `--access-package-path PATH` for an isolated Access-reader installation. All 15 expanded analysis groups completed without unresolved analysis errors. Long raw/derived CSVs are retained separately from the summary workbook. No application pipeline or trained risk model is implemented by this EDA.
