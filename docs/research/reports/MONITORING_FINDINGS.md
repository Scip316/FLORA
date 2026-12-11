# Monitoring states, origin comparisons and identity findings

Repository review: 2 December 2026. Source analysis/review: 30 November 2026. Retained as evidence and correlation tracking; current implementation is in the topic notebooks. Original study dates and scope remain explicit.


> Scope update, 1 December 2026: The T1 cultivation boundary covers planting through harvest. This historical monitoring analysis retains its source context and results; unresolved sampling/treatment stage does not establish harvest conditions. Post-harvest factors and washing baselines are excluded from active T1.

Date: 30 November 2026. Continues the [concentration and clustering pass](RESIDUE_CORRELATIONS.md). This pass analysed fresh fruit before eating; broader acquired-food results retain separate scope labels.

## New analyses

This pass adds source reporting-state analysis, 37 origin-label concentration comparisons, full-export chemical identity matching and origin descriptions for all 74 existing K-means/EM fits. Earlier concentrations, tests, clusters and raw files are preserved. No new dataset or clinical outcome cohort was acquired.

## 1. Include reporting states beyond exact positive concentrations

The 13,730 programme-specific sample/portion units reconcile as follows:

| Reporting state | Sample units |
|---|---:|
| At least one exact positive result | 7,259 |
| Trace only, without an exact positive | 337 |
| Source nondetection marker and no named result | 4,301 |
| Canadian screen counts all zero and no named result | 1,821 |
| Generic positive with analyte identity unresolved | 12 |
| **Total** | **13,730** |

These states describe the exported records and their tested scopes. A nondetection is not a concentration of zero, and an analyte missing from an export is not automatically a tested nondetection.

The [acquired FDA dictionary](../../../data/raw/DB097/DataDictionary2024.pdf) distinguishes code 000 (no residue found for an analysis), RES (positive reported under another analysis), and trace flags. FDA's 1,294 sample units with no named result and a code-000 marker can therefore be identified explicitly. Twelve generic positives still lack named analyte coverage. No FDA trace concentration was converted into an exact quantified result.

For the **fresh-fruit candidate labels only**:

| Programme | Exact positive | Trace only | Nondetection/zero-screen state, no named result | Total units |
|---|---:|---:|---:|---:|
| California | 1,181 | 0 | 395 | 1,576 |
| Canada | 961 | 0 | 972 | 1,933 |
| FDA | 614 | 47 | 164 | 825 |
| UK | 697 | 0 | 206 | 903 |
| **Total** | **3,453** | **47** | **1,737** | **5,237** |

Sampling designs, analytical coverage, periods and portions differ. These counts and percentages are not estimates of general market prevalence, comparisons of national food safety, or confirmation that the samples were washed edible flesh.

[Fresh-fruit reporting states (inline notebook chart)](../../../EDA/notebooks/monitoring/03_reporting_origins.ipynb)

Nondetection markers coexist with named results in 1,292 California and 2,156 FDA sample units. This can reflect different analyses or chemical scopes within a sample, rather than contradictory concentrations. Those records are retained and flagged. Canadian counts are compared with the maximum reported single-screen count; that maximum is conceptually different from a union of analytes across methods. No concentration zero is imputed in either case.

## 2. Origin-label differences in positive concentrations

The analysis compares the same chemical within the same programme, commodity and portion basis. Each retained origin label needs at least ten positive observations and at least two labels must qualify. Sparse/unknown labels remain outside that contrast, with inclusion counts recorded.

All 37 eligible comparisons use tie-corrected Kruskal H and 19,999 fixed-group-size label permutations. The implemented H statistic is checked against SciPy for every comparison. BY is the primary adjustment across this new 37-test origin family; BH is sensitivity. This is separate from the earlier 254-test family, and is exploratory rather than independent confirmation of earlier data-informed findings.

Three origin-label contrasts pass BY q ≤ 0.05, all for **fludioxonil**:

| Programme / food | Retained source labels: n and positive-result median, mg/kg | Total n | BY q |
|---|---|---:|---:|
| California / cherry | California: 14, 0.150; Chile: 22, 0.745 | 36 | 0.0078 |
| California / plum | California: 33, 0.330; Chile: 27, 0.800 | 60 | 0.0466 |
| UK / apple | France: 12, 0.0715; South Africa: 16, 0.850 | 28 | 0.0078 |

These are selected, detected-positive distributions. They do not identify application history, establish an effect of geography, show that one origin is generally safer, or measure overall consumer exposure. Source labels mix geographic levels: California is a state while Chile is a country; FDA's origin codes are a different level again. Cultivar, season, storage, treatment and sampling mix may explain differences. No post-hoc claim about other origins is inferred.

The other 34 comparisons remain in the output. A nonsignificant result is not evidence of equal treatment or equal safety.

## 3. Expand identity matching beyond UK-listed analytes

The preceding pass reused aliases resolved through the UK monitoring list. This pass checks all 309 measured analyte labels against the entire acquired OpenFoodTox reference export, using the same exact whitespace/case-normalised alias policy. No fuzzy matching or guessed CAS identities are introduced.

