# Residue correlations and concentration clusters

Repository review: 2 December 2026. Source analysis/review: 30 November 2026. Retained as evidence and correlation tracking; current implementation is in the topic notebooks. Original study dates and scope remain explicit.


> Scope update, 1 December 2026: The T1 cultivation window is planting through harvest. This dated report retains its original broader scope and results. Post-harvest evidence is background; stage-unknown monitoring is not automatically harvest data. Washing is not an active assessment baseline.

Date: 30 November 2026. Original analysis scope at the report date: fresh fruit through ordinary washing, immediately before eating. This is outside the current cultivation scenario boundary. The completed pass retains background foods in separate cohorts.

## Outcome

The earlier source-specific EDA remains complete for **52 acquired files / 27 source IDs / 340 profiled tables**. This extension produced **254 association tests** and fitted both clustering methods to **37 eligible concentration profiles**: **74 selected fits**, a 370-candidate selection grid and 1,480 subsample refits. Fresh-fruit candidates account for 22 profiles / 44 method fits.

The [140-hypothesis pass](HYPOTHESIS_FINDINGS.md), its register and earlier results are preserved. This extension is a separate exploratory testing family using some of the same data, not independent confirmation of that pass. Human-health prediction remains unresolved.

## Data and target

The target is a separately reported exact positive concentration in mg/kg, retaining the food, analyte definition, programme and sample/portion basis. Co-detected concentrations supply additional numeric fields. Different chemicals are not added into a toxicity score.

| Programme | Source sample units | Exact-positive analyte records | Fresh-fruit candidate records | Association tests |
|---|---:|---:|---:|---:|
| California 2023 | 3,544 | 7,011 | 4,070 | 106 |
| Canada 2009–2010 | 3,078 | 2,200 | 1,696 | 33 |
| FDA FY2024 | 3,558 | 6,673 | 2,485 | 6 |
| UK 2025 | 3,550 | 5,059 | 2,118 | 109 |
| Total | 13,730 | 20,943 | 10,369 | 254 |

There are 32,283 adapter rows. FDA rows here are already-selected named analytical records, not every physical line in its original release. Sample totals include units without exact positive results. FDA portions are distinct units, not people.

Fresh-fruit candidates contribute **10,369 positive analyte records / 3,453 programme-specific positive sample units**. The 128 source-food/portion labels map to 44 fruit/group labels, including combined categories; these are not 44 validated species profiles. Commodity labels do not verify raw preparation, washing or edible flesh. Banana-blossom vegetable labels are excluded from the fruit class.

Existing UK/FDA source adapters, strict numeric parsing and rank-correlation logic are reused. Narrow California/Canada concentration adapters preserve the existing sample-selection rules. California ppm by mass and Canadian micrograms/gram are represented as mg/kg; original units/values remain. FDA M follows the previously documented ppm mapping. Trace, nondetection/screen-summary, nonnumeric and nonpositive states are excluded from this positive-concentration target without assigning zero. Repeated identical sample/analyte results are collapsed only in the derived view; conflicting values would be excluded and audited. Raw rows remain intact.

## Association findings

All source-food/portion cohorts were scanned, including background foods. Chemical pairs require at least twenty complete positive observations and variation on both axes. Date comparisons additionally require four dates. Organic-annotation comparisons require ten observations in each of two known annotation groups; unmarked UK samples are not certified conventional.

The extension contains **90 chemical-pair and 164 metadata tests**. Fresh-fruit candidates account for 52 pair and 103 metadata tests. Every test receives 19,999 two-sided rank permutations and adjustment across this 254-test family: Benjamini–Yekutieli (BY) primary, Benjamini–Hochberg sensitivity. Minimum Monte Carlo p is 0.00005. These data-informed screens retain exchangeability and unmeasured farm/batch limitations. Q-values do not cover all past/future project tests.

**Fifteen associations pass BY q ≤ 0.05; twelve concern fresh-fruit candidates:**

