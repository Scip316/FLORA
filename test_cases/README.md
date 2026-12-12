# Test cases

Checks reviewed: 13 December 2026. All 196 offline tests pass. Source-specific regressions cover the existing workflows and the product/component/reaction database; organisation checks cover categorical paths, source-inventory conflicts, workbook preservation and Windows batch failure/dry-run handling.

Standard-library unittest checks cover the current product/substance/interaction/crop/health evidence pipeline, structured extraction, acquisition and bounded supporting prototypes. Existing scientific inputs are not modified by these fixtures. T2 and a validated exposure/clinical-risk engine remain unimplemented.

```powershell
python -B -m unittest discover -s test_cases -p "test_*.py"
```

The T1 checks exercise exact crop matching, source/matrix separation, optional quantities, unknown inputs, explicit percentage bases, scenario alternatives, unresolved labels and retained study qualifiers. Full-workflow CLI/Excel validation is described in the [worked-case report](../T1_Pipeline/README.md). Earlier EDA validation remains beside each pass under `data/derived/Shared/` or `data/derived/T1/`; use the [report index](../docs/research/reports/README.md).

## Pre-harvest batch regression checks

~~~powershell
python -B -m unittest discover -s test_cases -p test_preharvest_products.py -v
~~~

The new synthetic cases check exact crop/stage exclusions, ambiguous CAS handling, source equation/analytical-expression preservation, missing-composition retention, co-formulation grain and immutable validated source publication. They do not constitute chemical experiments or health-risk validation. See the [batch report](../docs/research/reports/PREHARVEST_FINDINGS.md).

## Chemical-health evidence checks

~~~powershell
python -B -m unittest discover -s test_cases -p test_chemical_health.py
~~~

Ten synthetic cases check exact/conflicting CAS links, nonunique entities, flattened document grain, family-specific deduplication, nonallocated values, units/qualifiers and operator context, critical-endpoint identity, missing-target retention and source-preserving Excel previews. Actual sample/full export checks are recorded in the [chemical-health report](../docs/research/reports/CHEMICAL_HEALTH_FINDINGS.md). No synthetic fixture is a scientific observation.

## Notebook migration checks

The analysis definitions now live in [topic notebooks](../EDA/README.md). Five additional tests check definition-only imports, cell-tag/source identity, unchanged raw-byte hashing, and missing or duplicate notebook cells. Two inline-figure tests check in-memory SVG rendering and figure cleanup on failure. Saved outputs do not affect source fingerprints. The existing scientific test files and assertions are unchanged; the suite now includes the bounded AChE, retail and product-chemistry cases below.

## Bounded AChE case checks

Twelve new synthetic regressions in [test_malathion_case.py](test_malathion_case.py) check exact source identity/version, concentration-label precision, true scale conflicts, missing versus real-zero values, incomplete-unit source quarantine, molar-unit equivalence, refused clinical/mixture/extrapolation requests, whole-SID holdouts, unsupported flat curves, stale-model fingerprints and immutable acquisition failures. Fixtures are not new scientific observations; existing test files are unchanged.

~~~powershell
python -B -m unittest discover -s test_cases -p test_malathion_case.py -v
~~~

Actual sample/full rebuilds, source reconciliation and terminal examples are documented in the [case findings](../docs/research/reports/MALATHION_MALAOXON_FINDINGS.md).

## Retail catalogue checks

Eleven synthetic regressions in [test_retail_catalogue.py](test_retail_catalogue.py) check missing ingredients, original units, exact SKU/category identity, absent/duplicate page records, source claim attribution, manufacturer parsing, refused cross-barcode ingredient borrowing, literal discovery, exact selection, bounded fruit comparisons and publication validation. A product/chemical evidence link leaves crop exposure and human risk unknown. These fixtures do not supply scientific observations. Sample/full source checks and actual selector examples are in the [retail findings](../docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md).

## Product chemistry and crop mapping

Twelve synthetic regressions in [test_product_chemistry.py](test_product_chemistry.py) cover unresolved nutrient/mixture identities, symmetric unknown pairs, candidate phosphate-form concerns, elemental sulfur versus sulfate, solvent versus horticultural oil, exact/duplicate IDs, citrus interval overrides and grape restrictions, excluded post-harvest outcomes, source-quote/formulation validation, related-study crop contexts, missing declarations, fruit selection and stale fingerprints. Existing test sources are unchanged. Actual source reconciliation, sample/full builds and CLI results are documented in the [mapping findings](../docs/research/reports/PRODUCT_CHEMISTRY_FINDINGS.md).

## Expanded retail collection

