# Source acquisition

Repository status reviewed: 6 December 2026. Source snapshots retain their recorded acquisition dates.

Current sources support the [Product A/B workflow](../docs/specifications/T1_FOOD_ASSESSMENT.md): composition, chemical/substance health, documented interactions and growing-crop/food effects. Acquisition batches retain separate plans/manifests and original bytes under ignored `data/raw/`. Discovery, acquisition and applicable evidence remain different statuses.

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

## Malathion/malaoxon chemical-health case

The [case plan](<../research notes/acquisition/chemical_health_case_plan.csv>) and [manifest](<../research notes/acquisition/chemical_health_case_manifest.csv>) define a separate bounded batch: twelve required article/data/identity assets and two optional assessment PDFs. The core assets include the original 2021 AChE supplement, deposited PubChem records, exact CID/SID crosswalks, a 2025 mechanistic paper and the 2026 EFSA assessment.

~~~powershell
python -B downloads/acquire_health_case.py --core --dry-run
python -B downloads/acquire_health_case.py --core
~~~

Use --sources SOURCE_ID ... to select assets. Without --core the command also attempts the optional APVMA/EPA PDFs; their last attempts timed out/returned HTTP 403. These failures remain visible and are not required to run the case. Existing matching raw snapshots are reused after hash/size and content-identity checks. New downloads are validated in staging before publication; originals are never overwritten, and per-source failures do not discard other results. TLS verification and the existing size limit remain enabled. No downloaded code is executed.

Then run the [case notebook](../EDA/notebooks/chemical_health/03_malathion_malaoxon.ipynb) or the commands in its [findings report](../docs/research/reports/MALATHION_MALAOXON_FINDINGS.md). Source views and mirrors are not independent studies.

## Retail gardening inputs and fresh fruit

The [retail downloader](acquire_retail_catalogue.py) processes only the explicit [twelve-asset plan](<../research notes/acquisition/retail_source_plan.csv>), with a separate [manifest](<../research notes/acquisition/retail_source_manifest.csv>) and `data/raw/retail_catalogue/` root. It reuses immutable staging, HTTPS validation and size limits. Requests are serial, failures remain visible, and the same notebook adapter checks product identity/schema before publication. Two numeric-route probes remain explicitly distinct from usable product records. It downloads no product images and does not run vendor code or configure a paid service.

~~~powershell
python -B downloads/acquire_retail_catalogue.py --dry-run
python -B downloads/acquire_retail_catalogue.py --sample
python -B downloads/acquire_retail_catalogue.py
python -B EDA/scripts/notebook_support.py retail_catalogue --rebuild
~~~

The sample is one input, its manufacturer and one fruit. Rebuilds also need the existing malathion PubChem synonym snapshot from the chemistry manifest and the curated malathion evidence CSV; the [retail findings](../docs/research/reports/RETAIL_CATALOGUE_FINDINGS.md) document those prerequisites. Matching source files are reused; schema drift or unmatched bytes fail without overwriting originals. The vendor page is a reviewed source lead, not a verified ingredient API integration.

## Product chemistry and growing-crop evidence

[acquire_product_chemistry.py](acquire_product_chemistry.py) processes the separate finite [plan](<../research notes/acquisition/product_chemistry_source_plan.csv>) and [manifest](<../research notes/acquisition/product_chemistry_source_manifest.csv>) under `data/raw/product_chemistry/`. It uses the existing immutable staging, source markers, PDF parsing, HTTPS and size limits. Three assets were acquired: Health Canada's chemical-fate assessment, the original navel-orange article and a banana publisher abstract. The original ISHS banana route timed out; a separate alternate public publisher route succeeded. Both outcomes remain visible for the same DOI; an alternate route is not another study.

~~~powershell
python -B downloads/acquire_product_chemistry.py --dry-run
python -B downloads/acquire_product_chemistry.py --assets HC_MALATHION_FATE STUDY_NAVEL_2016 STUDY_BANANA_1998_ABSTRACT
python -B EDA/scripts/notebook_support.py product_chemistry --rebuild
~~~

Without `--assets`, all four routes are attempted, including the known failed one. New analysis also uses the existing retail/pre-harvest snapshots and curated declarations; sources are not copied into a second raw inventory. See [findings and limits](../docs/research/reports/PRODUCT_CHEMISTRY_FINDINGS.md).

## Expanded FairPrice farming-product collection

[acquire_retail_collection.py](acquire_retail_collection.py) acquires the finite [plan](<../research notes/acquisition/retail_collection_plan.csv>) into a separate immutable `data/raw/retail_collection/` root and [manifest](<../research notes/acquisition/retail_collection_manifest.csv>). Its category enumerator follows the website's observed public API request shape and reconciles count/page/SKU identities. It never treats repeated HTML page-one data as later pages. HTML, JSON-bearing `.dat` snapshots and original label-image `.dat` assets are source bytes, never executable code. All 223 current-category product pages and three historical details were acquired, along with manufacturer, identity and discovery evidence. Fifteen selected manufacturer gallery images supplement manual label review. Failed optional routes stay visible; no access-control bypass or vendor actor execution is used.

