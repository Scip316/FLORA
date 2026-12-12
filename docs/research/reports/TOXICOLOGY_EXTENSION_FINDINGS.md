# Additional toxicology reference sources

Started: 12 December 2026. This pass expands the existing T1 reference database for the eight established ingredient-reference CAS identities. It preserves the Product A/B, interaction, growing-food and human-health objective and planting-through-harvest boundary.

## Source selection and method

The [EPA computational toxicology download page](https://www.epa.gov/comptox-tools/downloadable-computational-toxicology-data) and [versioned ToxValDB release](https://doi.org/10.23645/epacomptox.20394501) identify ToxValDB 9.7.0. The existing acquired owner file catalogue supplies exact file IDs, filenames and advertised byte counts for six additional tables: IRIS, HESS, PPRTV (CPHEA), ATSDR MRLs, ChemIDplus and ECHA IUCLID. These are additional source tables from the same release, not six new independent experimental datasets.

The source plan is `research notes/acquisition/linked_database_source_plan.csv`; acquisition uses the existing `linked` downloader and immutable raw-source/manifest checks. The first representative batch comprises IRIS and HESS. The canonical implementation remains `EDA/notebooks/chemical_health/05_linked_databases.ipynb`. New checks live in `test_cases/test_toxicology_extension.py`; earlier tests are unchanged.

Extraction selects exact existing reference CAS identifiers and preserves original source rows, endpoint values and units, qualifiers, routes, species, durations, identifiers and source-workbook row numbers. Repeated source hashes are not collapsed into independent studies. Guidance, nonhuman experiments and human source records retain their evidence distinctions. These additions do not establish exact commercial-mixture outcomes, crop exposure or risk levels.

## Acquired source coverage

All six added workbooks are acquired, match owner byte counts and pass XLSX archive integrity checks. Their SHA-256 values and recovery provenance are in the linked-source manifest. Across 120,139 source rows they add 160 exact-CAS endpoint/reference records for seven existing ingredient references:

| Additional source table | Source rows | Selected records |
|---|---:|---:|
| IRIS | 1,712 | 6 |
| HESS | 935 | 1 |
| PPRTV (CPHEA) | 917 | 0 |
| ATSDR MRLs | 1,056 | 8 |
| ChemIDplus | 44,277 | 38 |
| ECHA IUCLID | 71,242 | 107 |

| Existing reference CAS | Added records |
|---|---:|
| 121-75-5 (malathion) | 19 |
| 60-51-5 (dimethoate) | 11 |
| 51-03-6 (piperonyl butoxide) | 58 |
| 108-62-3 (metaldehyde) | 10 |
| 138261-41-3 (imidacloprid) | 45 |
| 69-72-7 (salicylic acid) | 13 |
| 7704-34-9 (sulfur reference) | 4 |
| 20543-04-8 (copper octanoate) | 0 |

PPRTV supplies no matching target rows; that result is retained in extraction coverage and is not evidence of safety. Salicylic acid gains thirteen records where the previous five selected ToxVal sources had none. Reference-CAS matches do not establish formulation, grade or sulfur-form equivalence.

All 38 selected ChemIDplus records have source experimental and QC statuses undetermined/not determined. ECHA marks all 107 selected records experimental, but only fifteen have QC status pass; 92 remain not determined. IRIS and ATSDR include human-target guidance and three source records labelled human/experimental (malathion NOEL, LEL and NOAEL). Those three remain review-required; they are not promoted to verified clinical outcomes or independent experiments. HESS preserves its less-than qualifier, ppm units and undetermined experimental status. File integrity and extraction correctness do not upgrade scientific quality flags or make repeated sources independent studies.

## Completed publication and verification

The 196-test offline suite passes, including six extraction regressions and a new incomplete-HTTP-response regression. Original test files are unchanged. The shared downloader now records `http.client.IncompleteRead` as a per-source failure and removes incomplete output instead of terminating the batch through an uncaught exception.

The original urllib transfers for the two larger files were incomplete. Native HTTPS transfers acquired complete files, verified against owner sizes and XLSX CRCs, then were staged into the raw store and recovered through the existing manifest mechanism. The interrupted IRIS publication was separately checked against a fresh owner download with identical SHA-256. Unavailable original HTTP headers remain unavailable; no source bytes were overwritten.

Full/sample linked and product/reaction rebuilds completed through the canonical tagged notebook definitions. The linked database now holds 1,346 ToxVal records, up from 1,186; the extension has 1,496 impact records, up from 1,336. All 41 linked CSVs and 29 extension CSVs match their SQLite tables/views, with integrity and foreign-key checks passing. Full/sample CSV hashes agree. The 70 products, 122 declarations and 2,415 product pairs remain intact. 1,185 prior ToxVal rows and 1,335 prior impact rows are byte-identical at CSV-row level; the one documented scope-only correction is checked against exact expected hashes. All original source columns remain unchanged. The receipt is `EDA/metadata/toxicology_extension_validation_2026-12-12.json`. `EDA/scripts/validate_toxicology_extension.py` independently checks source-cell preservation, original-row retention, source hashes, full/sample databases and unchanged scientific tables against the pre-build baseline.

A current Jupyter attempt still fails at kernel startup because `wcwidth` is missing. No package installation or runtime setting changes were made. Direct definition execution is the existing documented fallback. Local disk contention delayed file reads and writes; it is not treated as a scientific validation result.


The source-scope correction also applies to one existing record, `LNK_TVAL_EFSA_991` (malathion, source species Human, experimental status undetermined). Its source values remain unchanged; only the derived evidence scope and its copied impact JSON change from guidance to review-required. Exact before/after row hashes are recorded separately in `EDA/metadata/toxicology_extension_scope_correction_2026-12-12.json`; the immutable pre-build baseline remains unchanged.


## Intermediate publication checkpoint (13 December 2026; superseded by completed checks)

The full and sample linked SQLite publications passed their build integrity/foreign-key checks. A direct SQL smoke check of the main database confirms 1,346 total ToxVal rows, 160 added source records, thirteen salicylic-acid records and the corrected review-required scope. The new references produce 190 associations across nine existing products. All 70 products and 2,415 product pairs remain present. This intermediate checkpoint recorded publication/query evidence; the completed source-cell and CSV/SQLite reconciliation is reported above.

At this intermediate checkpoint the dependent product/reaction rebuild was still running. Both namespaces and their checks are now complete. The recoverable process/log/check/next-action pointers are in `EDA/metadata/toxicology_extension_checkpoint_2026-12-13.json`. SQLite remains the current storage engine; the user permits SQLite or PostgreSQL as needed, without requiring migration.


## Independent audit method

The final audit used byte-verified copies of 176 published datasets, source assets, summaries and baseline/correction metadata on C: to avoid D: paging delays. It ran the same source-cell, CSV/SQLite, integrity, foreign-key, full/sample and preservation checks. All 176 original D: files were rehashed after the checks and matched the snapshots. The published project paths and SQLite engine were unchanged. The original source values and observations were not transformed by copying.

The reusable tools are `EDA/scripts/snapshot_toxicology_audit.py DESTINATION` and `EDA/scripts/validate_toxicology_extension.py --snapshot-root DESTINATION`. The original pre-build baseline must already exist; the snapshot tool refuses to overwrite an existing destination. `EDA/metadata/toxicology_extension_snapshot_proof_2026-12-13.json` anchors the copies to the actual published files. No alternative export/publication implementation was used: all four canonical builds completed normally.


The original audit against D: also completed successfully, independently agreeing with the snapshot audit. Delivery checks confirm CSV/Excel parity for 617 download routes and 685 generated outputs, plus 153 local links in changed guides. The 48 previously unacquired routes remain explicitly recorded (30 failed, seventeen unresolved, one unsupported); this pass adds six acquired files and does not claim universal source acquisition. Two obsolete partial files from this pass were removed after complete originals were verified. Source originals and database publications remain intact.
