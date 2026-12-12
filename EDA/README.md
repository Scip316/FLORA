# FLORA research notebooks

The product/reaction database exports now use category subfolders: products, chemistry, reactions, health, soil and provenance. Its notebook resolves these through `export_path`; the output mapping is recorded in `summary.json`. The [dataset catalogue](<../research notes/catalogues/research_catalog.xlsx>) locates all acquired sources and generated outputs. Current notebook locations and module names remain unchanged.

Repository layout reviewed: 11 December 2026. Scientific source and report dates remain as recorded.

Start with the **product/fruit/health chain** in the pre-harvest topic. Each notebook keeps analysis code, source context, findings, result tables and inline charts together.

## Topics and findings

| Topic | Notebooks | Findings |
|---|---|---|
| Chemical health | [1. Identity and formulas](notebooks/chemical_health/01_chemical_identity.ipynb), [2. Health evidence](notebooks/chemical_health/02_health_evidence.ipynb), [3. Malathion/malaoxon case](notebooks/chemical_health/03_malathion_malaoxon.ipynb), [4. Reactions, health and food](notebooks/chemical_health/04_reactions_health_food.ipynb), [5. Linked datasets](notebooks/chemical_health/05_linked_databases.ipynb), [6. Product/component/reaction database](notebooks/chemical_health/06_product_reaction_database.ipynb) | Formula/identity coverage, endpoint/reference coverage, source-specific AChE EDA, six-pair reaction/mixture review and effects on growing food |
| Pre-harvest | [1. Products and reactions](notebooks/preharvest/01_products_reactions.ipynb), [2. Retail inputs and fruits](notebooks/preharvest/02_retail_inputs_fruits.ipynb), [3. Compounds, pairs and crop effects](notebooks/preharvest/03_product_compounds_crop_effects.ipynb), [4. Expanded catalogue collection](notebooks/preharvest/04_retail_catalogue_collection.ipynb), [5. Product, fruit and health chain](notebooks/preharvest/05_product_fruit_health_chain.ipynb) | Declarations, equations, condition restrictions, retail identities, pair/crop coverage and reconciled public-category collection |
| Residue monitoring | [1. Hypotheses](notebooks/monitoring/01_hypotheses.ipynb), [2. Concentrations and clusters](notebooks/monitoring/02_concentrations_clusters.ipynb), [3. Reporting states and origins](notebooks/monitoring/03_reporting_origins.ipynb) | Historical exploratory associations, K-means/EM, reporting states and identity links |
| Source coverage | [1. Acquired data](notebooks/source_coverage/01_acquired_data.ipynb), [2. Source profiles](notebooks/source_coverage/02_source_profiles.ipynb), [3. Coverage findings](notebooks/source_coverage/03_coverage_findings.ipynb), [4. Shared product datasets](notebooks/source_coverage/04_shared_datasets.ipynb) | Original-batch EDA and reconciliation of 52 files / 27 sources / 340 profiled tables |
| Evidence retrieval | [Consolidated evidence](notebooks/retrieval/01_consolidated_evidence.ipynb) | Linked research tables for the existing terminal/Excel retrieval prototype |

Current T1 research follows products -> substances -> interactions -> growing food -> human health, including direct substance/mixture health routes. Planting through harvest is the farming boundary. Post-harvest records retain their source context; washing is not a baseline. Coverage, correlation, crop injury and shared ingredients do not establish causal human-health effects.

## Open and run

Use Python 3.10 or later and install the pinned [notebook dependencies](requirements.txt) in a project environment:

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r EDA/requirements.txt
~~~

Open a notebook in Jupyter or an editor with Python notebook support, selecting that environment as the kernel. The terminal helper below uses the Python interpreter that launches it; activate the environment or substitute .\.venv\Scripts\python.exe for python.

Run all cells in order. Each notebook provides:

1. Topic findings and a link to the detailed scientific report.
2. Repository setup and REBUILD/SAMPLE controls.
3. Actual analysis definitions, collapsed for readability and available to edit.
4. An optional export rebuild.
5. Saved-run summaries, bounded CSV previews, charts rendered directly in the notebook, and interpretation limits.

