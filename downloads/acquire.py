"""Acquire the research file batch with Windows/system TLS trust; never execute source code.

Usage: python downloads/acquire.py --dry-run; python downloads/acquire.py --sample
The original discovery catalogues remain unchanged. Raw downloads are immutable:
an existing path is reused only when its recorded SHA-256 still matches.
"""
import argparse
import concurrent.futures
import csv
import hashlib
import http.cookiejar
import json
from pathlib import Path
import re
import ssl
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timezone

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ROOT = PROJECT_ROOT / "data"
ACQUISITION = PROJECT_ROOT / "research notes" / "acquisition"
RAW = ROOT / "raw"
LIMIT = 100 * 1024 * 1024
CONTEXT = ssl.create_default_context()  # includes the Windows certificate store
FIELDS = ["source_id", "file_name", "url", "landing_url", "status", "local_file",
          "bytes", "sha256", "content_type", "last_modified", "retrieved_at_utc", "error"]


def request(url):
    # FDA serves its public attachment URLs to urllib's standard user agent;
    # the custom research agent gets a misleading 404 for the same public file.
    return urllib.request.urlopen(url, context=CONTEXT, timeout=40)


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def item(source, name, url, landing=""):
    return {"source_id": source, "file_name": name, "url": url, "landing_url": landing}


def build_plan():
    plan = []
    for row in read_csv(ACQUISITION / "downloads.csv"):
        name = row["file_name"]
        # Display labels are not filenames; the response extension is explicitly known.
        if row["source_id"] == "DB021" and row["file_url"]:
            name = {"33980": "climate.xlsx", "33982": "management.xlsx",
                    "33981": "banana_cycle_1.xlsx"}[re.search(r"datafile/(\d+)", row["file_url"])[1]]
        elif row["source_id"] == "DB023":
            name = "peerj-14-21912-s003.xlsx"
        elif row["source_id"] == "DB054":
            name = "DILIrank2.xlsx"
        elif row["source_id"] == "DB057":
            name = {"151752": "elements_2003_2017.zip", "149818": "radionuclides_2003_2017.zip",
                    "149821": "pesticides_2003_2017.zip"}[re.search(r"media/(\d+)", row["file_url"])[1]]
        elif row["source_id"] == "DB058":
            name = "PFAS_TDS_2024.xlsx"
        elif row["source_id"] == "DB098":
            name = "CFIA_fruit_vegetables_2009_2010.csv"
        plan.append(item(row["source_id"], name, row["file_url"], row["landing_url"]))
    base = "https://www3.epa.gov/pesticides/PPISdata/"
    for name in ["product.zip", "formula.zip", "chemcas.zip", "chemname.zip", "prodsite.zip", "sitename.zip"]:
        plan.append(item("DB044", name, base + name,
                         "https://www.epa.gov/ingredients-used-pesticide-products/ppis-download-product-information-data"))
    plan += [
        item("DB044", "ppis_dictionary_2021.pdf", "https://www.epa.gov/sites/default/files/2021-01/documents/ppis-data-dictionary.pdf"),
        item("DB097", "DataDictionary2024.pdf", "https://www.fda.gov/media/195056/download"),
        item("DB040", "Annex D_DB_Processing_v5.xlsx", "https://zenodo.org/records/15363279/files/Annex%20D_DB_Processing_v5.xlsx?download=1", "https://zenodo.org/records/15363279"),
        item("DB005", "OFT3.0 export repository.xlsx", "https://zenodo.org/records/19388272/files/OFT3.0%20export%20repository.xlsx?download=1", "https://zenodo.org/records/19388272"),
        item("DB087", "FCCdb_201130_v5_Zenodo.xlsx", "https://zenodo.org/records/4296944/files/FCCdb_201130_v5_Zenodo.xlsx?download=1", "https://zenodo.org/records/4296944"),
        item("DB001", "D3.1 - Data base (UPDATED).zip", "https://zenodo.org/records/20178342/files/D3.1%20-%20Data%20base%20(UPDATED).zip?download=1", "https://zenodo.org/records/20178342"),
        item("DB004", "ATG_mixtures_upload.xlsx", "https://raw.githubusercontent.com/USEPA/CompTox-ToxCast-mixtures/main/input/ATG_mixtures_upload.xlsx", "https://github.com/USEPA/CompTox-ToxCast-mixtures"),
        item("DB004", "pfas.csv", "https://raw.githubusercontent.com/USEPA/CompTox-ToxCast-mixtures/main/input/pfas.csv", "https://github.com/USEPA/CompTox-ToxCast-mixtures"),
        item("DB004", "README.md", "https://raw.githubusercontent.com/USEPA/CompTox-ToxCast-mixtures/main/README.md"),
    ]
    for file_id, name in [(33978, "banana_cycle_2.xlsx"), (33983, "banana_cycle_3.xlsx"),
                          (33984, "cover_crop.xlsx"), (33979, "Soil_N.xlsx")]:
        plan.append(item("DB021", name, f"https://dataverse.cirad.fr/api/access/datafile/{file_id}?format=original",
                         "https://doi.org/10.18167/DVN1/XWSCXO"))
    # Match the exact query string in FDA's published hrefs. An added '=' yields 404.
    for row in plan:
        if "fda.gov/media/" in row["url"]:
            row["url"] = row["url"].replace("?attachment=", "?attachment")
            if row["file_name"] == "DataDictionary2024.pdf":
                row["url"] += "?attachment"
    # Collapse only exact source+URL duplicates; retain unresolved discovery routes.
    seen = set()
    unique = []
    for row in plan:
        key = (row["source_id"], row["url"] or row["file_name"])
        if key not in seen:
            seen.add(key)
            unique.append(row)
    return unique


