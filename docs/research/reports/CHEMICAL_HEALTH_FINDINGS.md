# Chemical identity and health-evidence EDA

Repository review: 2 December 2026. Analysis date: 1 December 2026. This records formula-export validation and a first bounded **chemical-to-health evidence coverage EDA**. It does not establish causal human-health correlations or a risk score.

## Subsequent quantitative case, 2 December 2026

The [malathion/malaoxon case](MALATHION_MALAOXON_FINDINGS.md) now adds separate primary AChE dose-response data, current assessment context and two bounded assay-response models. The original coverage counts and two endpoint reviews below remain the 1 December snapshot; the new data are not inferred into the OpenFoodTox export. Human-risk prediction remains unvalidated.

## Main findings

The existing 15-chemical target list now has a validated identity export and source-linked health-evidence views. Seven targets have exact-CAS health-study matches; nine have reference-family records. Missing matches remain unknown, not evidence of safety.

| Target | Health-study document entities | Reference-family records |
|---|---:|---:|
| Malathion | 18 | 6 |
| Nitrate ion | 3 | 10 |
| Cadmium | 2 | 4 |
| Nitrite ion | 0 | 0 |
| Ammonium ion | 0 | 0 |
| Ammonia | 0 | 2 |
| Urea | 18 | 8 |
| Malaoxon | 0 | 0 |
| Glyphosate | 52 | 8 |
| AMPA | 2 | 5 |
| Arsenic, elemental reference identity | 2 | 4 |
| Copper octanoate | 0 | 0 |
| Alpha-solanine | 0 | 0 |
| Alpha-chaconine | 0 | 0 |
| NDMA, downstream background | 0 | 4 |

Counts describe this exact-CAS selection in the acquired snapshot. Other salts, species, group assessments and unresolved identities are not silently substituted. NDMA remains background; this research does not add downstream factors to the planting-through-harvest scenario.

## Formula validation

[Formula export](../../../EDA/notebooks/chemical_health/01_chemical_identity.ipynb) produced 7,890 original reference rows, including 5,923 populated formula fields, 5,870 SMILES fields and 42 InChIKey fields. Reference identifiers are unique; the 30 acquired API snapshots and all export inputs passed hash checks.

All 15 PubChem candidates have corroborating CAS synonyms. Twelve match the exact-CAS OpenFoodTox formula string. Nitrite ion, ammonium ion and copper octanoate have no exact-CAS reference record in that export; they are not formula conflicts.

Across 464 pre-harvest-screened EPA ingredient codes, 191 have one source formula, 146 have unresolved CAS identity (47 ambiguous and 99 absent crosswalk entries), and 127 have a CAS but no source formula. Leading-zero identifiers and unknowns are retained. No conflicting multiple-formula cases occurred in this selected code set.

## Health evidence and row meaning

The builder uses REF_SUB -> SUB -> HumanHealth/ToxRefValues entity links. It preserves all selected original export columns and Excel row numbers. The 116 selected flattened study rows resolve to **97 chemical/document entities**, not 116 independent experiments. The acquired HumanHealth sheet has 38,808 rows overall; 4,038 lack an unambiguous CAS link through this mapping and are not assigned to targets.

The 97 document entities include 65 labelled in-vivo toxicokinetics and seven in-vitro/ex-vivo toxicokinetics. Only one is labelled epidemiological data. A HumanHealth sheet membership is a hazard-domain label, not proof that the study tested humans or measured disease.

Thirty-seven selected reference-export rows produce **51 distinct family projections**: 11 ADI, six ARfD, six AOEL, three AAOEL and 25 Other. Projection removes identical repetitions of one family's fields while retaining source rows and every original family field. Counts are not pooled thresholds or independent assessments.

There are 35 value-bearing records, 12 metadata-only records and four explicitly not-allocated records. Operator, consumer and other/unresolved populations remain separate. Other records include dimensionless margins, weekly intake references and animal-context metadata; neither their numbers nor their units can be averaged into a toxicity score.

