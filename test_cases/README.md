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

The analysis definitions now live in [topic notebooks](../EDA/README.md). Five additional tests check definition-only imports, cell-tag/source identity, unchanged raw-byte hashing, and missing or duplicate notebook cells. Two inline-figure tests check in-memory SVG rendering and figure cleanup on failure. Saved outputs do not affect source fingerprints. The existing scientific test files and assertions are unchanged; the full suite has 47 tests.
