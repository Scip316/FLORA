# FLORA: past changes and agreements

Archive maintained: 11 December 2026. Current requirements are in the [T1 specification](specifications/T1_FOOD_ASSESSMENT.md); current status is in [TODO](TODO.md). Dates below describe the recorded changes, not new experiments or fresh validation of every historical result.

## Scope and delivery agreements

- Earlier orange/ordinary-washing demonstrations were retained as source-reproduction examples. On 1 December the active agricultural scope was aligned to planting through harvest inclusive; washing, peeling, storage, transport, preparation and consumption behaviour are outside scenario inputs. Source-study route and dose still matter for interpreting health evidence. No source observations were relabelled as preharvest measurements.
- The 6 December Product A/B contract follows disclosed ingredients, human-health evidence, documented interactions and supported crop/fruit and human consequences together. Crop/human integration is part of the current research target. Missing compositions, chemical conditions and exposure links remain unknown; a formula match, plant effect or biological mixture result does not establish human harm or an exact commercial-product reaction.
- Product substitution requires comparable effectiveness and applicable health evidence. T2 planning and the web application follow supported T1 outputs. These delivery boundaries remain in the current specification.

## Retained reproduction references

The older `T1_Pipeline/assess.py`/Excel demonstration and four source-labelled orange scenarios implement a broader historical retrieval workflow. Its [consolidated-data contract](research/notes/T1_DATA_CONTRACT.md) records the schema, reporting states, original associations and consumer constraints. It is a reproduction reference, not the current Product A/B usage guide.

The full former root `req.txt` is archived as [requirements_snapshot.txt](legacy/requirements_snapshot.txt). It is an environment snapshot; current installation uses [EDA/requirements.txt](../EDA/requirements.txt).

Scientific studies, hypotheses, source access attempts and measurement dates remain in their owning reports, manifests and curated records. Older studies remain usable evidence under their original conditions; moving operational history here does not remove scientific provenance.

## 7 December: shared data layout

Generated data moved from `EDA/tables/<purpose>/` into `data/derived/Shared/<purpose>/` or `data/derived/T1/<purpose>/`. `data/processed/t1/` became `data/derived/T1/evidence/`; retrieval runs moved to `data/derived/T1/runs/`. Download implementations moved under `downloads/sources/`, with `downloads/download.py BATCH` as the entry point. Source-specific plans/manifests and immutable raw locations were preserved.

The recorded validation for that change covered 539 raw files, 173 offline tests and full/sample consumer checks. Those figures describe that pass, not a current suite total. The original verification receipt is `EDA/metadata/repository_structure_validation_2026-12-07.json`.

## 8 December: product/component/reaction database

The extension acquired 24 additional assets, added external product-register, soil, annotation and predicted-transformation records, and copied existing linked evidence into a separate SQLite database. The 56-test pass and CSV/database validation were recorded at that time. Adding the notebook registration changed shared loader fingerprints; affected reaction/product-chain exports were refreshed, with 44 existing full scientific CSVs unchanged. Jupyter startup failed because the interpreter lacked `wcwidth`; builds used tagged notebook definitions directly without changing dependencies.

The scientific source coverage and applicability limits remain in the [dataset report](research/reports/PRODUCT_REACTION_DATABASE_FINDINGS.md). The former flat CSV locations were under `data/derived/T1/product_reaction_database/<table>.csv`.

## 11 December: category cleanup and download navigation

The 29 extension CSVs are grouped into products, chemistry, reactions, health, soil and provenance. The SQLite location and table names remain stable. [Relocation records](<../research notes/acquisition/file_relocations_2026-12-11.csv>) preserve previous paths, destination paths and hashes. Raw downloads, authored scientific inputs and existing notebook groupings are retained.

No `.bat` downloader existed in the inspected checkout. `downloads/download_all.bat` was added around the existing 12-batch downloader. It refreshes the consolidated CSV/Excel inventory after a real run, including partial failures; `--dry-run` previews without downloads or inventory writes. The [dataset index](<../research notes/catalogues/dataset_downloads.csv>) now reconciles source plans and manifests instead of treating old discovery-time access descriptions as current acquisition status.

Current guides omit the earlier operational walkthroughs and use the present paths. Raw/generated datasets and database/columnar files are excluded by the root `.gitignore`; versioned manifests, authored curated inputs, inventory CSVs/Excel and blank templates retain their repository roles.

Acceptance for this change passed 189 tests, 609 local Markdown links, all 29 CSV/SQLite comparisons and full/sample selector checks. All 563 acquired raw originals match their manifest SHA-256 values. Twenty-eight relocated scientific CSVs and the archived requirements file retain their bytes; the one build-input provenance CSV was regenerated for the changed exporter source. The native `.bat --dry-run` covered all 12 batches from another working directory without acquisition or index writes. Receipts are in `EDA/metadata/repository_organisation_validation_2026-12-11.json` and `organisation_raw_preservation_2026-12-11.json`.