All 23 nonblank critical-endpoint pointers resolve to HumanHealth documents with the same CAS. Twenty-eight reference records have no pointer. Fourteen referenced literature UUIDs resolve to local bibliography entries. These are source links, not new experiments.

## Missing context

| Reported field | Document entities with a value, out of 97 |
|---|---:|
| Endpoint | 96 |
| Administration route | 45 |
| Species | 90 |
| Population | 1 |
| Duration | 23 |
| Administered dose and its unit | 18 |
| Effect-level value and its unit | 21 |
| Citation pointer | 96 |

Only one document has reported route, species, duration, effect value and unit in the mapped fields. Thirteen have route, species, duration and administered-dose/unit fields, predominantly toxicokinetic records. Presence across a document does not prove that values form a valid paired dose-response observation. Original text may contain additional context requiring review; a blank structured field does not prove the underlying study omitted it.

## First targeted source review

[Reviewed endpoint records](<../../../research notes/notes/health_endpoint_reviews.csv>) link the most complete malathion candidate to its original assessment. The 2009 report supports the 90-day rat oral NOAEL record of 34.4 mg/kg body weight/day for brain acetylcholinesterase inhibition, with 0.03% isomalathion in the tested material. This is a study-specific animal reference point, not a human intake limit. The same report qualifies its malaoxon potency comparisons; no universal conversion factor is adopted. Relevant sections were reviewed, not the underlying experimental reports. [Original EFSA assessment, pages 15, 17, 26 and 61](https://efsa.onlinelibrary.wiley.com/doi/pdf/10.2903/j.efsa.2009.333r).

The database's broad endpoint tags require this context before becoming health labels. The separate malathion/malaoxon quantitative case supplies acquired assay data and bounded models; the coverage snapshot here retains its original endpoint gaps and does not substitute for those later primary observations.

## Reproduce and review

Run from the repository root after the original workbook and existing chemistry/pre-harvest inputs are available:

```powershell
python -B EDA/scripts/notebook_support.py chemistry_formulas --rebuild
python -B EDA/scripts/notebook_support.py chemical_health --rebuild --sample
python -B EDA/scripts/notebook_support.py chemical_health --rebuild
```

- [Review workbook](../../../EDA/workbooks/chemical_health.xlsx): eleven complete table previews with an index, including the two reviewed endpoints. All tables in this run fit within the 2,000-row limit; no cells needed alteration in the actual previews. CSVs remain the authoritative full exports.
- [Coverage figure (inline notebook chart)](../../../EDA/notebooks/chemical_health/02_health_evidence.ipynb).
- Complete CSVs, summary, validation and input fingerprints: data/derived/T1/chemical_health/; separate sample/ outputs.
- Formula references, candidate comparison and code coverage: data/derived/Shared/chemistry/.

Validation checked source acquisition hash, unchanged inputs, original selected fields, row/entity grain, projected family values against every contributing original row, target identities, sample/full consistency, workbook counts and source links. The scientific regression checks remain in the [test suite](../../../test_cases/README.md); the current suite also includes notebook import/rendering and bounded-assay regression checks. Source bytes and earlier scientific results are preserved.

## Next work

The first [quantitative malathion/malaoxon AChE pass](MALATHION_MALAOXON_FINDINGS.md) is complete. Next seek independent replication and applicable exposure/internal-dose/clinical-outcome links. Resolve impurity/species, route, duration and effect context; distinguish reference points from guidance values and measured human outcomes. Expand exact-form coverage for nitrite, ammonium and copper octanoate without guessing chemical equivalence. The current assay-response prototype remains restricted to its measured protocols and cannot supply human-risk levels. Product/crop evidence integration is implemented in the current chain notebook. Matched exposure, causal outcome links and validated risk-level training remain unresolved.

The [publisher's dataset description](https://zenodo.org/records/19388272) identifies OpenFoodTox as structured hazard information and says original scientific outputs take precedence over export discrepancies. The findings here describe the locally acquired export and its selection, not a new safety assessment.
