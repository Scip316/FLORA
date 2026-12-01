# Test cases

Targeted standard-library unittest checks now cover the first T1 research-retrieval prototype and supplemental source acquisition. Existing scientific inputs are not modified by these fixtures. T2 and a full exposure/interaction assessment test suite remain future work.

```powershell
python -B -m unittest discover -s test_cases -p "test_*.py"
```

The T1 checks exercise exact crop matching, source/matrix separation, optional quantities, unknown inputs, explicit percentage bases, scenario alternatives, unresolved labels and retained study qualifiers. Full-workflow CLI/Excel validation is described in the [worked-case report](../docs/archive/reports/T1_ORANGE_PROTOTYPE_2026-11-30.md). Earlier EDA validation remains beside each pass under `EDA/tables/`; use the [report index](../docs/research/reports/README.md).

## Pre-harvest batch regression checks

~~~powershell
python -B -m unittest discover -s test_cases -p test_preharvest_products.py -v
~~~

The new synthetic cases check exact crop/stage exclusions, ambiguous CAS handling, source equation/analytical-expression preservation, missing-composition retention, co-formulation grain and immutable validated source publication. They do not constitute chemical experiments or health-risk validation. See the [batch report](../docs/research/reports/PREHARVEST_CATALOGUE_EDA_2026-12-01.md).
