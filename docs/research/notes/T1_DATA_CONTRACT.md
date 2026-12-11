# T1 consolidated research-data contract

Contract version 1, established 30 November 2026. Repository implementation and scope reviewed: 2 December 2026. Generated files live under `data/derived/T1/evidence/`; the builder is [01_consolidated_evidence.ipynb](../../../EDA/notebooks/retrieval/01_consolidated_evidence.ipynb). It consumes validated existing EDA exports. It does not recompute associations, refit clusters, replace original measurements or imply that a commercial product caused an observed residue.

**Scope alignment, 6 December 2026; historical export contract retained:** Current research follows products, substances, interactions, growing food and human health. T1 cultivation scenarios run from planting through harvest. This existing broad research export is not a validated pre-harvest dataset. Records whose treatment stage is unresolved cannot be assumed to describe harvest conditions; explicit post-harvest scenarios and measurements remain background. Washing fields retain source/unknown metadata only and do not define a baseline or correction factor. No schema, source stage or scientific value is changed by this scope clarification.

## Build and validation

```powershell
python -B EDA/scripts/notebook_support.py consolidate_assessment --rebuild --sample
python -B EDA/scripts/notebook_support.py consolidate_assessment --rebuild
```

The pilot uses `data/derived/T1/evidence/sample/`. It selects complete sample/portion units from all four programmes, orange candidates where present, trace/nondetection cases and linked parent/metabolite observations. Aggregate evidence in a pilot remains the original full-cohort result, rather than a test recomputed on the small pilot draw. Consumers should use the full default folder and require `validation.json` with `status="passed"`, `generated_sample=false`, and `contract_version=1`.

Input hashes, source row numbers, exact source values and stable source keys are retained. Every original input column is checked against its source row after consolidation; identity/sample joins, duplicate keys and parent/metabolite measurement links must reconcile. The acquired raw-file hashes are checked against the acquisition manifest. Scientific input files are never written by this builder.

## Files and row meanings

| File | Row meaning and required keys |
|---|---|
| `measurements.csv` | One exact positive measured analyte/residue-definition concentration in one source sample/portion. Primary key `observation_id`; foreign keys `sample_id` and `chemical_id`. |
| `chemicals.csv` | One normalised measured analyte/residue-definition label. Primary key `chemical_id`; unique `chemical` label. `reference_uuid` is populated only for an unambiguous exact reference alias. |
| `aliases.csv` | Retained exact-alias candidates, including unmatched/ambiguous cases, linked to `chemical_id`; source UUID column remains `Document UUID`. |
| `sample_reporting_states.csv` | One programme-specific source sample/portion, including units without exact positive results. Primary key `sample_id`; unique original key `(programme, sample_key)`. |
| `associations.csv` | The original 254 exploratory chemical-pair/metadata tests, without recomputed p/q values. Primary key `association_id`; original `cohort_id`, food, programme and matrix basis remain. |
| `parent_metabolite.csv` | One measured parent/child label pair in the same source unit, following explicit reference relationships. Primary key `pair_id`; linked `parent_observation_id`, `metabolite_observation_id` and `sample_id`. |
| `origin_associations.csv` | The original 37 conditional-positive origin-label omnibus tests, with their own BY/BH family. |
| `origin_groups.csv` | Original 79 origin-label concentration summaries for the retained comparison groups. |
| `cluster_profiles.csv` | Original 74 selected K-means/EM fits across 37 concentration profiles, retaining review flags and the original `analysis_id`/method. |
| `source_manifest.csv` | Source paths, byte sizes and SHA-256 values for the ten CSV inputs, two upstream validation files and the raw-acquisition manifest. |
| `validation.json` | Validation status, contract/sample flags, row counts and preservation/linkage checks. |

The full build currently has 20,943 measurement rows, 309 analyte labels (181 exact reference matches), 13,730 sample/portion reporting units, 254 association rows and 48 parent/metabolite rows. It retains all original scope categories, including background foods; it is not a fresh-fruit-only export. Extra generated fields may be added compatibly, but an incompatible schema/meaning change requires a new contract version and consumer review.

## Measurement fields

All nineteen original `target_records.csv` fields are retained: `programme`, `sample_key`, `food`, `matrix_basis`, `origin`, `organic`, `date`, `chemical`, `value_original`, `unit_original`, `eligible_source`, `source_state`, `scope`, `fruit_group`, `cohort_id`, `source_row_in_adapter`, `concentration_mg_kg`, `eligible_numeric`, `decision`.

Added consumer fields:

- `observation_id`, `sample_id`, `chemical_id`: stable IDs derived from explicit original keys. Original keys remain available; IDs do not collapse aliases, programmes, foods or portions.
- `reference_uuid`, `identity_match_status`, `candidate_count`, `reference_name`, `validated_casrn`, `composite_definition_candidate`: the latest full-reference audit, joined by exact `chemical` label.
- `concentration_unit="mg/kg"`: the established target unit. `unit_original` and `value_original` retain source reporting values. No new unit conversion is performed by consolidation.
- `consolidation_status="included_exact_positive"`: verified against the final source decision audit. The earlier target file's own `decision` field says `exact_positive_candidate`; that original field is deliberately preserved rather than silently corrected.
- `edible_part_status="unresolved_source_matrix"`, `washing_status="unresolved"`, `stage_status="source_monitoring_stage_unresolved"`: source preparation is not assumed. The original FDA portion code and other matrix text remain in `matrix_basis`.
- `evidence_type="measured_exact_positive"`, `source_table` and `source_row_number`: provenance. Source row number is one-based CSV row including the header; a value of 2 means the first data row.

IDs use SHA-256 of JSON arrays of original key strings, prefixed `O_`, `S_`, `C_`, `A_` or `PM_`, retaining 24 hexadecimal characters and checking uniqueness. `chemical_id` identifies a reported analyte definition, not necessarily an individual molecule: summed/group definitions remain flagged, and different labels may share a reference UUID without being merged.

## Consumer interpretation

Read CSV fields with explicit types where needed. Original fields are preserved lexically; numeric scientific columns may be parsed strictly, while blanks/flags remain unknown. Do not use Python truthiness on strings such as `"False"`. Missing `reference_uuid` means unmatched or ambiguous, not chemically absent. Candidate-count/status fields explain the distinction.

For the worked orange case, retrieve `fruit_group="orange"` and `scope="fresh_fruit_candidate"`, then keep programme, original food, matrix/portion and `cohort_id` separate. This retrieves candidate commodity monitoring records; it does not establish washed edible flesh or an observation on the user's farm. `sample_reporting_states.csv` supplies denominators/reporting states independently of positive-concentration rows. A count of zero named findings within a source scope is not a measured concentration of zero.

Association fields retain `test_type`, `feature`, `target`, `n`, `spearman_rho`, `permutation_p`, `q_BY`, `q_BH`, `signal_BY_005`, `permutations` and original interpretation. `result_scope` states that these are full source-cohort exploratory results. A crop/product selection can retrieve matching evidence; it cannot attribute a monitoring value to that selected commercial product or turn the cluster labels into health-risk classes.

Parent/metabolite fields retain the original measured names/concentrations, reference UUIDs, mass-concentration ratio, historical oral-reference coverage and interpretation. The linked observation IDs resolve to actual separately measured rows. A reference relationship plus co-reporting is not proof of conversion in fruit, reaction yield, biological synergy or human harm.

Product/manufacturer composition and usage scenarios are separate curated inputs, not columns inferred into these measured source rows. A product ingredient load, food mg/kg concentration and human intake/internal dose have different quantity bases. Unknown links stay explicit.
