# Database downloads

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

The script retains the 100 MiB per-file limit, four download workers, certificate verification, response validation and protection against overwriting unmatched raw files. Running a new plan updates the local manifest. It never executes downloaded source code. The separate legacy `--fertilizers` form-export option requires Beautiful Soup and is documented as a previously failed route; it is not part of the default API workflow.

The root [req.txt](../req.txt) is the actual `pip freeze` snapshot of the current Python environment. The [EDA dependency list](../EDA/scripts/requirements.txt) separately includes the Access reader used for complete EDA, which was installed in an isolated temporary location and is absent from the default environment freeze.