Seventeen synthetic regressions in [test_retail_collection.py](test_retail_collection.py) check complete pagination, rejected repeated/missing/drifting pages and duplicate IDs, empty success shells, mass/volume pack separation, GTIN checksums and zero-padding, pack/formulation conflicts, missing ingredient/seed-treatment states, source quotes, literal search, exact IDs, nonmutating dry-run planning, script-free text, corroborated chemical names/CAS/CIDs and reviewed external manufacturer name/pack links. These fixtures are not chemical observations. The [collection report](../docs/research/reports/RETAIL_COLLECTION_FINDINGS.md) records actual inventory and source checks; existing scientific test files remain unchanged.

Seven additional synthetic [label regressions](test_retail_labels.py) cover image/parent hashes, gallery provenance, observed barcode/pack conflicts, empty/negative reviews, inherited formulation blocks and printed `gm` units. They check evidence handling, not the scientific accuracy of visual transcriptions. ## Reaction, health and food evidence

Fourteen [reaction/health regressions](test_reaction_health.py) check symmetric/distinct pairs, participant identity, unknown outcomes, refused projection of larger mixtures and identity-limited candidates, biological response versus chemical reaction, complete pair-search reconciliation, source anchors/review depth, unsupported equations/risk scores, numeric provenance/units, unresolved nutrient forms, original reference units and separation of animal/consumer and parent/metabolite reference values. These fixtures are not new scientific observations or a scientific validation of the source conclusions. Actual sample/full source and record checks are documented in the [reaction/health/food findings](../docs/research/reports/REACTION_HEALTH_FOOD_FINDINGS.md).

## Integrated product/fruit/health chain

[test_product_chain.py](test_product_chain.py) checks complete symmetric pair enumeration, unknown compositions/outcomes, conditional oil-spray/citrus rules, reporting terms versus actual reactive species, related biology versus exact product outcomes, material/CAS evidence scope, nondetect bounds, fruit-part/unit/provenance validation and unreviewed declaration roles. These synthetic fixtures validate evidence handling, not chemical reactions or human risk. Actual kernel, source and selector checks are recorded in the [integrated findings](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md).

Six new cases in [test_product_chain_followup.py](test_product_chain_followup.py) check acquired-versus-web-only provenance, required source hashes, refused missing/ambiguous sources, measured-versus-modelled fruit records and nonfinite residues. Earlier test sources are unchanged. These are evidence-handling regressions, not chemical or clinical validation.

Fifteen synthetic cases in [test_product_outcome_extraction.py](test_product_outcome_extraction.py) check physical-cell origin preservation, spans/gaps/overlaps, censoring, multiplicity without trial expansion, true zero versus missing, unparsed-expression quarantine, clinical anchors, denominator and percentage validation, retained cohort overlap and unavailable sources. Earlier tests remain unchanged. These are evidence-handling checks, not additional toxicology or clinical observations.

## Linked dataset checks

Ten [linked dataset regressions](test_linked_databases.py) cover CAS checksums, toxicology missing sentinels, guidance versus clinical evidence, ND/BQL result handling, parent/metabolite separation, external product composites, ambiguous ChEBI forms, explicit Rhea participants/master IDs and atomic database publication on a broken foreign key. Source-data and actual SQL reconciliation are recorded in the [dataset findings](../docs/research/reports/LINKED_DATASET_FINDINGS.md).

## Repository structure and shared datasets

`test_restructure.py` checks compatible-schema combination, exact-copy lineage, retained conflicting values, leading zeros and blanks, schema/key errors, download option forwarding and continued independent batches after failure. Existing downloader tests retain their assertions and fixtures; only their import paths were updated with user approval.

## Product/component/reaction database

`python -B -m unittest test_cases.test_product_reaction_database` runs ten regressions for missing/censored values, model-versus-observation semantics, citation/pointer preservation, metabolite identities, APVMA orphan/selection handling, source checksums, path boundaries and failed-publication preservation. The [database report](../docs/research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md) records source reconciliation and actual CSV/SQLite integration checks.

## Folder organisation and source inventories

`python -B -m unittest test_cases.test_repository_organisation` runs six cases covering explicit export categories, unattempted and manifest-only routes, conflicting asset URLs, acquired-versus-local-file state, idempotent Excel refreshes preserving unrelated sheets, and native Windows batch failure/dry-run propagation. The current acceptance receipt is `EDA/metadata/repository_organisation_validation_2026-12-11.json`.


## Additional toxicology sources and interrupted transfers

Six extraction cases in [test_toxicology_extension.py](test_toxicology_extension.py) preserve exact-CAS selection, source row grain, original precision/qualifiers, protocol fields, missing values, empty target coverage and required-source failures. Human records with undetermined experimental status remain review-required rather than being labelled guidance. [test_interrupted_download.py](test_interrupted_download.py) verifies that incomplete HTTP responses become source failures and cannot publish partial files.

Actual source/database reconciliation is separate from these synthetic tests: [additional toxicology findings](../docs/research/reports/TOXICOLOGY_EXTENSION_FINDINGS.md) and `EDA/scripts/validate_toxicology_extension.py` retain the source, pre-build baseline and publication checks.