~~~powershell
python -B downloads/acquire_retail_collection.py --dry-run
python -B downloads/acquire_retail_collection.py
python -B EDA/scripts/notebook_support.py retail_collection --rebuild --sample
python -B EDA/scripts/notebook_support.py retail_collection --rebuild
~~~

This reproduces the dated snapshot, reusing matching files; it does not silently overwrite them with live versions. Use `--assets ASSET_ID ...` for selected routes. The manifest includes three failed discovery routes; running the full plan also reattempts those. Initial collection used a three-worker batch with one manifest writer; the default replay is serial. The [findings](../docs/research/reports/RETAIL_COLLECTION_FINDINGS.md) distinguish complete named-category enumeration, partial ingredient disclosure, unverified paid NTUC service coverage and Cold Storage/Giant research gaps. The earlier PubChem malathion synonym asset is an additional notebook prerequisite.

## Reaction, health and growing-food sources

[acquire_reaction_health.py](acquire_reaction_health.py) uses its own finite [plan](<../research notes/acquisition/reaction_health_source_plan.csv>), [manifest](<../research notes/acquisition/reaction_health_source_manifest.csv>) and immutable `data/raw/reaction_health/` root. Thirty routes reconcile to 21 acquired assets and nine unresolved routes. Public abstracts, full-text articles, assessment documents, discovery metadata and failed alternatives remain distinct. Three download workers use one manifest writer. Matching snapshots are reused; signature, expected identity markers, size and hash checks remain enforced. Discovery metadata does not establish scientific results.

~~~powershell
python -B downloads/acquire_reaction_health.py --dry-run
python -B downloads/acquire_reaction_health.py --sample
python -B EDA/scripts/notebook_support.py reaction_health --rebuild --sample
python -B EDA/scripts/notebook_support.py reaction_health --rebuild
~~~

The current three-source sample uses the verified public PMC alternative to a blocked publisher PDF. Full acquisition also retries the nine failed routes; select `--assets` for affected sources. The [review findings](../docs/research/reports/REACTION_HEALTH_FOOD_FINDINGS.md) document source alternatives, identity issues, quantitative limits and the reused malathion prerequisites. No access-control bypass or standalone chart download/generation is used.

## Integrated product/fruit/health sources

[acquire_product_chain.py](acquire_product_chain.py) uses a separate finite [27-route plan](<../research notes/acquisition/product_chain_source_plan.csv>), [manifest](<../research notes/acquisition/product_chain_source_manifest.csv>) and immutable `data/raw/product_chain/` root. Twenty-one assets were acquired; six routes remain HTTP403. The follow-up added eight acquired assets through ten new routes, without retrying the original failures. Three workers share one manifest writer and reuse the existing signature/marker/size/hash checks. Database owner pages document capabilities; they do not count as downloaded database records. Original DB005 and earlier label/study files are reused in place.

~~~powershell
python -B downloads/acquire_product_chain.py --dry-run
python -B downloads/acquire_product_chain.py --assets CHAIN_CHITOSAN_EFSA2025 CHAIN_SALICYLIC_ID CHAIN_EMIT_ID
python -B EDA/scripts/notebook_support.py product_chain --rebuild --sample
python -B EDA/scripts/notebook_support.py product_chain --rebuild
~~~

Running without `--assets` also retries known failures. The FAO 2004 PDF was reviewed through web-extracted primary text after native downloads failed; its manual residue records retain that limitation and are never marked as locally hash-verified. [Source distinctions and findings](../docs/research/reports/PRODUCT_FRUIT_HEALTH_CHAIN_FINDINGS.md).

Follow-up primary articles/assessments and author abstracts retain separate review depths. Select new source IDs such as `CHAIN_IM_HUMAN_2009`, `CHAIN_IM_TOMATO_2024` and `CHAIN_COS_STRAWBERRY_2018` with `--assets`. The salicylic-acid publisher HTML and official public PDF alternatives both failed403; they represent one study, not two experiments. See the [follow-up review inventory](<../research notes/catalogues/product_chain_followup_review.csv>).

## Joinable machine-readable datasets

[acquire_linked_databases.py](acquire_linked_databases.py) uses its own [18-asset plan](<../research notes/acquisition/linked_database_source_plan.csv>) and [checkpointed manifest](<../research notes/acquisition/linked_database_source_manifest.csv>). All eighteen assets are acquired. Sources include actual CPDat composition, ToxRefDB 3.0, five ToxValDB 9.7.0 source workbooks, USDA PDP 2024/2025 and Rhea/ChEBI files. Matching immutable bytes are reused, gzip/ZIP integrity and owner byte counts are checked, and interrupted completed files require explicit verified recovery. `--assets` selects affected units; `--dry-run` makes no network requests or raw writes.

Run `python -B downloads/acquire_linked_databases.py`, then `python -B EDA/scripts/notebook_support.py linked_databases --rebuild`. The notebook requires current full `product_chain` exports. It writes linked CSVs and SQLite, with no standalone charts. [Dataset grains, applicability and SQL examples](../docs/research/reports/LINKED_DATASET_FINDINGS.md).