def safe_name(name):
    return re.sub(r'[<>:"/\\|?*\x00-\x1f]', "_", name).rstrip(" .")


def validate(path, name):
    head = path.read_bytes()[:512]
    if not head or head.lstrip().lower().startswith((b"<!doctype html", b"<html")):
        raise ValueError("Empty response or HTML instead of the requested file")
    ext = Path(name).suffix.lower()
    if ext in {".zip", ".xlsx", ".ods"}:
        with zipfile.ZipFile(path) as archive:
            bad = archive.testzip()
            if bad:
                raise ValueError("Corrupt archive member: " + bad)
            if ext == ".xlsx" and "xl/workbook.xml" not in archive.namelist():
                raise ValueError("Not an XLSX workbook")
    if ext == ".pdf" and not head.startswith(b"%PDF"):
        raise ValueError("Not a PDF")
    if ext == ".json":
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(payload,(list,dict)) or not payload:
            raise ValueError("Not a nonempty structured JSON response")


def resolve_target(row, target_path=None):
    """Resolve an optional nested destination without escaping the raw directory."""
    target = Path(target_path) if target_path is not None else RAW / row["source_id"] / safe_name(row["file_name"])
    target = target.resolve()
    if target == RAW.resolve() or not target.is_relative_to(RAW.resolve()):
        raise ValueError("Raw acquisition destination must stay inside data/raw")
    return target


def acquire(row, previous, target_path=None):
    result = dict.fromkeys(FIELDS, "")
    result.update(row)
    result["retrieved_at_utc"] = datetime.now(timezone.utc).isoformat()
    url = row["url"]
    if not url:
        result.update(status="unresolved_route", error="Discovery entry has no verified direct URL")
        return result
    if not url.startswith("https://"):
        result.update(status="unsupported_route", error="HTTPS batch does not acquire legacy FTP")
        return result
    old = previous.get(url)
    try:
        target = resolve_target(row, target_path)
        if target.exists():
            digest = hashlib.sha256(target.read_bytes()).hexdigest()
            if not old or old["sha256"] != digest:
                raise ValueError("Existing raw file lacks a matching manifest hash; refusing overwrite")
            return old
        target.parent.mkdir(parents=True, exist_ok=True)
        partial = target.with_name(target.name + ".part")
        resolve_target(row, partial)
        with request(url) as response:
            result["content_type"] = response.headers.get("Content-Type", "")
            result["last_modified"] = response.headers.get("Last-Modified", "")
            length = int(response.headers.get("Content-Length", 0))
            if length > LIMIT:
                raise ValueError(f"File exceeds the explicit {LIMIT}-byte batch limit")
            size = 0
            digest = hashlib.sha256()
            with partial.open("wb") as output:
                while chunk := response.read(1024 * 1024):
                    size += len(chunk)
                    if size > LIMIT:
                        raise ValueError("Streaming response exceeds file size limit")
                    output.write(chunk)
                    digest.update(chunk)
        validate(partial, target.name)
        partial.rename(target)
        result.update(status="acquired", local_file=target.relative_to(ROOT.parent).as_posix(),
                      bytes=size, sha256=digest.hexdigest())
    except (urllib.error.URLError, TimeoutError, OSError, ValueError, zipfile.BadZipFile) as error:
        result.update(status="failed", error=f"{type(error).__name__}: {error}")
        if "partial" in locals() and partial.exists():
            partial.unlink()
    return result


