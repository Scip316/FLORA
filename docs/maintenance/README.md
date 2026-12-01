# Repository cleanup record

Cleanup date: 1 December 2026.

[Markdown review inventory](markdown_review_2026-12-01.csv) accounts for every original Markdown file, its cleanup location, before/after hashes and action. These hashes describe the cleanup snapshot; subsequent research and documentation changes can differ. It includes the downloaded DB004 source README, reviewed and preserved byte-for-byte.

## Organisation

Current requirements stay in docs/specifications/ and the main project/work guides. Active chemical-to-health research is under docs/research/chemical_health/. Current supporting reports stay in docs/research/reports/. Dated analyses, earlier plans and the orange case are under docs/archive/ with report, note, log and plan subfolders.

Folder purpose notes were consolidated into README files. The duplicate research-notes purpose note was removed. Old scope/status boilerplate, obsolete EDA deferrals and superseded acquisition claims were reconciled. Historical scientific findings and their source dates remain available.

Runtime entry points and data paths are preserved. The report-navigation string in EDA/scripts/finish_eda.py now points to the archived report.

## Staging recovery and preservation

The complete chemistry exporter and two research CSVs were recovered from staging after syntax, row/ID and source-reference checks. The truncated exporter duplicate was removed only after a byte-prefix comparison. The empty chemistry note was replaced with an evidence-based status note. Formula exports had not been run at cleanup time; they were subsequently validated in the [chemical-health pass](../research/reports/CHEMICAL_HEALTH_EDA_2026-12-01.md).

Raw scientific files, templates, existing test source files and curated scientific records are preserved. The .gitignore keeps raw/generated data, Python environments and caches, local credentials, coverage output, staging files, editor swap files and Office/LibreOffice locks out of Git while allowing scripts, manifests, catalogues and templates. The root and data READMEs document this versioning boundary; the chemical-to-health focus and pre-harvest integration boundary are unchanged.

The cleanup does not claim completion of chemical-to-health EDA, a trained model or product-to-crop integration.

## Verification

- All 50 original Markdown files accounted for; 52 Markdown files after consolidation and new navigation, including the preserved source README.
- 483 local Markdown file/anchor links checked, with no missing targets.
- 30 existing offline tests passed; 17 Python files parsed successfully.
- 40 ignore-rule checks passed, including versionable source/manifests/templates. No tracked files match the ignore rules.
- 100 acquired-file hash checks passed across the four separate manifests.
- All three recovered files match their staged backup bytes; no empty Markdown files remain.
- Git diff whitespace checks passed. Existing scientific values and executable assessment behaviour were preserved.

Formula-export execution and chemical-to-health model validation were outside this cleanup. Subsequent formula validation and the first health-evidence coverage EDA are recorded in the linked research report; model validation remains pending.
