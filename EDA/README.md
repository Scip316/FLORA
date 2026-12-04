# FLORA research notebooks

Repository status reviewed: 2 December 2026.

Start with the **chemical health** topic. Each notebook keeps the analysis code, source context, findings, result tables and relevant charts together.

## Topics and findings

| Topic | Notebooks | Findings |
|---|---|---|
| Chemical health | [1. Identity and formulas](notebooks/chemical_health/01_chemical_identity.ipynb), [2. Health evidence](notebooks/chemical_health/02_health_evidence.ipynb), [3. Malathion/malaoxon case](notebooks/chemical_health/03_malathion_malaoxon.ipynb) | Formula/identity coverage, endpoint/reference coverage, and source-specific AChE dose-response EDA with a bounded assay prototype |
| Pre-harvest | [1. Products and reactions](notebooks/preharvest/01_products_reactions.ipynb), [2. Retail inputs and fruits](notebooks/preharvest/02_retail_inputs_fruits.ipynb), [3. Compounds, pairs and crop effects](notebooks/preharvest/03_product_compounds_crop_effects.ipynb) | Product declarations, source equations, condition restrictions, retail identities, pair evidence and crop-effect coverage |
| Residue monitoring | [1. Hypotheses](notebooks/monitoring/01_hypotheses.ipynb), [2. Concentrations and clusters](notebooks/monitoring/02_concentrations_clusters.ipynb), [3. Reporting states and origins](notebooks/monitoring/03_reporting_origins.ipynb) | Historical exploratory associations, K-means/EM, reporting states and identity links |
| Source coverage | [1. Acquired data](notebooks/source_coverage/01_acquired_data.ipynb), [2. Source profiles](notebooks/source_coverage/02_source_profiles.ipynb), [3. Coverage findings](notebooks/source_coverage/03_coverage_findings.ipynb) | Original-batch EDA and reconciliation of 52 files / 27 sources / 340 profiled tables |
| Evidence retrieval | [Consolidated evidence](notebooks/retrieval/01_consolidated_evidence.ipynb) | Linked research tables for the existing terminal/Excel retrieval prototype |

Immediate T1 work is chemicals to human health. Later product/crop integration covers planting through harvest. Post-harvest records retain their source context; washing is not a baseline. Coverage, correlation and clusters do not establish causal human-health effects or risk classes.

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

The default REBUILD=False displays existing exports. Set REBUILD=True to recompute; SAMPLE=True uses separate representative outputs in the notebooks that support it. Start with the original [downloaded sources](../downloads/README.md); ignored result files must exist or be rebuilt before their previews can load. Historical full passes may be expensive. The source-profile Access group requires the pinned access-parser package. The malathion/malaoxon notebook also requires the separate case sources: run python -B downloads/acquire_health_case.py --core before its first rebuild.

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
python -B EDA/scripts/notebook_support.py all
python -B EDA/scripts/notebook_support.py all --rebuild
~~~

Use the module names in the helper's --help output to select other notebooks. Extra analysis options follow --, for example:

~~~powershell
python -B EDA/scripts/notebook_support.py complete_eda --rebuild -- --only toxicity_references
~~~

## Source code and generated files

The thirteen analysis implementations live in .ipynb files. Three tiny compatibility imports remain under scripts/ for the existing chemical-health/formula/pre-harvest tests; notebook_support.py loads only tagged definition cells for imports. Findings and rebuilds do not run on import. There is one implementation of each calculation.

The original scripts' exported data paths are preserved:

| Folder | Contents |
|---|---|
| tables/ | Complete CSVs, per-pass summaries, validation and source fingerprints |
| workbooks/ | Excel review results |
| metadata/ | Original-batch metrics, environment and coverage |
| ../data/processed/ | Consolidated T1 evidence and retrieval reports |

Notebooks, their compact saved result previews, curated records and manifests remain versionable. Charts are generated in memory and displayed inline; the notebooks do not create or read standalone PNG files. Markdown reports remain the written record for correlation tracking, evidence, limitations and decisions. Complete CSVs, validation metadata and required workbooks retain their data/reuse roles. Raw/generated folders and notebook checkpoints remain ignored. Notebook code fingerprints use source cells and tags, excluding saved outputs and execution counts; raw-source hashes still use exact file bytes.

For notebook inputs, hash_basis=notebook_source_cells identifies the canonical source representation; its bytes field measures that representation. Original downloaded-source byte counts retain their physical-file meaning.

See the [current chemical-health findings](../docs/research/reports/CHEMICAL_HEALTH_FINDINGS.md), [source inventory](<../research notes/README.md>) and [work plan](../docs/TODO.md).
