# Hypothesis findings and evidence gaps

Repository review: 2 December 2026. Source analysis/review: 30 November 2026. Retained as evidence and correlation tracking; current implementation is in the topic notebooks. Original study dates and scope remain explicit.


Date: 30 November 2026. This extends the [acquired-batch EDA](ACQUIRED_DATA_FINDINGS.md). The historical pass selected **measured residue concentration in food**, including by-products and health-reference links. Current T1 work links products, substances, interactions, growing food and human health; post-harvest analyses remain background. Manufacturer labels and traceable usage examples remain the intended product inputs under the [T1 policy](../../specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy).

## What was done

Created a [140-hypothesis register](<../../../research notes/hypotheses/hypothesis_register.csv>) and [target/method contract](<../../../research notes/hypotheses/README.md>). The questions cover food residues, co-detected concentrations, processing, persistence, crop response, cell assays, explicit metabolite links and human outcomes. They are exploratory and informed by the earlier EDA and a pilot inspection; this is not a blinded preregistration.

| Outcome | Hypotheses | Meaning |
|---|---:|---|
| Association analysis | 32 | Eligible within-food/chemical concentration contrasts were run. |
| Descriptive analysis | 45 | Processing, persistence, plot-level crop or assay patterns were described without unsupported independent-observation inference. |
| Identity/endpoint coverage audit | 10 | By-product, oral reference-value and ADME links were examined. |
| Insufficient comparable records | 25 | The proposed comparison lacks enough comparable observations or variation. This is not evidence of no effect. |
| Needs paired exposure/outcome data | 28 | The current tables cannot answer the application, digestion, internal-dose or human-effect question. Missing requirements are recorded individually. |
| **Total** | **140** | Every registered ID has a result or explicit data-gap status. |

There are **107 numerical association contrasts**, including **88 inferential concentration contrasts**. All 88 received global multiplicity adjustment; the other 19 remain descriptive. The broader descriptive analyses also include distributions, matched-condition summaries and 2,154 within-study assay curves. These counts are not numbers of independent experiments or people.

Results are saved in the [review workbook](../../../EDA/workbooks/hypothesis_eda.xlsx), [hypothesis outcomes](../../../data/derived/T1/hypotheses/hypothesis_results.csv), [association table](../../../data/derived/T1/hypotheses/association_contrasts.csv) and [run summary](../../../data/derived/T1/hypotheses/run_summary.json). Raw source files remain unchanged, with all 52 SHA-256 values verified.

## Selected target and eligibility

The primary source is UK 2025 monitoring, DB090. The target is an exact, positive, reported concentration in mg/kg for a specific food and residue definition. Different chemicals, combined definitions, foods and monitoring programmes are not pooled into a single concentration or toxicity score.

The worked example is **mango / fludioxonil**: 113 samples have a reported fludioxonil result. A subset of **62 samples** also has a separately quantified azoxystrobin result and is used for joint concentration analysis. No missing chemical is filled with zero. Source results described as no detection above the reporting limit remain outside this positive-result concentration target; a separate censored/detection analysis would be needed for population exposure estimates.

Reported commodity labels do not by themselves establish the edible portion as consumed. In particular, whole-fruit versus pulp preparation must be resolved before transferring a mango monitoring concentration into dietary exposure.

Additional EDA tests same-food/same-definition associations with region, sampling date and source organic annotation. Binary comparisons require at least ten observations in each group; concentration correlations require at least twenty paired observations. Sampling date is not time since application, and an unmarked sample is not established to be conventionally produced.

