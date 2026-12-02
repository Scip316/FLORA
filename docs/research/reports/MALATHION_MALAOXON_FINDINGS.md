# Malathion/malaoxon: quantitative AChE case and bounded prototype

Reviewed and analysed: 2 December 2026. Immediate scope: chemicals -> human-health evidence. The later cultivation window remains planting through harvest; this case introduces no washing or post-harvest scenario inputs.

[Run the notebook](../../../EDA/notebooks/chemical_health/03_malathion_malaoxon.ipynb) | [Terminal prototype](../../../T1_Pipeline/health_case.py) | [Earlier coverage EDA](CHEMICAL_HEALTH_FINDINGS.md)

## What this pass delivers

| Outcome | Delivered evidence | Boundary |
|---|---|---|
| Review a focused endpoint | Human acetylcholinesterase (AChE) inhibition; primary 2021 screening article/data, 2025 mechanistic study and 2026 EFSA assessment | An enzyme/cell response is not an observed clinical illness |
| Fill quantitative context | 832 concentration-response observations across 64 source curves, three assay protocols and four source substance records | Four SIDs represent two chemical identities, not four independent studies or people |
| Review transformations/mixtures | Six qualified mechanism, impurity, transformation, mixture and assessment records | No universal crop-conversion fraction, reaction-yield model or mixture toxicity multiplier |
| Quantitative EDA | Response distributions, within-curve patterns, reported potencies, source-quality exclusions and context-specific fits | No pooling of assay systems, doses, reference values or study stages |
| Build a prototype | Two fitted malaoxon assay-response curves, held-out-SID checks, JSON export and CLI | No clinical risk score, farm exposure model or product safety classification |

## Sources and acquisition

The [case plan](<../../../research notes/acquisition/chemical_health_case_plan.csv>) and [manifest](<../../../research notes/acquisition/chemical_health_case_manifest.csv>) are separate from all earlier batches. Twelve required assets are acquired and hash/size verified: primary article XML, its supplemental bundle, six PubChem assay description/data responses, two CID-to-SID crosswalks, a PLOS article XML and an EFSA assessment XML. They are related source views, not twelve independent datasets.