def fertilizers(previous_rows):
    """Use WSDA's public search/export form, first on a small grade query."""
    from bs4 import BeautifulSoup
    from io import StringIO
    url = "https://fortress.wa.gov/agr/pisces/WSDASearch/FertilizerSearch"
    rows = list(previous_rows)
    for grade, filename in [("20-20-20", "fertilizers_grade_20_20_20.csv"), ("", "fertilizers_all_active.csv")]:
        target = RAW / "DB042" / filename
        existing = next((r for r in rows if r["local_file"] == target.relative_to(ROOT.parent).as_posix()), None)
        if existing and target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() == existing["sha256"]:
            continue
        opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()),
                                            urllib.request.HTTPSHandler(context=CONTEXT))
        soup = BeautifulSoup(opener.open(url, timeout=40).read(), "html.parser")
        form = {x["name"]: x.get("value", "") for x in soup.select("input[type=hidden]")}
        form.update(txtGrade=grade, btnSearch="Search for Products", ddStatus="")
        soup = BeautifulSoup(opener.open(url, urllib.parse.urlencode(form).encode(), timeout=40).read(), "html.parser")
        expected = int(soup.select_one("#lblTotal").get_text().replace(",", ""))
        form = {x["name"]: x.get("value", "") for x in soup.select("input[type=hidden]")}
        form.update(txtGrade=grade, ddStatus="", __EVENTTARGET="btnDownload", __EVENTARGUMENT="")
        response = opener.open(url, urllib.parse.urlencode(form).encode(), timeout=60)
        content = response.read(LIMIT + 1)
        if len(content) > LIMIT or b"<html" in content[:300].lower():
            raise ValueError("WSDA export is oversized or HTML")
        parsed = list(csv.reader(StringIO(content.decode("utf-8-sig"))))
        assert len(parsed) - 1 == expected, (len(parsed), expected)
        assert expected > 0 and len(parsed[0]) > 3
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            raise ValueError("Refusing overwrite of unmatched fertilizer raw export")
        target.write_bytes(content)
        row = dict.fromkeys(FIELDS, "")
        row.update(source_id="DB042", file_name=filename, url=url, landing_url=url, status="acquired",
                   local_file=target.relative_to(ROOT.parent).as_posix(), bytes=len(content),
                   sha256=hashlib.sha256(content).hexdigest(), content_type=response.headers.get("Content-Type", ""),
                   retrieved_at_utc=datetime.now(timezone.utc).isoformat(),
                   error=f"Public form CSV export; active-products filter; grade={grade or 'ALL'}; verified rows={expected}")
        rows.append(row)
        write_csv(ACQUISITION / "acquisition_manifest.csv", rows, FIELDS)
        print("DB042", filename, expected, "verified product records", flush=True)
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sample", action="store_true")
    parser.add_argument("--sources", nargs="+")
    parser.add_argument("--fertilizers", action="store_true")
    parser.add_argument("--plan",type=Path,help="Additional CSV plan using source_id,file_name,url,landing_url")
    parser.add_argument("--dry-run",action="store_true",help="Preview the selected API/file plan without network requests or writes")
    args = parser.parse_args()
    if args.dry_run and args.fertilizers:
        parser.error("--dry-run previews API/file plans; --fertilizers is a separate form-export workflow")
    plan = read_csv(args.plan) if args.plan else build_plan()
    manifest_path = ACQUISITION / "acquisition_manifest.csv"
    previous_rows = read_csv(manifest_path) if manifest_path.exists() else []
    if args.fertilizers:
        try:
            fertilizers(previous_rows)
        except (urllib.error.URLError, OSError, ValueError, AssertionError) as error:
            failure = dict.fromkeys(FIELDS, "")
            failure.update(source_id="DB042", file_name="fertilizers_all_active.csv",
                           url="https://fortress.wa.gov/agr/pisces/WSDASearch/FertilizerSearch",
                           status="failed", retrieved_at_utc=datetime.now(timezone.utc).isoformat(),
                           error=f"Public CSV-export form: {type(error).__name__}: {error}")
            rows = read_csv(manifest_path) if manifest_path.exists() else []
            rows = [r for r in rows if not (r["source_id"] == "DB042" and r["status"] == "failed")]
            write_csv(manifest_path, rows + [failure], FIELDS)
            print(failure["error"])
            raise SystemExit(1)
        return
    previous = {row["url"]: row for row in previous_rows if row["status"] == "acquired"}
    if args.sample:
        plan = [r for r in plan if (r["source_id"], r["file_name"]) in {
            ("DB079", "Raw data Dosing Experiment.xlsx"), ("DB044", "formula.zip")}]
    elif args.sources:
        plan = [r for r in plan if r["source_id"] in args.sources]
    if args.dry_run:
        print(json.dumps({"entries":len(plan),"raw_directory":str(RAW),
                          "manifest":str(manifest_path),"plan":plan},indent=2))
        return
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(acquire, row, previous) for row in plan]
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            results.append(result)
            print(result["source_id"], result["file_name"], result["status"], result["bytes"],
                  result["error"][:150], flush=True)
    # Retain separate form-export attempts and earlier routes outside this invocation.
    seen = {(r["source_id"], r["url"] or r["file_name"]) for r in results}
    results += [r for r in previous_rows if (r["source_id"], r["url"] or r["file_name"]) not in seen]
    write_csv(manifest_path, sorted(results, key=lambda r: (r["source_id"], r["file_name"])), FIELDS)
    print(json.dumps({"attempted_entries": len(plan), "acquired": sum(r["status"] == "acquired" for r in results)}))


if __name__ == "__main__":
    main()
