# Project FLORA (Food, Land, Optimisation, Research and Agriculture)

FLORA's current focus is fresh fruit before consumption: natural composition, growing conditions and inputs, harvest and ripening, commercial washing and coatings, packaging, transport, storage and ordinary household washing. Assess what remains on or in the raw edible portion and its potential human-health relevance. Cooking, frying, juicing and manufactured fruit products are background research. Broader fruit/vegetable coverage remains available. For now, use manufacturer product labels for composition and traceable online examples/videos to infer provisional usage baselines. See [current T1 research/source policy](docs/specifications/T1_FOOD_ASSESSMENT.md#12-current-research-direction-and-source-policy); estimates, hypotheses and unknowns remain distinct from observed effects.

## Research into farming choices

1. Assess the potential effects of food and the chemicals used in its production on human health.
2. Recommend alternative farming products that may reduce documented health risks while maintaining farming effectiveness.
3. Develop a crop rotation planning system with suitable product recommendations.

## How it works

| Task | Input | Purpose | Pipeline |
|---|---|---|---|
| **Food Assessment** | Region, season, fruit type, and known pesticides, fertilisers or other chemicals used | Assess whether the chemicals used may directly or indirectly affect human health, based on available evidence. | T1_Pipeline |
| **Product Substitution** | Current fertilisers, pesticides and other farming inputs, with crop and usage details where known | Compare replacement products that achieve the same farming outcome with lower documented human-health risks and acceptable trade-offs. | T1_Pipeline |
| **Crop Rotation Planning** | Region, season, previous three crops, desired crops for the next three cycles, and optionally available fertiliser stock | Use historical data to recommend a three-cycle crop rotation plan and suitable products, informed by documented health risks. | T2_Pipeline |

Crop Rotation Planning offers two modes: 
1. **cost-efficient**, which aims to use a compatible set of products across all three cycles
2.  **crop-specific optimisation**, which selects products for each crop's requirements.

## Repository structure

```text
code_template/   Shared Python functions
T1_Pipeline/    Food Assessment and Product Substitution
T2_Pipeline/    Crop Rotation Planning
app/            Future web interface
data/           Downloaded databases and Excel input templates
research notes/ Source inventories, literature and research notes
downloads/      API and HTTPS database download script
EDA/            Analysis scripts and generated results
test_cases/     Example inputs and expected results
docs/           Project plans and documentation
```

## Documentation

- [EDA report index and reading order](docs/research/reports/README.md)
- [Latest EDA: reporting states, origin and by-products](docs/research/reports/MONITORING_FOLLOWUP_2026-11-30.md)
- [Continued EDA and K-means/EM findings](docs/research/reports/RAW_FRUIT_EDA_2026-11-30.md)
- [Whole-fruit journey: supplied-source reviews and related research](docs/research/notes/FRUIT_LIFECYCLE_RESEARCH.md)
- [Research files and folder guide](<research notes/README.md>)
- [Database download commands](downloads/README.md)
- [EDA commands and outputs](EDA/README.md)
- [Complete acquired-data EDA and follow-up](docs/research/reports/EDA_COMPLETE_2026-11-30.md)
- [140-hypothesis EDA: residues and by-products](docs/research/reports/HYPOTHESIS_EDA_2026-11-30.md)
- [EDA readiness and remaining data gaps](docs/research/reports/DATA_READINESS.md)
- [Project plan](docs/PROJECT_FLORA.md)
- [T1 — Food Assessment and Product Substitution](docs/specifications/T1_FOOD_ASSESSMENT.md)
- [T2 — Crop Rotation Planning](docs/specifications/T2_PLANT_PLANNING.md)
- [Workflow and TODO](docs/TODO.md)

The root [req.txt](req.txt) records `python -m pip freeze` from the current Python 3.10 environment. The [EDA requirements](EDA/scripts/requirements.txt) provide the smaller pinned analysis dependency list, including the separately installed Access reader. Downloaded databases in `data/raw/` and generated EDA outputs are excluded by `.gitignore`; source inventories and acquisition manifests remain available in `research notes/`.
