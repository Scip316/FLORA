# Source acquisition

Repository status reviewed: 2 December 2026. Source snapshots retain their recorded acquisition dates.

Immediate focus: [chemical identity and human-health evidence](../docs/research/chemical_health/README.md). Acquisition batches have separate plans/manifests; source discovery, successful acquisition and applicable health evidence are different statuses. Original source bytes remain under ignored data/raw/.

Run commands from the repository root. Existing hash-matching snapshots are reused; do not edit source files in place.

## Chemical formula snapshots

[acquire_chemistry.py](acquire_chemistry.py) uses the bounded [15-substance target list](<../research notes/acquisition/chemistry_formula_targets.csv>) and writes a separate [property/synonym manifest](<../research notes/acquisition/chemistry_formula_manifest.csv>). The existing full acquisition contains 30 assets under data/raw/chemistry/.

~~~powershell
python -B downloads/acquire_chemistry.py --dry-run
python -B downloads/acquire_chemistry.py --sample
python -B downloads/acquire_chemistry.py
~~~

These are PubChem identity/formula/structure snapshots, not reaction equations or toxicity labels. Source URLs, outcomes, size and hashes remain explicit. The separate [formula exporter](../EDA/notebooks/chemical_health/01_chemical_identity.ipynb) has validated outputs; the [chemical-health report](../docs/research/reports/CHEMICAL_HEALTH_FINDINGS.md) records identity coverage and the first health-evidence EDA. See the [formula research note](../docs/research/chemical_health/CHEMISTRY_FORMULA_RESEARCH.md).

## Pre-harvest research sources

The [pre-harvest acquisition script](acquire_preharvest.py) manages a separate [14-asset plan](<../research notes/acquisition/preharvest_source_plan.csv>) and [manifest](<../research notes/acquisition/preharvest_source_manifest.csv>). Sources include USGS equations, NOAA reactivity/hazard references, NIOSH references and manufacturer labels/pages. Snapshots live under `data/raw/preharvest/`; the original scientific and orange manifests are unchanged.

~~~powershell
python -B downloads/acquire_preharvest.py --dry-run
python -B downloads/acquire_preharvest.py --sample
python -B downloads/acquire_preharvest.py
~~~

Dry-run previews without network or writes. Sample covers PHREEQC, a CAMEO sheet and a sulfur label. Existing matching snapshots are reused; source markers, PDF signatures/readability, hash/size and path confinement are checked. New files are staged and validated before publication. HTTP failures remain explicit; use `--assets ASSET_ID ...` to retry affected assets only. Public manufacturer routes that require a browser user agent record it in the plan and manifest. HTTPS/system certificate verification, four workers and the shared 100 MiB limit are preserved. See the [findings report](../docs/research/reports/PREHARVEST_FINDINGS.md).

## Original scientific acquisition batch

The [downloader](acquire.py) acquires the existing research batch through public HTTPS APIs and published file exports. It uses Python's standard library for the normal API/file workflow, validates responses, records checksums and preserves matching existing downloads.

Run from the repository root:

```powershell
python downloads/acquire.py --dry-run
python downloads/acquire.py --sample
python downloads/acquire.py
```

`--dry-run` previews the selected plan without network requests or file writes. `--sample` selects the existing representative lettuce workbook and EPA formulation archive. To download selected sources or the follow-up plan:

```powershell
python downloads/acquire.py --sources DB021 DB101 DB102
python downloads/acquire.py --plan "research notes/acquisition/followup_plan.csv"
```

| Location | Contents |
|---|---|
| [Download routes](<../research notes/acquisition/downloads.csv>) | Source IDs, file names, API/export URLs and discovery links. Entries without a verified endpoint stay unresolved. |
| [Follow-up plan](<../research notes/acquisition/followup_plan.csv>) | An additional selection using `source_id,file_name,url,landing_url`. |
| [Acquisition manifest](<../research notes/acquisition/acquisition_manifest.csv>) | Outcomes, original URLs, timestamps, file paths, byte sizes, errors and SHA-256 checksums. |
| `data/raw/DBxxx/` | Downloaded databases and original source files, grouped by source ID and excluded from Git. |

Existing API routes include CIRAD Dataverse file access, Taiwan's Ministry of Agriculture fertiliser JSON export and Figshare metadata. Other sources expose downloadable CSV/XLSX/ZIP/PDF files rather than a query API; the same downloader handles those published HTTPS URLs. Discovery entries are not automatically populated with guessed endpoints. Current limitations and failed routes remain in the manifest.

The script retains the 100 MiB per-file limit, four download workers, certificate verification, response validation and protection against overwriting unmatched raw files. Running a new plan updates the local manifest. It never executes downloaded source code. Historical failed form-export attempts remain in the acquisition manifest; the documented commands use the supported API/file workflow.

The root [req.txt](../req.txt) is a historical full-environment pip freeze snapshot. The [EDA dependency list](../EDA/requirements.txt) separately includes the Access reader used for complete EDA, which was initially used from an isolated temporary installation.

## Supplemental manufacturer and study PDFs

The [supplemental source downloader](acquire_manufacturer_sources.py) reproduces the four pinned orange label/study PDFs from [their separate manifest](../data/catalogues/manufacturer_source_manifest.csv). It reuses the shared HTTPS/signature/immutable-file logic, validates SHA-256, byte count and PDF pages, and stages new downloads before publishing them under `data/raw/manufacturer_labels/`. It requires the existing `pypdf` dependency for page checks.

```powershell
python -B downloads/acquire_manufacturer_sources.py --dry-run
python -B downloads/acquire_manufacturer_sources.py --sample
python -B downloads/acquire_manufacturer_sources.py
```

The sample selects the first supplemental source. Matching existing files are reused; changed pinned versions or paths outside the allowed raw directory fail explicitly. The original scientific acquisition manifest is not merged with these supplemental documents. The original scientific-batch commands above remain separate.