| Programme | Food | Fields | Paired n | Spearman rho | BY q |
|---|---|---|---:|---:|---:|
| California | Apple | Fluxapyroxad / pyraclostrobin | 20 | 0.765 | 0.0311 |
| California | Lemon | Fludioxonil / imazalil | 38 | 0.625 | 0.0078 |
| California | Orange | Azoxystrobin / fludioxonil | 20 | 0.866 | 0.0078 |
| California | Orange | Imazalil / thiabendazole | 75 | 0.422 | 0.0299 |
| Canada | Apple | Sampling date / diphenylamine | 77 | -0.623 | 0.0078 |
| Canada | Apple | Captan / phosalone | 103 | 0.386 | 0.0141 |
| FDA | Orange | Imazalil / thiabendazole | 23 | 0.779 | 0.0194 |
| UK | Mango | Azoxystrobin / fludioxonil | 62 | 0.784 | 0.0078 |
| UK | Strawberries | Boscalid / pyraclostrobin | 31 | 0.932 | 0.0078 |
| UK | Strawberries | Cyprodinil / fludioxonil | 41 | 0.853 | 0.0078 |
| UK | Strawberries | Difenoconazole / fluxapyroxad | 22 | 0.866 | 0.0078 |
| UK | Strawberries | Fluopyram / trifloxystrobin | 42 | 0.882 | 0.0078 |

Eleven are chemical-pair relationships; one concerns sampling date. Sampling date is not time since application, so the Canadian apple result is not a decay-rate estimate.

**Orange imazalil/thiabendazole** is the only eligible fresh-fruit pair appearing in more than one programme in this scan. California and FDA show positive direction agreement. Their populations, years, portions and analytical scope differ; do not pool them or treat agreement as causal proof. Descriptive sample-bootstrap intervals are approximately 0.189–0.614 and 0.565–0.889 respectively. Leaving one sample out retains a positive coefficient in both. The 55 origin-stratified, bootstrap and influence rows are post-screen descriptions, not extra confirmatory tests; unrecorded farm/batch dependence remains unresolved.

[Fresh-fruit concentration associations (inline notebook chart)](../../../EDA/notebooks/monitoring/02_concentrations_clusters.ipynb)

This selected display shows the twelve largest absolute fresh-fruit pair coefficients. Every weak/nonsignificant result remains in the association CSV. Co-detection and correlation do not establish chemical reaction, toxic synergy or harm from eating the fruit.

## K-means and EM/Gaussian mixtures

Pair profiles require thirty complete positive samples, ten distinct joint values and two varying axes. One all-eligible-feature profile is also checked per cohort, requiring at least max(30, ten times the field count) complete cases. Missing analytes are never filled with zero. Of 405 pair/profile candidates, 37 qualify: 35 pairs and two multivariate profiles. All 22 fresh-fruit profiles are pairs; the two qualifying multivariate profiles belong to the broader food context.

Both methods use log10 concentrations followed by within-cohort standardisation:

- K-means: k=2–6, twenty initialisations; choose the largest silhouette among valid candidates.
- EM/GMM: full covariance, one to five components, ten initialisations, regularisation 0.0001, up to 1,000 iterations; choose lowest BIC among converged candidates. Keep the one-Gaussian baseline.
- Stability: twenty 80% subsamples, refitting standardisation and the selected model with five initialisations. Compare full-cohort assignments using adjusted Rand index (ARI).

| Fresh-fruit method | Fits | Without heuristic review flags |
|---|---:|---:|
| K-means | 22 | 13 |
| EM/GMM | 22 | 5 |

Overall, 32/74 fits have no review flag; in fresh fruit, 18/44. Flags identify a group under five samples, median ARI under 0.7, or selection of one Gaussian with no partition. These are exploratory checks; passing is not external validation or a safety classification. K-means starts at two groups and cannot itself establish that natural groups exist. GMM can prefer one component.

For the original mango pair (n=62), K-means selects three groups (smallest five; median ARI about 0.908). GMM selects three components (smallest three; median ARI about 0.347) and remains fragile. This twenty-subsample, refitted-preprocessing protocol differs from the earlier thirty-subsample fixed-scaling analysis; the ARIs are not independent validation or evidence of improved health prediction.

Concentrations define the groups, so differences on those axes are descriptive rather than held-out prediction. Rounding, co-detection selection and source/treatment patterns may explain structure. Group IDs and membership probabilities are not safe/unsafe labels. FDA's orange pair has 23 samples: enough for correlation, below the thirty-sample clustering gate. Banana also lacks an eligible co-detected pair in this pass; no fit is forced.

## By-products and health links

Existing explicit OpenFoodTox relationships and unambiguous exact-name mappings yield **46 same-sample parent/metabolite rows**, including **three fresh-fruit rows**: thiamethoxam/clothianidin in two UK grape samples and one FDA strawberry sample. Reference relationships plus co-measurements do not establish where or whether conversion occurred in those samples.