FDA FY2024 results provide separate concentration-versus-other-residue-count analyses. Only exact, non-trace results with source unit M are used; [FDA's key](https://www.fda.gov/media/93359/download) identifies M as ppm, equivalent to mg/kg. Analytical scope, detection selection and repeated methods can confound those associations; programmes are not merged.

## Three concentration associations survived the conservative screen

| ID | Food and measured residue pair | Co-detected samples | Spearman rho | BY-adjusted q |
|---|---|---:|---:|---:|
| R043 | Mango: azoxystrobin / fludioxonil | 62 | 0.784 | 0.0297 |
| R045 | Strawberries: fluopyram / trifloxystrobin | 42 | 0.882 | 0.0297 |
| R046 | Strawberries: cyprodinil / fludioxonil | 41 | 0.853 | 0.0297 |

Each has permutation p = 0.0002, the resolution limit with 4,999 permutations plus the observed arrangement. The mango correlation's descriptive 95% sample-bootstrap interval is approximately **0.604–0.907**. A small p-value does not establish an adverse effect or reveal which farming products produced the measurements.

These are positive relationships between measured concentrations **within selected co-detected samples**. Shared treatments, formulations, growing/storage conditions, origins, sampling or analytical practices could explain them. Conditioning on co-detection can itself alter observed correlations. They do not establish chemical reaction, synergy, increased human toxicity, or a relationship in all foods sold to consumers.

Other preselected pairs give useful counterexamples. Chlorate/mandipropamid has rho **0.027** in prepacked salad and **0.119** in spinach; co-occurrence does not imply that concentrations move together. Captan-sum/flonicamid-sum in apple juice has rho **0.440**, but does not survive the global BY screen (q approximately **0.427**). Neither a non-significant result nor a small rho proves that a biological interaction is absent.

The [pair sensitivity table](../../../data/derived/T1/hypotheses/pair_sensitivity.csv) adds within-origin/region descriptions, rank residuals after accounting for country and region, and leave-one-sample-out checks. These are explicitly exploratory follow-ups, not an independent replication or a second confirmatory test family.

The country/region residual-rank coefficients remain positive for all three screened pairs: approximately 0.863, 0.881 and 0.850 respectively. This reduces one simple source-mixing explanation but does not identify a causal mechanism or remove all confounding.

## K-means and EM/Gaussian mixtures

Both requested methods were run on the same 62 mango joint concentration profiles, using log10 concentrations followed by standardisation. K-means considered k=2–5 and used silhouette; full-covariance Gaussian mixtures considered one to four components and used BIC. The one-component Gaussian is retained as a baseline. Model settings, seeds, regularisation and convergence are stored in the notebook and outputs. These methods group observations; the separate rank analysis measures field association. See [scikit-learn clustering](https://scikit-learn.org/1.6/modules/clustering.html) and [Gaussian mixture documentation](https://scikit-learn.org/1.6/modules/mixture.html).

| Diagnostic | Finding |
|---|---|
| K-means candidate | Three clusters; silhouette approximately 0.521. |
| GMM candidate | Three components; BIC improves by approximately 109.2 versus one component. |
| Smallest GMM hard-assignment group | Three samples. |
| Median assignment agreement under thirty 80% subsamples | ARI approximately 0.581 for K-means and 0.526 for GMM. |
| Distinct joint reported values | 39 among 62 samples; measurement rounding/quantisation may affect the fit. |

[Mango concentration profile candidates (inline notebook chart)](../../../EDA/notebooks/monitoring/01_hypotheses.ipynb)

The fitted distributions are more complex than a single Gaussian, but **the proposed partitions are fragile**. Resampling agreement is moderate, and the GMM contains a very small group. High fitted membership probabilities do not overcome that instability. The minimum-five-members / ARI-0.7 fragility review is a pilot-informed check, not a validated discovery threshold.

Both measured concentration axes were used to define the clusters. Differences on those axes are therefore descriptive, rather than independent evidence of prediction quality. These clusters are not established exposure populations, chemical compatibility classes or human safety categories. The [selection grid](../../../data/derived/T1/hypotheses/clustering_model_selection.csv), [stability table](../../../data/derived/T1/hypotheses/clustering_stability.csv) and [cluster records](../../../data/derived/T1/hypotheses/mango_joint_concentration_clusters.csv) preserve the alternatives and uncertainty.

## Processing and persistence findings

Reliable, unqualified processing factors were grouped by chemical and raw commodity before describing process categories. Some categories overlap or include several process variants; these are source-label groupings, not controlled comparisons between processing technologies.

| Product/process label | Chemical/raw-commodity cells | Median factor across cells | Interpretation |
|---|---:|---:|---|
| Peel fractions | 88 | 3.25 | Residues can concentrate in the peel fraction. This is not evidence that removing peel increases edible-pulp residues. |
| Juice products | 209 | 0.243 | Lower concentration is common in the represented products; it is not a universal removal rate. |
| Dried products / raisins | 104 | 2.86 | Concentration can increase as the product changes, including water loss. |
| Canned products | 136 | 0.308 | All represented exact reliable cell medians are below one in this selected subset. |
| Cooked / boiled / steamed labels | 105 | 0.738 | Direction varies; a median below one does not establish complete removal. |
| Flour products | 67 | 0.611 | Commodity and chemical context remain necessary. |
| Oil products | 81 | 1.53 | Concentration can rise in extracted fractions. |

There were no qualifying exact reliable factors for the selected washing-label pattern; this is a coverage gap, not evidence that washing has no effect. A processing factor is a concentration ratio, not a consumed dose or a measure of human harm.

Within 27 matched chemical/plant cells, half-lives with a cold-storage annotation have a median ratio of **6.44** relative to source records with an undocumented flag. Those undocumented records are not a known field-condition control. The contrast motivates condition-specific follow-up; it does not estimate a causal cold-storage multiplier. Other flags and chemical/plant/reference summaries are in the per-hypothesis tables.

## Crop and cell observations

Banana analyses link flowering observations to a later measured harvest and summarise by plot, requiring at least three measured plants per plot. In cycle 1, flowering C100 and later mean bunch mass have a plot-level rho of approximately **0.773** across twenty plots. Treatment bundles, shared blocks, repeated plants and informative harvest missingness prevent a causal fertiliser interpretation. One cycle-2 feature comparison lacks enough comparable variation. These growth results are a separate stream; they are not edible-residue or human-health outcomes.

Eight assay hypotheses summarise **2,154** endpoint/chemical-or-mixture/study/unit curves with at least five distinct doses. Technical replicates are averaged at the dose level. Directions vary across endpoints, so an overall assay median should not be read as a universal beneficial or harmful effect. No dose-addition/independent-action comparison was fitted; the curves alone do not establish synergy. In-vitro dose units also cannot be equated directly with food mg/kg or human internal exposure.

## By-products: an explicit but incomplete bridge to health information

**948** reported UK results use **32 combined or partial-sum definition labels**. The components cannot be separately quantified from those values. A sum may represent metabolites, isomers or other components; it is unsafe to assign the same interpretation to every summed definition. [OECD residue guidance](https://www.oecd.org/content/dam/oecd/en/publications/reports/2009/07/guidance-document-on-the-definition-of-residue-second-edition_65d84bf0/66ca5caa-en.pdf) explains why residue definitions and toxicologically relevant components must be distinguished.

The OpenFoodTox exploration now follows explicit substance/reference UUIDs and `ListMetabolites...LinkMetaboliteDataset` fields. A generic document `Parent UUID` is not treated as biological proof of metabolism. Monitoring names are linked only through unambiguous exact aliases; combined and ambiguous definitions remain unresolved.

| Coverage finding | Count | Practical meaning |
|---|---:|---|
| Monitored labels with a unique exact reference identity | 106 of 158 labels | Provides candidate identity links; unmatched labels remain visible. |
| Matched monitored identities with explicit metabolite relations | 50 | A useful starting list for parent/by-product research. |
| Source relation rows for those parents | 325 | Reference relationships, not measured formation events. |
| Distinct linked metabolite reference identities | 317 | Chemical identities, not 317 separately quantified food residues. |
| Those metabolite identities with reported oral reference-value coverage | 42 | Some health-reference information exists; applicability still needs assessment. |
| Relation rows with some source oral values on both sides | 45 | Does not establish matching endpoint, date, population, units or risk-assessment residue definition. |
| Linked metabolite CAS identities overlapping acquired ADME data | 2 | The current internal-dose bridge is sparse. |

The source extraction preserves **1,584 positive ADI/ARfD value rows**: 1,007 ADI and 577 ARfD. It excludes operator-exposure endpoints. These are source reference records, not a set of current universally applicable limits; assessment history, qualifiers, population and units remain to be reviewed. Some unit text has encoding problems. No risk quotient, metabolite potency ranking or disease probability is calculated from these heterogeneous records.

One food sample co-reports dimethoate and omethoate, a parent/by-product relationship discussed in the [FAO JMPR practice document](https://www.fao.org/4/X5848E/X5848e07.htm). Co-reporting does not identify the application or prove that one residue formed from the other in that sample.

The [explicit link table](../../../data/derived/T1/hypotheses/explicit_metabolite_links.csv), [monitoring identity audit](../../../data/derived/T1/hypotheses/monitored_identity_audit.csv), [oral-reference coverage](../../../data/derived/T1/hypotheses/oral_reference_coverage.csv) and [selected-pair metabolite candidates](../../../data/derived/T1/hypotheses/selected_residue_metabolites.csv) provide the next research inputs. Together they begin to connect food measurements to chemical transformation and health references, while exposing the missing concentration, intake and kinetic links.

## Statistical and scientific limits

Permutation tests are two-sided rank-association screens using a fixed seed. All 88 inferential contrasts enter one global Benjamini–Yekutieli family, with Benjamini–Hochberg as a less conservative sensitivity view. The latter yields different screening results; neither turns observational monitoring into causal evidence. [SciPy's rank-correlation](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.stats.spearmanr.html) and [multiplicity documentation](https://docs.scipy.org/doc/scipy-1.15.3/reference/generated/scipy.stats.false_discovery_control.html) describe these methods.

Repeated farms, batches or other shared sampling influences cannot be fully controlled with the available identifiers. Exchangeability assumptions and the positive-result sampling frame limit population inference. The hypotheses were informed by data already inspected, so q-values are exploratory screening aids. Descriptive crop, process, persistence and curve analyses do not acquire inferential significance by being included in the same workbook.

The remaining human-health questions need the applicable exposure, population and endpoint, rather than only a concentration correlation or cluster. [EFSA's combined-exposure guidance](https://efsa.onlinelibrary.wiley.com/doi/10.2903/j.efsa.2019.5634) describes that assessment context. The 28 follow-up hypotheses explicitly list the paired data needed for application effects, transformation, digestion, uptake, metabolic interactions, genotoxicity and human outcomes.

## Follow-up proposed at this report date

1. Replicate the three concentration-pair signals in an independent monitoring release or a comparable crop/chemical study. Review origin, season, application and sample-preparation explanations.
2. Choose a named parent/by-product case from the exported identity links and verify its food risk-assessment residue definition and original toxicology assessments.
3. Obtain separately measured parent and metabolite concentrations, preparation basis, intake context and oral kinetic data for that case. Product/plant selection and example usage alone cannot supply those observations.
4. For a proposed interaction, acquire matched single-agent and mixture dose-response data with a justified additive/reference model, and evaluate the bridge from food concentration to relevant internal exposure.
5. Revisit clustering only when its purpose and validation data are clear. Current mango partitions are useful exploratory pictures, not validated user-facing classifications.

## Reproduction and validation

```powershell
python EDA/scripts/notebook_support.py hypothesis_eda --rebuild --sample
python EDA/scripts/notebook_support.py hypothesis_eda --rebuild
```

Use the [pinned EDA dependencies](../../../EDA/requirements.txt). The pinned dependencies include SciPy 1.15.3, scikit-learn 1.6.1 and threadpoolctl 3.5.0. A representative pilot exercised concentration, processing, crop, metabolite-link and clustering paths before the full run. Each of the 140 IDs is reconciled to exactly one outcome, and every source checksum is verified. The notebook generates the full result CSVs, sensitivity/link outputs, model diagnostics, inline chart and review workbook without altering earlier scientific observations.
