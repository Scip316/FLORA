# FLORA

Repository status reviewed: 2 December 2026.

FLORA researches how agricultural chemicals may affect human health and, later, how cultivation choices can prevent harmful outcomes.

**Current T1 work: chemical-health evidence and product/compound/crop mapping.** Identify substances precisely, organise health evidence by endpoint, route, dose and duration, and map product declarations, conditional incompatibilities and growing-crop effects. Start with the [chemical-health research guide](docs/research/chemical_health/README.md), [T1 specification](docs/specifications/T1_FOOD_ASSESSMENT.md) and [current work](docs/TODO.md).

The later integration is **products -> chemicals -> crop/food -> human health**. Its farming window runs from planting through harvest, inclusive. Post-harvest washing, storage, transport and preparation are excluded as assessment factors. Washing varies by product and method, so it is not a baseline.

## What exists

- [Product/compound/pair/crop EDA](docs/research/reports/PRODUCT_CHEMISTRY_FINDINGS.md): seven growing products, 15 partial declarations, all 21 product pairs, seven conditional class findings and eleven crop-evidence records. All pair compatibility verdicts and exact-product harvest outcomes remain unknown.
- [Retail inputs and fruit pilot](docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md): four gardening-input listings and three fruit listings, exact identity/declaration checks, a terminal selector and fruit attribute comparisons. Crop outcomes, residues and human risk remain unknown.
- Source inventories, downloaded scientific datasets and source-specific EDA. The original completed batch contains 52 files from 27 source IDs; later batches have separate manifests.
- [Pre-harvest catalogue, equation and hazard EDA](docs/research/reports/PREHARVEST_FINDINGS.md), including three reviewed formulations, 252 aqueous/phase equations and condition-specific findings.
- Validated [formula export](EDA/notebooks/chemical_health/01_chemical_identity.ipynb): 15 CAS-corroborated PubChem candidates, with 12 matching exact-CAS OpenFoodTox formula strings.
- [First chemical-to-health evidence EDA](docs/research/reports/CHEMICAL_HEALTH_FINDINGS.md): 97 source document entities across seven chemicals, 51 reference-family records across nine chemicals, explicit context gaps and two targeted endpoint reviews. This is evidence coverage, not causal correlation or a risk score.
- [Quantitative malathion/malaoxon AChE case](docs/research/reports/MALATHION_MALAOXON_FINDINGS.md): 832 compatible assay observations, qualified pathway/mixture findings and two bounded assay-response models. No clinical risk score is claimed.
- A historical [terminal/Excel evidence-retrieval prototype](T1_Pipeline/README.md). Its orange scenarios are post-harvest examples. It has no validated health-risk model or cultivation recommendation engine.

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

Open the [chemical identity notebook](EDA/notebooks/chemical_health/01_chemical_identity.ipynb), then the [health-evidence notebook](EDA/notebooks/chemical_health/02_health_evidence.ipynb) and [quantitative malathion/malaoxon case](EDA/notebooks/chemical_health/03_malathion_malaoxon.ipynb). The [notebook guide](EDA/README.md) groups all analyses into five topics and explains viewing results versus rebuilding them. Analysis implementations live in the notebooks; small import adapters preserve the existing tested interfaces.

Use a Python 3.10 environment with the [pinned notebook dependencies](EDA/requirements.txt) installed. Select that environment as the notebook kernel. [req.txt](req.txt) is a full historical environment freeze, not a minimal installation manifest. Reproduction commands and prerequisites are in the [download](downloads/README.md), [EDA](EDA/README.md) and [prototype](T1_Pipeline/README.md) guides.

Run offline checks from the repository root:

```powershell
python -B -m unittest discover -s test_cases -p "test_*.py"
```
