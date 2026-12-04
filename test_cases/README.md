# Test cases

Repository status reviewed: 2 December 2026.

Targeted standard-library unittest checks now cover the first T1 research-retrieval prototype and supplemental source acquisition. Existing scientific inputs are not modified by these fixtures. T2 and a full exposure/interaction assessment test suite remain future work.

```powershell
python -B -m unittest discover -s test_cases -p "test_*.py"
```

The T1 checks exercise exact crop matching, source/matrix separation, optional quantities, unknown inputs, explicit percentage bases, scenario alternatives, unresolved labels and retained study qualifiers. Full-workflow CLI/Excel validation is described in the [worked-case report](../T1_Pipeline/README.md). Earlier EDA validation remains beside each pass under `EDA/tables/`; use the [report index](../docs/research/reports/README.md).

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