There are **181 uniquely matched labels**, compared with 106 available through the earlier restricted map. Every previous resolved mapping is checked and preserved. Ambiguous and unmatched candidates remain visible.

| Programme | Earlier matched labels | Full-export matched labels | Additional positive analyte records matched |
|---|---:|---:|---:|
| California | 69 | 115 | 1,579 |
| Canada | 29 | 58 | 1,157 |
| FDA | 73 | 135 | 1,337 |
| UK | 106 | 106 | 0 |

The additional 4,073 records are newly linked existing measurements, not new laboratory measurements or validated health conclusions. Labels repeated across programmes/scopes are not independent chemical identities. Combined-definition candidates are flagged and excluded from individual parent/metabolite pairing.

## 4. Additional parent/by-product cases

Following explicit reference relationship UUIDs yields **48 same-sample parent/metabolite measurement rows**, up from 46. Fresh-fruit rows increase from three to five. The additions are **malathion/malaoxon** in one California blueberry sample and one California blackberry sample.

The existing fresh-fruit cases are thiamethoxam/clothianidin in two UK grape samples and one FDA strawberry sample. The exported table preserves each measured concentration, identity link, historical oral-reference endpoint coverage and the child/parent mass-concentration ratio. That ratio is neither metabolic yield nor relative toxicity.

The acquired export has parent oral-reference coverage for the two new cases, but no corresponding malaoxon ADI/ARfD rows in the extracted endpoint set. This is a coverage gap in this dataset, not proof that toxicological research is absent.

No parent/metabolite cohort has twenty paired observations, so **no new concentration correlation or cluster is forced for those pairs**. Their co-reporting does not prove conversion in fruit, a tank-mixing reaction or harm to people. More separately measured pairs and applicable exposure/endpoint evidence are needed.

## 5. Explain the existing clusters using source context

All 74 existing K-means/EM fits receive origin-by-group tables without refitting or relabelling them. Cramér's V is reported as an unadjusted descriptive category association for 52 fits; it is undefined for 22 fits lacking variation in origin or cluster assignment. Undefined values remain missing rather than zero. No p-values are assigned to this post-fit description.

For example, the California cherry GMM profile has V about 0.602 across 33 samples and three origin labels. Some concentration group structure therefore merits origin-stratified follow-up. Sparse cells, existing tiny/unstable clusters and selection of both concentration axes limit interpretation. This is not proof that origin causes a cluster or predicts food safety. Link `analysis_id` back to the earlier size/stability review before using any grouping.

## Deliverables and reproduction

- [Review workbook](../../../EDA/workbooks/monitoring_followup.xlsx): 17 sheets, including the guide and sixteen top-level CSV tables.
- [Sample states](../../../data/derived/T1/monitoring_followup/sample_reporting_states.csv), [state summary](../../../data/derived/T1/monitoring_followup/reporting_state_summary.csv) and [scope checks](../../../data/derived/T1/monitoring_followup/reporting_scope_checks.csv).
- [Origin tests](../../../data/derived/T1/monitoring_followup/origin_concentration_tests.csv), [group distributions](../../../data/derived/T1/monitoring_followup/origin_concentration_groups.csv) and [eligibility gaps](../../../data/derived/T1/monitoring_followup/origin_test_eligibility.csv).
- [Full identity audit](../../../data/derived/T1/monitoring_followup/full_identity_audit.csv), [identity coverage extension](../../../data/derived/T1/monitoring_followup/identity_coverage_extension.csv) and [expanded parent/metabolite measurements](../../../data/derived/T1/monitoring_followup/expanded_same_sample_parent_metabolite.csv).
- [Cluster-origin descriptions](../../../data/derived/T1/monitoring_followup/cluster_origin_descriptions.csv), [cell counts](../../../data/derived/T1/monitoring_followup/cluster_origin_counts.csv), [metrics](../../../data/derived/T1/monitoring_followup/run_summary.json) and [validation](../../../data/derived/T1/monitoring_followup/validation.json).

```powershell
python EDA/scripts/notebook_support.py monitoring_followup --rebuild --sample
python EDA/scripts/notebook_support.py monitoring_followup --rebuild
```

Sample outputs are separate. Validation reconciles the 13,730 source units and 20,943 positive analyte records, retains all previously resolved identities, checks the omnibus statistic against SciPy, verifies earlier input hashes and all 52 raw-file hashes, and checks exported workbook/CSV dimensions. The previous 74 cluster fits and 254-test results remain unchanged.

Follow-up proposed at this report date included linked application histories, paired as-sold/washed concentrations and parent/by-product measurements. Washing/storage remain historical research context, excluded from current cultivation scenario factors. Linking products, interactions and food to human health needs applicable endpoint, route, dose and duration evidence.

Method references: [SciPy Kruskal–Wallis](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.stats.kruskal.html), [permutation testing](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.stats.permutation_test.html), [categorical association](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.stats.contingency.association.html).
