# FLORA

Repository status reviewed: 6 December 2026.

FLORA researches how products used during cultivation, their substances and interactions may affect growing food and human health, to support prevention before harvest.

**Current T1 target: compare Product A and Product B through disclosed ingredients, substance health evidence, documented interactions and supported fruit/crop and human effects.** The full chain is products -> substances -> interactions -> growing food -> human health. Missing formulations, reactions and exposure links stay unknown. See the [T1 contract](docs/specifications/T1_FOOD_ASSESSMENT.md), [current work](docs/TODO.md) and [integrated findings](docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md).

The farming window runs from planting through harvest, inclusive. Post-harvest washing, storage, transport and preparation are excluded as assessment factors. Washing is not a baseline. Toxicology and dietary-reference context remain necessary to interpret potential human consequences.

## What exists

- [Linked CSV and SQLite datasets](docs/research/reports/LINKED_DATASET_FINDINGS.md): actual CPDat composition, ToxRefDB, selected ToxValDB, USDA PDP and Rhea/ChEBI downloads with source IDs and qualified chemical/study/sample/reaction joins. External product records and monitoring do not establish exact NTUC formulations or preharvest causal outcomes.

- Structured outcome extraction from seven acquired assets: 83 crop/region summaries, 929 source-list entries, fifteen clinical observations, two animal endpoints, fourteen harvested-fruit/context records and fourteen source-fitted field parameters. Units, cohort overlap, repeated lists and uncertainty remain explicit.
- [Integrated product/fruit/health EDA](docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md): 70 inventoried products, 122 declaration links, eight named reference CAS identities and all 2,415 distinct product pairs. Conditional label/group rules, substance health references, fruit evidence and unknown exact-product outcomes remain explicit.
- [Reactions, health and growing-food EDA](docs/research/reports/REACTION_HEALTH_FOOD_FINDINGS.md): all 113 collected declaration links accounted for; four partial health profiles, six chemical pairs, source-qualified transformations and food effects. Three pairs have nonhuman biological evidence; one additional named pair has an unresolved identity discrepancy. No human-risk or safe-mixture verdict.
- [Expanded farming-product collection](docs/research/reports/RETAIL_COLLECTION_FINDINGS.md): all 223 listings exposed in four named public FairPrice guest categories, plus three historical pilot products. Forty-one products have 113 source-qualified declaration links, including reviewed label-photo evidence; complete formulations and the paid vendor inventory remain unverified.
- [Product/compound/pair/crop EDA](docs/research/reports/PRODUCT_CHEMISTRY_FINDINGS.md): seven growing products, 15 partial declarations, all 21 product pairs, seven conditional class findings and eleven crop-evidence records. All pair compatibility verdicts and exact-product harvest outcomes remain unknown.
- [Retail inputs and fruit pilot](docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md): four gardening-input listings and three fruit listings, exact identity/declaration checks, a terminal selector and fruit attribute comparisons. Crop outcomes, residues and human risk remain unknown.
- Source inventories, downloaded scientific datasets and source-specific EDA. The original completed batch contains 52 files from 27 source IDs; later batches have separate manifests.
- [Pre-harvest catalogue, equation and hazard EDA](docs/research/reports/PREHARVEST_FINDINGS.md), including three reviewed formulations, 252 aqueous/phase equations and condition-specific findings.
- Validated [formula export](EDA/notebooks/chemical_health/01_chemical_identity.ipynb): 15 CAS-corroborated PubChem candidates, with 12 matching exact-CAS OpenFoodTox formula strings.
- [First chemical-to-health evidence EDA](docs/research/reports/CHEMICAL_HEALTH_FINDINGS.md): 97 source document entities across seven chemicals, 51 reference-family records across nine chemicals, explicit context gaps and two targeted endpoint reviews. This is evidence coverage, not causal correlation or a risk score.
- [Quantitative malathion/malaoxon AChE case](docs/research/reports/MALATHION_MALAOXON_FINDINGS.md): 832 compatible assay observations, qualified pathway/mixture findings and two bounded assay-response models. No clinical risk score is claimed.

Discovery entries, formula matches, co-occurrence, plant injury and human harm represent different evidence. Missing evidence remains unknown.

## Repository layout

| Folder | Contents |
|---|---|
| [docs/](docs/README.md) | Current scope, requirements and work plan |
| [docs/research/chemical_health/](docs/research/chemical_health/README.md) | Active chemical-to-health research |
| [docs/research/reports/](docs/research/reports/README.md) | Maintained findings, readiness and correlation tracking |
| [research notes/](<research notes/README.md>) | Source catalogues, acquisition plans/manifests and structured research records |
| [data/](data/README.md) | Original downloads, curated product tables, templates and generated data |
| [downloads/](downloads/README.md) | Acquisition scripts |
| [EDA/](EDA/README.md) | Topic notebooks containing analysis, findings, tables and charts |
| [T1_Pipeline/](T1_Pipeline/README.md) | Evidence retrieval and the bounded assay-response terminal prototype |
| [test_cases/](test_cases/README.md) | Offline regression checks |
| [T2_Pipeline/](T2_Pipeline/README.md), [app/](app/README.md), [code_template/](code_template/README.md) | Deferred planning/UI and reserved shared-code locations |

Runtime and data paths are preserved. Raw downloads and generated analyses are ignored by Git; scripts, manifests, curated tables and templates remain versionable.

See the [data versioning guide](data/README.md#what-belongs-in-git) and [.gitignore](.gitignore) for the source/output boundary. Local caches, credentials and editor temporary files are excluded; credential-free environment examples remain versionable. Scientific findings and correlation tracking are maintained in the [report index](docs/research/reports/README.md); superseded plans and setup logs have been removed.

## Running existing work

Start with the [product-to-fruit-to-health notebook](EDA/notebooks/preharvest/05_product_fruit_health_chain.ipynb). The identity, health, reaction and retail notebooks provide its supporting evidence. The [notebook guide](EDA/README.md) groups all 16 analyses into five topics and explains viewing results versus rebuilding them. Small import adapters preserve existing tested interfaces.

Use a Python 3.10 environment with the [pinned notebook dependencies](EDA/requirements.txt) installed. Select that environment as the notebook kernel. [req.txt](req.txt) is a full historical environment freeze, not a minimal installation manifest. Reproduction commands and prerequisites are in the [download](downloads/README.md), [EDA](EDA/README.md) and [prototype](T1_Pipeline/README.md) guides.

Run offline checks from the repository root:

```powershell
python -B -m unittest discover -s test_cases -p "test_*.py"
```