The default REBUILD=False displays existing exports. Set REBUILD=True to recompute; SAMPLE=True uses separate representative outputs in the notebooks that support it. Start with the original [downloaded sources](../downloads/README.md); ignored result files must exist or be rebuilt before their previews can load. Historical full passes may be expensive. The source-profile Access group requires the pinned access-parser package. The malathion/malaoxon notebook also requires the separate case sources: run python -B downloads/download.py health-case --core before its first rebuild.

Some historical sample exports have no independent validation JSON. Those notebooks explicitly identify that limitation; they do not claim full-run validation for a sample.

For a fresh rebuild, acquire the sources and run the three source-coverage notebooks in order. Then run pre-harvest products/reactions before chemical identity, followed by health evidence. The historical monitoring branch runs hypotheses, concentrations/clusters, then reporting/origins; consolidation consumes those full monitoring exports. Existing validated outputs can be viewed without rerunning the earlier branches.

## Terminal execution

The helper executes the actual notebook cells in a Python kernel and saves their outputs:

~~~powershell
python -B EDA/scripts/notebook_support.py chemistry_formulas
python -B EDA/scripts/notebook_support.py chemical_health --rebuild --sample
python -B EDA/scripts/notebook_support.py chemical_health --rebuild
python -B EDA/scripts/notebook_support.py malathion_case --rebuild
python -B EDA/scripts/notebook_support.py retail_catalogue --rebuild --sample
python -B EDA/scripts/notebook_support.py retail_catalogue --rebuild
python -B EDA/scripts/notebook_support.py product_chemistry --rebuild --sample
python -B EDA/scripts/notebook_support.py product_chemistry --rebuild
python -B EDA/scripts/notebook_support.py retail_collection --rebuild --sample
python -B EDA/scripts/notebook_support.py retail_collection --rebuild
python -B EDA/scripts/notebook_support.py reaction_health --rebuild
python -B EDA/scripts/notebook_support.py product_chain --rebuild --sample
python -B EDA/scripts/notebook_support.py product_chain --rebuild
python -B EDA/scripts/notebook_support.py linked_databases --rebuild
python -B EDA/scripts/notebook_support.py product_reaction_database --rebuild
python -B EDA/scripts/notebook_support.py shared_datasets --rebuild
python -B EDA/scripts/notebook_support.py all
python -B EDA/scripts/notebook_support.py all --rebuild
~~~

Use the module names in the helper's --help output to select other notebooks. Extra analysis options follow --, for example:

~~~powershell
python -B EDA/scripts/notebook_support.py complete_eda --rebuild -- --only toxicity_references
~~~

## Source code and generated files

The nineteen analysis implementations live in .ipynb files. Three tiny compatibility imports remain under scripts/ for the existing chemical-health/formula/pre-harvest tests; notebook_support.py loads only tagged definition cells for imports. Findings and rebuilds do not run on import. There is one implementation of each calculation.

The expanded retail notebook requires its separate acquisition plan/manifest, curated composition/conflict reviews, hash-bound manual label transcriptions and earlier malathion synonym snapshot. See the [collection findings](../docs/research/reports/RETAIL_COLLECTION_FINDINGS.md). Original manufacturer label photos remain raw evidence, distinct from generated charts. Its current-category denominator is separate from historical pilot additions; it does not automatically expand the interaction notebook's reviewed seven-product scope.

The [reaction/health/food notebook](notebooks/chemical_health/04_reactions_health_food.ipynb) requires current expanded collection exports, its own source plan/manifest and curated evidence, and the reused malathion sources. It accounts for all declaration rows, keeps individual health, binary biology, identity-limited candidates and chemical transformations separate, and renders charts inline. Rebuild with `python -B EDA/scripts/notebook_support.py reaction_health --rebuild --sample`, then omit `--sample` for the full pass. [Findings and source limits](../docs/research/reports/REACTION_HEALTH_FOOD_FINDINGS.md).

Derived datasets are now grouped by owner and purpose; notebook source remains grouped by analysis purpose:

