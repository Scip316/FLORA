# T1 product comparison and evidence retrieval

Updated: 11 December 2026.

T1 compares Product A and Product B through disclosed ingredients, individual health evidence, documented interactions and supported crop/human consequences. Its agricultural window is planting through harvest. The [current contract](../docs/specifications/T1_FOOD_ASSESSMENT.md) and [findings](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md) define the evidence boundary.

## Current selector

Use `products.py --chain` for the integrated inventory. Queries expose related source evidence and missing links; they do not establish complete recipes, arbitrary reaction predictions, crop-use authorisation or safe/unsafe mixtures.

~~~powershell
python -B T1_Pipeline/products.py --chain search Horti
python -B T1_Pipeline/products.py --chain compounds FP_175093
python -B T1_Pipeline/products.py --chain health FP_90170634
python -B T1_Pipeline/products.py --chain compatibility PH_BONIDE_SULFUR_US FP_90045881 --crop orange
python -B T1_Pipeline/products.py --chain food-effects FP_90091003
python -B T1_Pipeline/products.py --chain trace --product FP_175093 --fruit FP_13293397
~~~

For a specific A/B comparison, inspect both ingredient lists and health queries, then the exact pair and applicable crop/source contexts. The commands provide linked evidence components; a validated automatic end-to-end risk engine is not implemented.

| Query | Output |
|---|---|
| `search` / `show` | Exact inventory identity and available source context |
| `compounds` | Partial declarations, quantities/bases, identity links and unresolved composition |
| `health` | Substance documents/references, qualified cases and structured human/animal observations |
| `compatibility` | General pair row, conditional rules and related evidence; unsupported outcomes stay unknown |
| `food-effects` / `trace` | Crop/fruit evidence and structured source records; selected retail-fruit treatment remains unobserved |

Human document previews are limited to thirty entities; structured outcome previews to twenty rows per group, with full counts. Metadata retains whether a link concerns a declared substance, a related metabolite or an unverified material grade. Source-record counts are not independent patient/trial totals.

The full integrated inventory has 70 products and 2,415 pairs. `--sample` uses a separate ten-product run. Unknown IDs, stale source fingerprints and unsupported modes are refused. `--collection` supports the broader retail search/show/compounds inventory, including unresolved seed treatments.

## Rebuild inputs

Use Python 3.10 and the [pinned notebook dependencies](../EDA/requirements.txt). Acquire the separate source plans through the [download guide](../downloads/README.md); then run:

~~~powershell
python -B EDA/scripts/notebook_support.py retail_collection --rebuild
python -B EDA/scripts/notebook_support.py reaction_health --rebuild
python -B EDA/scripts/notebook_support.py product_chain --rebuild --sample
python -B EDA/scripts/notebook_support.py product_chain --rebuild
~~~

Raw bytes are reused in place. Generated tables remain under `data/derived/T1/product_chain/`, with separate sample outputs. Canonical analysis lives in the notebook and charts render inline.

## Bounded assay prototype

`health_case.py` exposes the [malathion/malaoxon laboratory-response case](../docs/research/reports/MALATHION_MALAOXON_FINDINGS.md). Its chemical, assay and concentration constraints remain applicable; it is not a human-risk or cultivation model.

The [linked reference database](../docs/research/reports/LINKED_DATASET_FINDINGS.md) is generated separately by `linked_databases`. It supplies CSV/SQLite research joins and does not add a validated human-risk model or automatically change the existing selector's output.

The additional [product/component/reaction database](../docs/research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md), built by `product_reaction_database`, copies those reference tables and adds external product-register, soil-fate, PubChem and predicted-transformation records. Its CSVs and SQLite views expose qualified links and unknown consequences; the existing selector retains its established inputs.

Past delivery changes and reproduction references are in [LEGACY.md](../docs/LEGACY.md).