- [Li et al., 2021, EHP6993](https://doi.org/10.1289/EHP6993): primary methods/results, published supplement and original deposited screening records. The supplemental workbook is read in memory from the original nested ZIP. Downloaded code is never executed.
- Deposited PubChem assays [1347395](https://pubchem.ncbi.nlm.nih.gov/bioassay/1347395), [1347397](https://pubchem.ncbi.nlm.nih.gov/bioassay/1347397) and [1347399](https://pubchem.ncbi.nlm.nih.gov/bioassay/1347399): source definitions, concentrations, units, outcomes and identifiers retained.
- [Schopfer et al., 2025](https://doi.org/10.1371/journal.pone.0335361): primary methods/results on malathion hydrolysis and impurity-related BChE inhibition. Its broad safety/cancer assertions are not adopted as FLORA conclusions.
- [EFSA, 2026, CCPR support](https://doi.org/10.2903/j.efsa.2026.10326), section 5.2 and Tables 5-6: current assessment comparison, impurity assumptions and malaoxon applicability limits.
- [Krstic et al., 2008](https://doi.org/10.1080/14756360701632031), [PMID 18608787](https://pubmed.ncbi.nlm.nih.gov/18608787/): primary abstract and indexed publisher abstract for bovine-enzyme mixture findings. The full numerical mixture matrix was not acquired or fitted.

Two optional PDF routes remain explicit in the manifest: APVMA 2024 timed out and EPA's 2024 proposed decision returned HTTP 403. They are not counted as acquired or fully reviewed. The runnable case uses the twelve required sources; no failure is replaced by invented data.

## Identity, grain and source-quality findings

Malathion is CAS 121-75-5 / CID 4004; malaoxon is CAS 1634-78-2 / CID 15415. Independently acquired CID/SID crosswalks resolve the four deposited substance records; the CIDs also match the earlier exact-CAS property snapshots.

| Chemical | Compatible observations | Source SIDs | Assays | Selected follow-up potency rows | Supported prototype contexts |
|---|---:|---:|---:|---:|---:|
| Malathion | 702 | 2 | 3 | 0 | 0 |
| Malaoxon | 130 | 2 | 3 | 36 | 2 |
| Total | 832 | 4 | 3 distinct | 36 | 2 |

One observation is a deposited AID/SID/replicate/result-TID response at one explicitly typed concentration. Replicates, source SIDs, alternative assays and follow-up fits are not independent clinical subjects.

The complete original twelve assay/substance records are retained as JSON fields in assay_source_records.csv, alongside original raw snapshots and exact response pointers. The analysis also retains:

- **403 additional activity fields** whose definitions lack typed concentration/percent-response metadata. Their source strings are exported to unresolved_assay_results.csv and excluded from fitting. They are not discarded or silently promoted to compatible measurements.
- **297 published follow-up response indices** (Data0-Data10) without an explicit concentration lookup in the workbook. These remain unpaired in unpaired_workbook_responses.csv; no dose grid is inferred.
- **36 source-fitted follow-up potency rows** from the literal workbook tabs S3, S6, S7, S8 and S10. All selected original fields and Excel row locations remain available. These are separate from the deposited primary screening and are not additional model-training observations.
- Missing potencies remain missing, real reported zeros remain zero, and noisy/negative normalised responses remain visible. Rounded concentration labels are checked at their displayed precision against the typed value; genuine unit/scale conflicts fail.

## Conditions change the result

Use the deposited protocol for its own data. It differs from the publication's general screening description:

| Deposited assay | System | Compound preincubation | Detection incubation |
|---|---|---|---|
| 1347395 | Human SH-SY5Y cells | 30 min, 37 C / 5% CO2 | 90 min, 37 C |
| 1347397 | Recombinant human AChE | 30 min, room temperature | 10 min, room temperature |
| 1347399 | Recombinant human AChE + human liver microsomes | 30 min, 37 C / 5% CO2 | 10 min, room temperature |

The source protocols do not supply pH here; it remains unknown. Concentration is the depositor's nominal uM value; dilution-stage reconstruction is not assumed. The publication's 24/48 h spheroid labels describe culture formation before assay, not an established chemical-exposure duration.

The [six evidence records](<../../../research notes/notes/malathion_case_evidence.csv>) distinguish oxidative activation to malaoxon, competing esterase hydrolysis, impurity-related BChE inhibition and biological mixture effects. The 2008 mixture finding involves malaoxon plus **isomalathion**, a third substance, in bovine enzyme assays. Low-concentration additive and higher-concentration antagonistic results do not demonstrate a new reaction product, human synergy or a universal harmful combination.

The 2025 hydrolysis experiment retains its enzyme loading, matrix, light and temperature context. Its methods say ammonium bicarbonate while its results also say ammonium carbonate; that discrepancy is retained. A human-enzyme hydrolysis time is not a crop or soil half-life.

## Current health-reference context

The [reference-context table](<../../../research notes/notes/malathion_reference_context.csv>) preserves four values reported in EFSA Table 5, with their authority and derivation:

| Reference | EU value summarised by EFSA | JMPR 2025 value summarised by EFSA |
|---|---|---|
| ADI | 0.03 mg/kg bw/day | 0.3 mg/kg bw/day |
| ARfD | 0.3 mg/kg bw | 2 mg/kg bw |

These are guidance values, not new measured responses or assay concentrations. The ADI difference includes the EU impurity-specification uncertainty factor; the acute values use different study bases. Do not average them or select one without an applicable assessment contract.

EFSA describes a repeated-dose AChE potency-factor context of 30 for malaoxon, while retaining uncertainty for acute developmental effects and genotoxicity. JMPR's risk-assessment residue definition was not finalised for the reviewed proposals. This pass therefore does not multiply every malathion/malaoxon exposure by 30 or assert a complete toxicity profile. A molecular formula or oxidative pathway alone cannot establish actual human exposure.

## Prototype and validation

The model fits a bounded four-parameter Hill curve to normalised inhibition versus log10 deposited concentration, separately for each exact CAS/assay. Raw data are preserved. Engineering gates require at least eight positive concentration levels, a measured response spanning 50% inhibition, an interior fit, two source SID groups, and improved held-out-SID error over both constant and log-linear baselines. The 50% gate concerns curve identifiability; it is not a human-harm threshold.

Entire source SIDs are held out, including all their concentration points and replicates. These are internal checks in one screening release. Independence of physical lots, laboratories and populations is not established.

| Accepted malaoxon context | Mean held-out-SID Hill RMSE | Constant baseline RMSE | Log-linear baseline RMSE |
|---|---:|---:|---:|
| SH-SY5Y, 1347395 | 4.01 percentage points | 35.18 | 11.74 |
| Recombinant AChE, 1347397 | 5.79 percentage points | 33.23 | 12.39 |

Both accepted contexts span deposited concentrations approximately 0.00212-115.22 uM. The fitted half-amplitude midpoints are about 2.65 and 3.85 uM respectively; these are fitted assay parameters, not human safe doses, and need not equal the authors' separate follow-up IC50 estimates.

All three malathion contexts remain unsupported by this model's identifiability checks. This does not mean malathion is harmless. The malaoxon/microsome context also remains unsupported because a held-out fit reached a parameter boundary. Five fold evaluations were obtained, four in accepted contexts; the partial fifth result is retained in CSV and excluded from the accepted-model comparison chart.

The prototype returns assay_response_only for supported within-range requests and unknown for human-risk/mixture requests, incompatible units, unsupported identities/assays and extrapolation. Stale input fingerprints or changed analysis source require rebuilding.

## Reproduce and query

From the repository root, after installing the pinned EDA dependencies:

~~~powershell
python -B downloads/acquire_health_case.py --core --dry-run
python -B downloads/acquire_health_case.py --core
python -B EDA/scripts/notebook_support.py malathion_case --rebuild --sample
python -B EDA/scripts/notebook_support.py malathion_case --rebuild
python -B T1_Pipeline/health_case.py --cas 1634-78-2 --evidence
python -B T1_Pipeline/health_case.py --cas 1634-78-2 --assay 1347397 --concentration 5 --unit uM
python -B T1_Pipeline/health_case.py --cas 1634-78-2 --assay 1347397 --concentration 5 --unit uM --purpose human_risk
~~~

The assay example gives approximately **48.37% normalised AChE inhibition**, with human_risk_level=null. The human-risk request returns unknown. Neither output describes ingestion of a food containing 5 uM of a chemical.

The notebook generates complete CSVs, a transparent assay_response_model.json, summaries, input hashes and validation under EDA/tables/malathion_case/; sample/ is separate. Charts render inline. The terminal command imports the notebook definitions without rerunning EDA. The existing orange retrieval executable and consolidated-data contract are unchanged.

## Remaining work

Independent assay/study replication, formulation/purity details, missing protocol fields, compatible exposure/internal-dose observations and clinical endpoint validation remain necessary before human-risk prediction. Quantitative mixture analysis requires a measured single-agent/mixture response matrix and an appropriate null model; the abstract-level mixture record cannot supply it. Product/application-to-harvest observations and crop conversion/uptake remain later integration tasks.

This pass closes the lack of a local quantitative malaoxon AChE case. The earlier OpenFoodTox exact-CAS study match remains absent in that snapshot; the new data come from separately traced primary sources.