The alias map is limited to identities resolved by the existing UK/OpenFoodTox adapter. Other unmatched programme names remain unresolved. The 948 explicitly labelled UK sum/partial-sum records retain their definitions; component concentrations are not invented. Naming conventions differ elsewhere, so this is not a complete count of every aggregate definition across programmes.

The [earlier health-reference pass](HYPOTHESIS_FINDINGS.md#by-products-an-explicit-but-incomplete-bridge-to-health-information) retains oral-reference and ADME coverage. Reference endpoints are not clinical outcomes paired to these samples. No disease predictor, internal-dose conversion or mixture-safety verdict is inferred. More separately measured parent/by-product pairs are needed for those models.

## All-data coverage and interpretation

The [acquired-file coverage](../../../data/derived/T1/raw_fruit/acquired_file_coverage.csv) accounts for every acquired file. Earlier growth, product/fertiliser, composition, persistence, processing, mixture, cell, biomarker and health-reference EDA remains available in the [complete report](ACQUIRED_DATA_FINDINGS.md). Concentration analysis does not replace those streams.

The [stage readiness table](../../../data/derived/T1/raw_fruit/stage_data_readiness.csv) retains thirteen streams. Continue further EDA as compatible measurements become available. Current gaps are:

The historical pass identified gaps in paired washing/preparation, coating, packaging and storage observations; those remain background outside cultivation scenario inputs. Current priorities are applicable chemical/endpoint evidence and, later, growth-period formulation/application histories linked to measured crop/part outcomes at harvest, including separately measured parent/by-products. DB104 remains an unacquired exposure-background lead. Catalogue pointers are not observations.

The [work plan](../../TODO.md) owns current priorities. Manufacturer-label composition and traceable example-based usage retain their distinct roles under [T1](../../specifications/T1_FOOD_ASSESSMENT.md).

## Deliverables and reproduction

- [Excel workbook](../../../EDA/workbooks/raw_fruit_eda.xlsx): 23 sheets, including the run guide and 22 top-level CSV tables.
- [Decision audit](../../../data/derived/T1/raw_fruit/source_record_decisions.csv), [target records](../../../data/derived/T1/raw_fruit/target_records.csv) and [cohort coverage](../../../data/derived/T1/raw_fruit/cohort_coverage.csv).
- [Associations](../../../data/derived/T1/raw_fruit/association_contrasts.csv), [cross-programme comparison](../../../data/derived/T1/raw_fruit/cross_programme_pair_comparison.csv) and [sensitivities](../../../data/derived/T1/raw_fruit/fruit_signal_sensitivity.csv).
- [Model grid](../../../data/derived/T1/raw_fruit/model_selection_grid.csv), [selected fits](../../../data/derived/T1/raw_fruit/cluster_selections.csv), [stability](../../../data/derived/T1/raw_fruit/cluster_stability.csv), [assignments](../../../data/derived/T1/raw_fruit/cluster_assignments.csv) and [concentration summaries](../../../data/derived/T1/raw_fruit/cluster_concentration_summaries.csv).
- [Parent/metabolite measurements](../../../data/derived/T1/raw_fruit/same_sample_parent_metabolite.csv), [metrics](../../../data/derived/T1/raw_fruit/run_summary.json) and [validation](../../../data/derived/T1/raw_fruit/validation.json).

```powershell
python EDA/scripts/notebook_support.py raw_fruit_eda --rebuild --sample
python EDA/scripts/notebook_support.py raw_fruit_eda --rebuild
```

The sample exercises numeric/trace exclusions, sample bases, insufficient strawberry pairs, Canadian apple profiles and the known mango cohort. Full validation reconciles all selected assignments/group sizes, 1,480 subsample fits, sample/analyte uniqueness, units, multiplicity bounds and every workbook/CSV header and row count. All 52 raw hashes, 340 earlier table statuses and source-specific output paths are checked. Raw measurements, the supplied PDF, catalogues and the original hypothesis outputs remain preserved.

Methods: [scikit-learn clustering](https://scikit-learn.org/1.6/modules/clustering.html), [Gaussian mixtures/EM](https://scikit-learn.org/1.6/modules/mixture.html), [SciPy multiplicity control](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.stats.false_discovery_control.html).