| Folder | Contents |
|---|---|
| ../data/derived/Shared/ | Reusable source profiles, identity/composition references and consolidated product views |
| ../data/derived/T1/ | Purpose-specific product, interaction, health and monitoring CSVs, validation and fingerprints |
| ../data/derived/T2/ | Destination for future T2-specific exports; no T2 producer currently exists |
| workbooks/ | Excel review results |
| metadata/ | Original-batch metrics, environment and coverage |
| ../data/derived/T1/evidence/, ../data/derived/T1/runs/ | Historical retrieval datasets, SQLite and generated retrieval reports |

Notebooks, their compact saved result previews, curated records and manifests remain versionable. Charts are generated in memory and displayed inline; the notebooks do not create or read standalone PNG files. Markdown reports remain the written record for correlation tracking, evidence, limitations and decisions. Complete CSVs, validation metadata and required workbooks retain their data/reuse roles. Raw/generated folders and notebook checkpoints remain ignored. Notebook code fingerprints use source cells and tags, excluding saved outputs and execution counts; raw-source hashes still use exact file bytes.

For notebook inputs, hash_basis=notebook_source_cells identifies the canonical source representation; its bytes field measures that representation. Original downloaded-source byte counts retain their physical-file meaning.

See the [current chemical-health findings](../docs/research/reports/CHEMICAL_HEALTH_FINDINGS.md), [source inventory](<../research notes/README.md>) and [work plan](../docs/TODO.md).

The [integrated chain notebook](notebooks/preharvest/05_product_fruit_health_chain.ipynb) requires current `retail_collection` and `reaction_health` exports, the separate product-chain acquisition plan/manifest, curated identity/role/evidence records and the original DB005 workbook. It links 70 inventoried products and all 2,415 pairs; 159 seed-treatment identities remain unknown and excluded from chemical pairing. Its hash-validated OpenFoodTox cache is shared by sample/full runs, without changing the original health module. FAO web-only residue transcription stays explicitly separate from acquired bytes. [Findings, provenance and commands](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md).

The 6December follow-up adds nine qualified cases and one tomato residue observation to `product_chain`. Web-only fruit transcriptions retain an empty original hash; transcriptions from acquired originals retain that source's verified SHA-256. Neither status means the numerical transcription was automatically validated. The original mandarin chart stays within its own trial; different crops, formulations and clinical routes are not pooled. [Follow-up findings and source-quality flags](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md#follow-up-collection-6-december-2026).

The same `product_chain` notebook now extracts structured human/crop outcomes from an eight-unit plan over seven acquired assets. New CSVs retain clinical cohort overlap, animal protocols, original crop series/qualifiers/multiplicities, harvested-fruit mean/SD records and source-fitted field parameters separately. Six source tables retain 750 physical cell origins; 929 list entries are not 929 independent experiments. The source-specific preview and charts are part of the existing notebook, with no second implementation or standalone image exports. [Extraction contract and findings](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md#structured-outcome-extraction-6-december-2026).

The [linked-datasets notebook](notebooks/chemical_health/05_linked_databases.ipynb) acquires no data on execution: it verifies the separate 24-asset manifest, parses actual CPDat/ToxRef/ToxVal/PDP/Rhea files, reuses qualified chain outcomes and writes CSVs plus a SQLite database with checked keys. External products, monitoring, guidance, animal studies, clinical cases and biochemical reaction candidates retain separate scopes. [Dataset findings and SQL examples](../docs/research/reports/LINKED_DATASET_FINDINGS.md). The [12 December toxicology expansion](../docs/research/reports/TOXICOLOGY_EXTENSION_FINDINGS.md) adds six source tables and 160 qualified reference records; source quality and experimental-status flags remain explicit.

## Shared product EDA

Start with [shared product datasets](notebooks/source_coverage/04_shared_datasets.ipynb) for one compatible CSV per entity across the product-chain, linked-database and expanded-retail views. Rebuild its per-purpose inputs first, then run `python -B EDA/scripts/notebook_support.py shared_datasets --rebuild`. Full and sample data are kept separate. Row lineage and conflict files preserve original fields and sources. These consolidated views do not pool independent studies or turn missing ingredients into complete formulations.

The [product/component/reaction extension](../docs/research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md) consumes current full linked exports and its separate 24-asset acquisition manifest. It adds external product-register and soil records, PubChem annotations and explicitly labelled model predictions, with CSV/SQLite links and original-source context.
