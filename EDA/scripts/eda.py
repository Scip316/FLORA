"""Reproduce the first public-data EDA without modifying any source download.

Run: python EDA/scripts/eda.py
Outputs contain descriptive statistics and identity-link candidates, not risk predictions.
"""
import csv
import argparse
import hashlib
import io
import itertools
import json
from pathlib import Path
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from datetime import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import openpyxl
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
ROOT = PROJECT_ROOT / "data"
ACQUISITION = PROJECT_ROOT / "research notes" / "acquisition"
OUT = PROJECT_ROOT / "EDA"
METADATA = OUT / "metadata"
TABLES = OUT / "tables"
FIGURES = OUT / "figures"
WORKBOOKS = OUT / "workbooks"
METRICS = {}


def table_path(name):
    """Resolve each existing EDA table to its responsibility folder."""
    stem = Path(name).stem
    quality = {"epa_chemname_malformed_lines","epa_chemcas_malformed_lines",
               "epa_product_composition_checks","taiwan_fertilizer_repeated_component_keys",
               "uk_2025_unparsed_result_text","uk_2025_unassigned_result_text",
               "uk_2025_sample_count_reconciliation"}
    identity = {"epa_pc_cas_crosswalk","epa_crop_site_candidates",
                "chemical_identity_bridge_candidates","dissipation_active_ingredient_identity_links"}
    if stem in quality:
        category = "quality"
    elif stem in identity:
        category = "identity"
    elif stem in {"file_coverage","table_inventory","column_profiles","eda_file_completion","eda_table_completion","eda_analysis_errors","eda_reference_documents","eda_artifact_index"}:
        category = "profiles"
    elif stem.startswith(("epa_active_","epa_ingredient_","taiwan_fertilizer_")):
        category = "products"
    elif stem.startswith(("california_","canada_","fda_","uk_","tds_","pfas_","patulin_","prepared_food_metals_")):
        category = "residues"
    elif stem.startswith("processing_"):
        category = "processing"
    elif stem.startswith(("banana_","lettuce_","crop_source_")):
        category = "crops"
    elif stem.startswith(("adme_","ice_","oft_","exposome_","drug_reference_")):
        category = "health"
    elif stem.startswith("panoramix_"):
        category = "mixtures"
    elif stem.startswith(("pesticide_dissipation_","dissipation_plant_")):
        category = "persistence"
    elif stem.startswith(("food_composition_","phytate_","cofid_","wafct_","flavonoid_")):
        category = "composition"
    elif stem.startswith(("food_contact_","epa_site_")):
        category = "products"
    else:
        raise ValueError("Assign an EDA table category before writing: "+name)
    return TABLES/category/(stem+".csv")


def save(frame, name):
    path = table_path(name)
    path.parent.mkdir(parents=True,exist_ok=True)
    frame.to_csv(path, index=False, encoding="utf-8-sig")


def xlsx(source, name, sheet=0, header=0):
    return pd.read_excel(ROOT / "raw" / source / name, sheet_name=sheet, header=header)


def zip_table(source, archive, member, **kwargs):
    with zipfile.ZipFile(ROOT / "raw" / source / archive) as z:
        return pd.read_csv(io.BytesIO(z.read(member)), **kwargs)


def cas_normalize(value):
    text = str(value).strip()
    if not re.fullmatch(r"\d{2,7}-\d{2}-\d", text):
        return None
    digits = text.replace("-", "")
    if sum(int(n) * i for i, n in enumerate(reversed(digits[:-1]), 1)) % 10 != int(digits[-1]):
        return None
    return text


def scalar(value):
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, (datetime, pd.Timestamp)):
        return value.isoformat()
    raise TypeError(type(value).__name__)


def count_table(series, name):
    result = series.value_counts(dropna=False).rename_axis("value").reset_index(name="records")
    save(result, name)
    return result


def ods_tables(path):
    """Read occupied ODS cells using the file's own XML; keep continuation blanks.

    Styled repetitions of empty trailing columns/rows are not observations. Source
    row positions are retained. Merged cells are not filled into invented records.
    """
    table_ns = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
    text_ns = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
    office_ns = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("content.xml"))
    for table in root.iter(table_ns+"table"):
        rows = []
        position = 0
        for row in table.iter(table_ns+"table-row"):
            parts = []
            width = 0
            occupied_width = 0
            for cell in row:
                if cell.tag not in {table_ns+"table-cell",table_ns+"covered-table-cell"}:
                    continue
                repeat = int(cell.get(table_ns+"number-columns-repeated","1"))
                value = "\n".join("".join(p.itertext()) for p in cell.iter(text_ns+"p"))
                if cell.get(office_ns+"value-type") == "float":
                    value = float(cell.attrib[office_ns+"value"])
                parts.append((value,repeat))
                width += repeat
                if str(value).strip():
                    occupied_width = width
            repetitions = int(row.get(table_ns+"number-rows-repeated","1"))
            if occupied_width:
                if occupied_width > 512 or repetitions > 10000:
                    raise ValueError("Unexpected occupied ODS repetition; inspect before expanding")
                values = []
                for value,repeat in parts:
                    values.extend([value]*min(repeat,occupied_width-len(values)))
                    if len(values) == occupied_width:
                        break
                for offset in range(repetitions):
                    rows.append((position+offset+1,values))
            position += repetitions
        yield table.get(table_ns+"name"),rows


def profile_batch(manifest):
    """Scan every readable sheet/table. Presentation sheets are not observations.

    The first occupied row supplies *candidate* headers for structural profiling.
    Subject-specific analysis below uses explicit validated headers and row filters.
    """
    def prior(name):
        path = table_path(name)
        return pd.read_csv(path,keep_default_na=False).to_dict("records") if path.exists() else []
    tables, columns, files = prior("table_inventory"), prior("column_profiles"), prior("file_coverage")
    finished = {(r["source_id"],r["file"]): r for r in files}

    def profile_rows(rows, source, filename, table, encoding="", notes=""):
        nonempty = 0
        header = None
        occupied = Counter()
        numeric = Counter()
        bounds = {}
        for row in rows:
            if not any(v is not None and str(v).strip() for v in row):
                continue
            nonempty += 1
            if header is None:
                header = [str(v).strip() if v is not None else "" for v in row]
                continue
            for i, v in enumerate(row):
                if v is None or not str(v).strip():
                    continue
                occupied[i] += 1
                if isinstance(v, (float, int)) and not isinstance(v, bool) and np.isfinite(v):
                    numeric[i] += 1
                    lo, hi = bounds.get(i, (v, v))
                    bounds[i] = (min(lo, v), max(hi, v))
        body = max(nonempty - 1, 0)
        width = max([len(header or [])] + [i + 1 for i in occupied])
        tables.append(dict(source_id=source, file=filename, table=table,
                           nonempty_rows_including_candidate_header=nonempty,
                           columns_scanned=width, encoding=encoding, notes=notes))
        for i in range(width):
            if not occupied[i] and (not header or i >= len(header) or not header[i]):
                continue
            columns.append(dict(source_id=source, file=filename, table=table, column_position=i+1,
                                candidate_header=header[i] if header and i < len(header) else "",
                                body_rows=body, nonblank=occupied[i], blank=body-occupied[i],
                                numeric_cells=numeric[i], numeric_min=bounds.get(i, (None, None))[0],
                                numeric_max=bounds.get(i, (None, None))[1]))

    def workbook(stream, source, filename):
        wb = openpyxl.load_workbook(stream, read_only=True, data_only=True)
        try:
            for sheet in wb:
                # A styled ReadMe extends to column XFC; its occupied cells are in A:B.
                limit = sheet.max_column
                note = "Candidate headers; notes, metadata, repeated headers and footers may be present"
                if source == "DB040" and sheet.title == "ReadMe":
                    limit = 2
                    note += "; ReadMe formatted empty columns excluded (scan A:B)"
                profile_rows(sheet.iter_rows(max_col=limit, values_only=True), source, filename,
                             sheet.title, notes=note)
        finally:
            wb.close()

    def text_table(content, source, filename, table):
        try:
            content = content.decode("utf-8-sig")
            encoding = "utf-8-sig"
        except UnicodeDecodeError:
            try:
                content = content.decode("cp1252")
                encoding = "cp1252 (strict UTF-8 decode failed)"
            except UnicodeDecodeError:
                if source != "DB086":
                    raise
                content = content.decode("latin-1")
                encoding = "latin-1 byte-preserving scan; undefined CP1252 bytes in FCCmigex export"
        first = content.splitlines()[0] if content else ""
        if source == "DB044":
            profile_rows(((line,) for line in content.splitlines()), source, filename, table,
                         encoding, "Fixed-width records; first line is data, not a header. See PPIS adapter.")
        else:
            delimiter = "\t" if "\t" in first else ";" if first.count(";") > first.count(",") else ","
            profile_rows(csv.reader(io.StringIO(content), delimiter=delimiter), source, filename,
                         table, encoding, "Candidate header only; source-specific units and detection flags retained")

    for record in manifest:
        if record["status"] != "acquired":
            continue
        path = ROOT.parent / record["local_file"]
        assert hashlib.sha256(path.read_bytes()).hexdigest() == record["sha256"], path
        source = record["source_id"]
        name = path.name
        if (source,name) in finished:
            assert finished[(source,name)]["sha256"] == record["sha256"]
            continue
        ext = path.suffix.lower()
        outcome = "profiled"
        if ext == ".xlsx":
            workbook(path, source, name)
        elif ext == ".ods":
            for title,rows in ods_tables(path):
                profile_rows((r for _,r in rows),source,name,title,notes=
                             "ODS XML occupied cells; continuation blanks retained; empty trailing repetitions omitted")
        elif ext == ".json":
            payload = json.loads(path.read_text(encoding="utf-8-sig"))
            if isinstance(payload,list) and all(isinstance(r,dict) for r in payload):
                keys = list(dict.fromkeys(k for r in payload for k in r))
                profile_rows(itertools.chain([keys],([r.get(k) for k in keys] for r in payload)),
                             source,name,"JSON records",encoding="utf-8-sig",
                             notes="Original JSON object fields; source keys retained")
            elif isinstance(payload,dict):
                outcome = "reference_metadata; not a tabular dataset"
            else:
                raise ValueError("Unsupported JSON structure: "+str(path))
        elif ext == ".zip":
            with zipfile.ZipFile(path) as archive:
                for member in archive.namelist():
                    if member.lower().endswith(".xlsx"):
                        workbook(io.BytesIO(archive.read(member)), source, name + "::" + member)
                    elif member.lower().endswith((".txt", ".csv")):
                        text_table(archive.read(member), source, name, member)
                    else:
                        raise ValueError("Unprofiled archive member: " + member)
        elif ext in {".csv", ".txt"}:
            text_table(path.read_bytes(), source, name, name)
        elif ext in {".pdf", ".md"}:
            outcome = "reference_document; not a tabular dataset"
        elif ext == ".accdb":
            outcome = "acquired; working Access reader not established; table EDA not performed"
        else:
            raise ValueError("Unclassified file: " + str(path))
        files.append(dict(source_id=source, file=name, bytes=path.stat().st_size,
                          sha256=record["sha256"],status=outcome))
        # Checkpoint at file boundaries, so a later parsing issue does not repeat completed scans.
        save(pd.DataFrame(files), "file_coverage")
        save(pd.DataFrame(tables), "table_inventory")
        save(pd.DataFrame(columns), "column_profiles")
        print("Profiled", source, name, flush=True)
    save(pd.DataFrame(files), "file_coverage")
    save(pd.DataFrame(tables), "table_inventory")
    save(pd.DataFrame(columns), "column_profiles")
    METRICS["batch"] = dict(files=len(files), sources=len({r["source_id"] for r in files}),
                            bytes=sum(r["bytes"] for r in files), tables=len(tables),
                            route_status_counts=Counter(r["status"] for r in manifest),
                            unsupported=[r for r in files if "table EDA not performed" in r["status"]])


def fixed_lines(archive, length, variable_tail=False, quarantine=False):
    with zipfile.ZipFile(ROOT / "raw" / "DB044" / archive) as z:
        lines = z.read(z.namelist()[0]).decode("cp1252").splitlines()
    if archive == "chemcas.zip":
        lines = [s.rstrip() for s in lines]
    valid = [len(line) >= length if variable_tail else len(line) == length for line in lines]
    if quarantine:
        rejected = [dict(physical_line=i+1, line_length=len(s), raw_line=s)
                    for i,(s,good) in enumerate(zip(lines,valid)) if not good]
        save(pd.DataFrame(rejected,columns=["physical_line","line_length","raw_line"]),
             "epa_"+archive.removesuffix(".zip")+"_malformed_lines")
        METRICS.setdefault("ppis_quality",{})[archive+"_quarantined_lines"] = len(rejected)
        return [line for line,good in zip(lines,valid) if good]
    assert all(valid), archive
    return lines


def products_and_health():
    # Zero-based slices below match EPA's January 2021 PPIS dictionary exactly.
    products = pd.DataFrame([dict(registration_id=s[:11], product_name=s[32:102].strip(),
                                  cancel_date=s[22:30], signal_word_code=s[13],
                                  restricted_use_flag=s[102]) for s in fixed_lines("product.zip", 106)])
    assert products.registration_id.is_unique
    def percent(raw):
        if re.fullmatch(r"\d{7}",raw):
            return int(raw)/10000  # dictionary: seven positions, four decimal places
        if re.fullmatch(r"\d*\.\d+",raw):
            # The fixed-width dictionary specifies four implied decimal places.
            # Literal decimal exceptions include values >100: preserve raw text and
            # withhold the percentage until the product label resolves its meaning.
            return np.nan
        raise ValueError("Unrecognised PPIS percentage encoding: " + repr(raw))
    formulas = pd.DataFrame([dict(registration_id=s[:11], pc_code=s[11:17],pc_pct_raw=s[17:24],
                                  active_ingredient_percent=percent(s[17:24]))
                              for s in fixed_lines("formula.zip", 24)])
    names = pd.DataFrame([dict(pc_code=s[:6], name=s[26:296].strip(), preferred=s[296])
                         for s in fixed_lines("chemname.zip", 297, quarantine=True)])
    preferred = names[names.preferred == "Y"]
    # Preserve nonunique name mappings; display distinct alternatives explicitly.
    preferred = preferred.groupby("pc_code").name.agg(lambda s: " | ".join(sorted(set(s)))).reset_index()
    cas = pd.DataFrame([dict(pc_code=s[:6], cas_raw=s[6:16]) for s in fixed_lines("chemcas.zip", 16, quarantine=True)])
    cas["casrn"] = cas.cas_raw.map(lambda s: (s[:-3].lstrip("0") or "0") + "-" + s[-3:-1] + "-" + s[-1])
    cas["validated_casrn"] = cas.casrn.map(cas_normalize)
    active = products[products.cancel_date == "00000000"]
    linked = formulas.merge(active, on="registration_id", how="inner", validate="many_to_one")
    linked = linked.merge(preferred, on="pc_code", how="left", validate="many_to_one")
    save(active, "epa_active_product_catalogue")
    save(linked, "epa_active_product_ingredients")
    save(cas, "epa_pc_cas_crosswalk")
    ingredient_counts = linked.groupby("registration_id").pc_code.nunique()
    percent_totals = linked.groupby("registration_id").active_ingredient_percent.sum(min_count=1)
    unknown_percent = linked.groupby("registration_id").active_ingredient_percent.agg(lambda s:int(s.isna().sum()))
    composition_checks = pd.DataFrame({"parsed_percent_sum":percent_totals,"unresolved_percent_rows":unknown_percent})
    composition_checks["sum_over_100"] = composition_checks.parsed_percent_sum > 100.0001
    save(composition_checks.reset_index(),"epa_product_composition_checks")
    ingredient_summary = linked.groupby(["pc_code", "name"], dropna=False).agg(
        product_records=("registration_id", "nunique"),
        minimum_percent=("active_ingredient_percent", "min"),
        median_percent=("active_ingredient_percent", "median"),
        parsed_percent_records=("active_ingredient_percent", "count"),
        maximum_percent=("active_ingredient_percent", "max")).reset_index().sort_values("product_records", ascending=False)
    save(ingredient_summary, "epa_ingredient_summary")
    # These are ALL PPIS use sectors (including disinfectants), not a produce-only catalogue.
    sites = fixed_lines("sitename.zip", 9, variable_tail=True)
    site_terms = [dict(site_code=s[:9], site_name=s[9:].strip()) for s in sites
                  if re.search(r"BANANA|APPLE|TOMATO|LETTUCE|CUCUMBER", s[9:])]
    save(pd.DataFrame(site_terms), "epa_crop_site_candidates")
    # CAS is an identity bridge, not proof that a specific product causes a food residue.
    refs = xlsx("DB005", "OFT3.0 export repository.xlsx", "REF_SUB")
    refs["validated_casrn"] = refs["Inventory.CASNumber"].map(cas_normalize)
    adme = xlsx("DB028", "ADME_Parameters.xlsx", "Data")
    adme["validated_casrn"] = adme.CASRN.map(cas_normalize)
    valid_cas = cas.dropna(subset=["validated_casrn"])
    relevant_cas = valid_cas[valid_cas.pc_code.isin(linked.pc_code)]
    joined = relevant_cas[["pc_code", "validated_casrn"]].drop_duplicates().copy()
    joined["in_openfoodtox_identity"] = joined.validated_casrn.isin(refs.validated_casrn.dropna())
    joined["in_ice_adme"] = joined.validated_casrn.isin(adme.validated_casrn.dropna())
    save(joined, "chemical_identity_bridge_candidates")
    count_table(adme["Endpoint"], "adme_endpoints")
    count_table(adme["Response Unit"], "adme_units")
    METRICS["products"] = dict(all_registrations=len(products), active_registrations=len(active),
        active_with_formula=ingredient_counts.size, active_missing_formula=len(active)-ingredient_counts.size,
        ingredient_rows=len(linked), unique_pc_codes=linked.pc_code.nunique(),
        multiple_actives=int((ingredient_counts >= 2).sum()),
        total_percent_over_100=int((percent_totals > 100.0001).sum()),
        zero_percent_rows=int((linked.active_ingredient_percent == 0).sum()),
        literal_decimal_percentage_rows=int(linked.pc_pct_raw.str.contains(".",regex=False).sum()),
        unresolved_percentage_rows=int(linked.active_ingredient_percent.isna().sum()),
        pc_codes_with_multiple_cas=int((valid_cas.groupby("pc_code").validated_casrn.nunique()>1).sum()),
        valid_cas_in_active_products=relevant_cas.validated_casrn.nunique(),
        pc_codes_with_openfoodtox=int(joined.loc[joined.in_openfoodtox_identity,"pc_code"].nunique()),
        pc_codes_with_adme=int(joined.loc[joined.in_ice_adme,"pc_code"].nunique()),
        ingredient_rows_without_display_name=int(linked.name.isna().sum()),
        invalid_cas_rows=int(cas.validated_casrn.isna().sum()),
        openfoodtox_reference_rows=len(refs), openfoodtox_valid_cas=refs.validated_casrn.nunique(),
        adme_rows=len(adme), adme_unique_cas=adme.validated_casrn.nunique())
    fig, ax = plt.subplots(figsize=(7,4))
    ingredient_counts.value_counts().sort_index().plot.bar(ax=ax, color="#34785c")
    ax.set(xlabel="Distinct listed active ingredients per registration", ylabel="Registrations",
           title="EPA active registrations with formulation records (all use sectors)")
    fig.tight_layout(); fig.savefig(FIGURES / "product_ingredient_counts.png", dpi=160); plt.close(fig)


def cooccurrence(frame, sample_col, chemical_col, prefix):
    pairs = Counter()
    for _, group in frame.groupby(sample_col):
        pairs.update(itertools.combinations(sorted(set(group[chemical_col])), 2))
    result = pd.DataFrame([dict(chemical_a=a, chemical_b=b, co_detected_samples=n)
                           for (a,b),n in pairs.most_common()],
                          columns=["chemical_a","chemical_b","co_detected_samples"])
    save(result, prefix + "_residue_pairs")
    return result


def california_residues():
    raw = xlsx("DB099", "annual_residue_data_2023.xlsx", header=1)
    # Exclude the literal 'End of Speadsheet' footer; preserve it in immutable raw file.
    df = raw[raw["LABORATORY NUMBER"].notna()].copy()
    for col in ["LABORATORY NUMBER", "COMMODITY", "PESTICIDE RESIDUE", "SAMPLE TYPE"]:
        df[col] = df[col].str.strip()
    original = df[df["SAMPLE TYPE"] == "Original Sample"].copy()
    assert original.groupby("LABORATORY NUMBER")["COMMODITY"].nunique().max() == 1
    positive = original[~original["PESTICIDE RESIDUE"].isin(["NON-DETECT"])].copy()
    assert positive["PESTICIDE RESIDUE"].notna().all()
    sample = original.groupby("LABORATORY NUMBER").agg(commodity=("COMMODITY","first"),
        source_health_risk_flag=("HEALTH RISK",lambda s: bool((s == "Yes").any())))
    residue_counts = positive.groupby("LABORATORY NUMBER")["PESTICIDE RESIDUE"].nunique()
    # Here 0 means no named detections *within this sample's tested scope*, not a concentration.
    sample["named_residues_detected"] = residue_counts.reindex(sample.index, fill_value=0)
    save(sample.reset_index(), "california_sample_summary")
    crop = sample.groupby("commodity").agg(samples=("named_residues_detected","size"),
        any_detected=("named_residues_detected",lambda s:int((s>0).sum())),
        multiple_detected=("named_residues_detected",lambda s:int((s>=2).sum())),
        median_named_detections=("named_residues_detected","median"),
        maximum_named_detections=("named_residues_detected","max"),
        source_health_risk_flags=("source_health_risk_flag","sum")).reset_index()
    save(crop, "california_crop_summary")
    pairs = cooccurrence(positive, "LABORATORY NUMBER", "PESTICIDE RESIDUE", "california")
    marker_ids = set(original.loc[original["PESTICIDE RESIDUE"] == "NON-DETECT","LABORATORY NUMBER"])
    positive_ids = set(positive["LABORATORY NUMBER"])
    duplicates = int(original.duplicated().sum())
    METRICS["california"] = dict(raw_rows=len(raw), data_rows=len(df), original_sample_ids=len(sample),
        crops=len(crop), unique_named_residues=positive["PESTICIDE RESIDUE"].nunique(),
        any_detected=int((sample.named_residues_detected>0).sum()),
        multiple_detected=int((sample.named_residues_detected>=2).sum()),
        no_named_detections=int((sample.named_residues_detected==0).sum()),
        max_named_detections=int(sample.named_residues_detected.max()),
        health_risk_flagged_samples=int(sample.source_health_risk_flag.sum()),
        both_nondetect_and_named_detection=len(marker_ids & positive_ids),
        exact_duplicate_rows=duplicates, top_pairs=pairs.head(5).to_dict("records"))
    fig, ax = plt.subplots(figsize=(8,4))
    sample.named_residues_detected.value_counts().sort_index().plot.bar(ax=ax,color="#34785c")
    ax.set(xlabel="Distinct named residues detected per original sample",ylabel="Samples",
           title="California 2023 selected monitoring samples; not market prevalence")
    fig.tight_layout(); fig.savefig(FIGURES / "california_cooccurrence.png",dpi=160); plt.close(fig)


def fda_residues():
    raw = zip_table("DB097","SampleData2024.zip","SampleData2024.txt",sep="\t",dtype=str,
                    keep_default_na=False,encoding="cp1252")
    df = raw[(raw.PAC == "04004A") & (raw.Type == "O")].copy()
    # Keep portions/subsamples separate when identifying chemical contact candidates.
    df["portion_key"] = df[["SplNo","SubNo","Portion","Type"]].agg("|".join,axis=1)
    named = df[~df.ResCode.isin(["000","RES",""])].copy()
    counts = named.groupby("portion_key").ResCode.nunique()
    sample = df.groupby("portion_key").agg(sample_id=("SplNo","first"),product=("ProdName","first"),
        portion=("Portion","first"),origin=("Origin","first"))
    sample["named_residues_detected"] = counts.reindex(sample.index,fill_value=0)
    # A RES summary flag without a named analyte is not silently assigned zero detections.
    sample["has_generic_residue_flag"] = sample.index.isin(df.loc[df.ResCode=="RES","portion_key"])
    sample["named_result_coverage_unknown"] = sample.has_generic_residue_flag & (sample.named_residues_detected==0)
    sample["named_residues_detected"] = sample.named_residues_detected.astype("Int64")
    sample.loc[sample.named_result_coverage_unknown,"named_residues_detected"] = pd.NA
    save(sample.reset_index(), "fda_original_food_sample_portions")
    save(named[["portion_key","ProdCode","ProdName","ResCode","ResName","Found","Trace","Unit","VioType"]],
         "fda_named_residue_records")
    pairs = cooccurrence(named,"portion_key","ResName","fda")
    METRICS["fda"] = dict(raw_rows=len(raw), selected_rows=len(df), original_food_sample_ids=df.SplNo.nunique(),
        original_food_portions=len(sample), named_residue_rows=len(named),
        named_residues=named.ResCode.nunique(), food_codes=df.ProdCode.nunique(),
        multiple_named_detections=int((sample.named_residues_detected>=2).sum()),
        generic_positive_without_named_analyte=int(sample.named_result_coverage_unknown.sum()),
        trace_flagged_named_rows=int((named.Trace=="T").sum()),
        named_rows_without_numeric_result=int(pd.to_numeric(named.Found,errors="coerce").isna().sum()),
        top_pairs=pairs.head(5).to_dict("records"))
    # Full method scope is retained, not zero-filled across every pesticide.
    scope = zip_table("DB097","ReferenceFiles2024.zip","MethodScope2024.txt",sep="\t",dtype=str)
    save(scope.groupby(["ExtCode","DetCode"]).ResCode.nunique().reset_index(name="chemicals_in_method_scope"),
         "fda_method_scope_counts")


def canadian_residues():
    df = pd.read_csv(ROOT/"raw/DB098/CFIA_fruit_vegetables_2009_2010.csv",encoding="utf-8-sig",dtype=str,
                     keep_default_na=False)
    sample_col = df.columns[0]
    screens = df[df.Component.str.strip()=="Pesticide Screen"].copy()
    named = df[df.Component.str.strip()!="Pesticide Screen"].copy()
    sample_counts = named.groupby(sample_col).Component.nunique()
    samples = screens.groupby(sample_col).agg(product=("Product","first"))
    # Zero only denotes zero named detections in the exported screening records.
    samples["named_residues_detected"] = sample_counts.reindex(samples.index,fill_value=0)
    reported = screens["Result - Résultat"].str.extract(r"^(\d+)",expand=False)
    assert reported.notna().all()
    screens["screen_count"] = reported.astype(int)
    expected = screens.groupby(sample_col).screen_count.max()
    samples["reported_screen_count"] = expected
    samples["screen_named_count_disagree"] = samples.named_residues_detected != samples.reported_screen_count
    save(samples.reset_index(), "canada_sample_summary")
    save(samples.groupby("product").agg(samples=("named_residues_detected","size"),
        with_named_residue=("named_residues_detected",lambda s:int((s>0).sum())),
        multiple_named_residues=("named_residues_detected",lambda s:int((s>=2).sum()))).reset_index(),
        "canada_crop_summary")
    METRICS["canada"] = dict(rows=len(df), sample_ids=len(samples), crops=samples["product"].nunique(),
        named_analytes=named.Component.nunique(), samples_multiple_named=int((samples.named_residues_detected>=2).sum()),
        screen_named_count_disagreements=int(samples.screen_named_count_disagree.sum()))


def processing():
    df = xlsx("DB040","Annex D_DB_Processing_v5.xlsx","List Median PF")
    factor = pd.to_numeric(df["Median PF"],errors="coerce")
    qualified = df["Median PF <?"].fillna("").astype(str).str.strip() != ""
    reliable = df["Median PF reliable?"].eq("yes") & ~qualified & factor.notna()
    exact = df[reliable].copy()
    exact["numeric_median_pf"] = factor[reliable]
    summary = exact.groupby("Raw Primary Commodity").agg(records=("numeric_median_pf","size"),
        active_substances=("Active Substance","nunique"),
        below_one=("numeric_median_pf",lambda s:int((s<1).sum())),
        equal_one=("numeric_median_pf",lambda s:int((s==1).sum())),
        above_one=("numeric_median_pf",lambda s:int((s>1).sum()))).reset_index()
    save(summary,"processing_crop_coverage")
    METRICS["processing"] = dict(records=len(df), crops=df["Raw Primary Commodity"].nunique(),
        active_substances=df["Active Substance"].nunique(), qualified_records=int(qualified.sum()),
        exact_reliable_records=len(exact), below_one=int((exact.numeric_median_pf<1).sum()),
        equal_one=int((exact.numeric_median_pf==1).sum()), above_one=int((exact.numeric_median_pf>1).sum()),
        min=float(exact.numeric_median_pf.min()), max=float(exact.numeric_median_pf.max()))
    fig, ax = plt.subplots(figsize=(7,4))
    pos = exact.loc[exact.numeric_median_pf>0,"numeric_median_pf"]
    ax.hist(np.log10(pos),bins=50,color="#34785c"); ax.axvline(0,color="#b54c3f",linestyle="--")
    ax.set(xlabel="log10(processing factor); 0 corresponds to factor 1",ylabel="Database records",
           title="Reliable, unqualified median factors; not consumption-weighted")
    fig.tight_layout(); fig.savefig(FIGURES/"processing_factors.png",dpi=160); plt.close(fig)


def crop_trials():
    all_harvest = []
    unavailable = []
    for cycle in [1,2,3]:
        with pd.ExcelFile(ROOT/"raw/DB021"/f"banana_cycle_{cycle}.xlsx") as book:
            if "HARVEST" not in book.sheet_names:
                unavailable.append(dict(cycle=cycle,missing_sheet="HARVEST",available=book.sheet_names))
                continue
        df = xlsx("DB021",f"banana_cycle_{cycle}.xlsx","HARVEST")
        df["Treatment"] = df.Treatment.str.strip()
        df["cycle"] = cycle
        all_harvest.append(df)
    harvest = pd.concat(all_harvest,ignore_index=True)
    save(harvest,"banana_harvest_source_records")
    summary = harvest.groupby(["cycle","Treatment"]).agg(plant_rows=("Banana_ID","size"),
        measured_bunches=("Bunch_FM_g","count"),mean_bunch_g=("Bunch_FM_g","mean"),
        median_bunch_g=("Bunch_FM_g","median"),sd_bunch_g=("Bunch_FM_g","std"),
        plots=("Plot","nunique")).reset_index()
    save(summary,"banana_harvest_by_cycle_treatment")
    plot_means = harvest.groupby(["cycle","Treatment","Block","Plot"],dropna=False).agg(
        plant_rows=("Banana_ID","size"),mean_bunch_g=("Bunch_FM_g","mean")).reset_index()
    save(plot_means,"banana_plot_means")
    METRICS["banana"] = dict(rows=len(harvest), plant_ids=harvest.Banana_ID.nunique(),
        treatments=sorted(harvest.Treatment.dropna().unique()), missing_bunch=int(harvest.Bunch_FM_g.isna().sum()),
        summary=summary.to_dict("records"), unavailable_harvest=unavailable)
    # Do not infer treatment blocks in lettuce from fixed offsets; retain actual labels.
    lettuce = xlsx("DB079","Raw data Dosing Experiment.xlsx","Destructive harvest",header=None)
    rows = []
    treatment = None
    for row_index,row in lettuce.iterrows():
        label = str(row.iloc[0]).strip()
        if label in {"Treatment 1","Treatment 2","Control"}:
            treatment = label
        for offset,system in [(0,1),(9,2),(18,3)]:
            position = row.iloc[offset]
            if not isinstance(position,str) or not re.fullmatch(r"\d+[,.:]\d+",position.strip()):
                continue
            fresh = row.iloc[offset+6]
            dry = row.iloc[offset+7]
            if not isinstance(fresh,(float,int)) or pd.isna(fresh):
                continue
            assert treatment is not None
            rows.append(dict(treatment=treatment,system=system,position=position,source_excel_row=row_index+1,
                             yield_fresh_g=fresh,yield_dry_g=dry))
    plants = pd.DataFrame(rows)
    save(plants,"lettuce_harvest_parsed")
    ls = plants.groupby(["treatment","system"]).agg(plant_rows=("yield_fresh_g","size"),
        mean_yield_fresh_g=("yield_fresh_g","mean"),mean_yield_dry_g=("yield_dry_g","mean")).reset_index()
    save(ls,"lettuce_harvest_by_system")
    METRICS["lettuce"] = dict(parsed_plant_rows=len(plants), summary=ls.to_dict("records"))


def metals():
    results = []
    for chemical in ["cadmium","arsenic"]:
        name = f"2024-04-23_Occurrence_of_{chemical}_in_prepared_foods_of_BfR_MEAL_study.xlsx"
        df = xlsx("DB096",name,chemical.title())
        # Both sheets end in explanatory footnotes with text in the first column.
        df = df[df["Unit"].eq("mg/kg")].copy()
        lower = pd.to_numeric(df["1Result mLB"],errors="coerce")
        upper = pd.to_numeric(df["1Result UB"],errors="coerce")
        valid = lower.notna() & upper.notna()
        assert (lower[valid] <= upper[valid]).all()
        stats = df.groupby("Main food group").size().reset_index(name="records")
        stats["chemical"] = chemical
        results.append(stats)
        METRICS[chemical] = dict(rows=len(df),numeric_bounds=int(valid.sum()),
            rows_with_censoring_interval=int((lower[valid]<upper[valid]).sum()),
            units=df["Unit"].dropna().unique().tolist(),
            note="Food pools are composites, not individual purchases; total arsenic is not inorganic arsenic")
    save(pd.concat(results,ignore_index=True),"prepared_food_metals_coverage")


def mixtures():
    with zipfile.ZipFile(next((ROOT/"raw/DB001").glob("*.zip"))) as z:
        source = io.BytesIO(z.read(z.namelist()[0]))
    components = pd.read_excel(source,sheet_name="S12 Mixture_Comp")
    source.seek(0)
    statistics = pd.read_excel(source,sheet_name="S09 Statistics")
    source.seek(0)
    definitions = pd.read_excel(source,sheet_name="S11 Mixtures")
    sums = components.groupby("ID_Mixture").agg(component_rows=("fraction","size"),
        unique_components=("ID_CODE","nunique"),fraction_sum=("fraction","sum")).reset_index()
    save(sums,"panoramix_mixture_composition_checks")
    assays = statistics.groupby(["Assay","Benchmark","Unit"],dropna=False).size().reset_index(name="model_rows")
    save(assays,"panoramix_model_endpoint_coverage")
    METRICS["mixtures"] = dict(definition_rows=len(definitions),component_rows=len(components),
        mixture_ids=components.ID_Mixture.nunique(),statistic_rows=len(statistics),
        fraction_sum_not_one=int((~np.isclose(sums.fraction_sum,1,rtol=0,atol=1e-6)).sum()),
        assays=assays.to_dict("records"))


def health_endpoint_coverage():
    coverage = []
    by_file = []
    for filename, sheet in [("Cancer.xlsx","Data"),("DART.xlsx","Data"),
                            ("Endocrine.xlsx","In Vivo Endocrine"),
                            ("Endocrine.xlsx","In Vitro Endocrine")]:
        df = xlsx("DB028",filename,sheet)
        keys = [c for c in ["Data Name","Data.Name","Data Type","Data.Type","Species",
                            "Assay","Endpoint","Response Unit","Response.Unit"] if c in df]
        assert "Assay" in keys and "Endpoint" in keys
        summary = df.groupby(keys,dropna=False).size().reset_index(name="source_records")
        summary.insert(0,"table",sheet)
        summary.insert(0,"file",filename)
        coverage.append(summary)
        by_file.append(dict(file=filename,table=sheet,records=len(df),
                            chemical_ids=df.CASRN.nunique(),assays=df.Assay.nunique(),
                            endpoints=df.Endpoint.nunique()))
    save(pd.concat(coverage,ignore_index=True),"ice_endpoint_coverage")
    METRICS["health_endpoint_coverage"] = by_file


def fertilizer_catalogue():
    raw = json.loads((ROOT/"raw/DB101/fertilizer_registrations.json").read_text(encoding="utf-8-sig"))
    source = pd.DataFrame(raw)
    mapping = {"登記證字號":"registration_id","業者名稱":"company_name",
               "廠牌商品名稱":"product_name","品目名稱":"item_name","有效日期":"valid_until_raw",
               "登記成份(%)":"composition_original"}
    products = source[list(mapping)].rename(columns=mapping).copy()
    products["registration_id"] = products.registration_id.str.strip()
    assert products.registration_id.is_unique and products.registration_id.ne("").all()
    dates = pd.to_datetime(products.valid_until_raw,format="%Y%m%d",errors="coerce")
    products["valid_until_parsed"] = dates.dt.strftime("%Y-%m-%d")
    products["market"] = "Taiwan; registration export snapshot, not a current legal-use check"
    products["quantity_basis"] = "Registered composition (%) field; mass/volume basis requires exact label"
    # Total N, nitrate-N and ammonium-N overlap; P2O5/K2O are oxide equivalents.
    # Do not sum these fields or treat nitrate-N as nitrate-compound mass.
    analytes = {"全氮":"total_n","硝酸態氮":"nitrate_n","銨態氮":"ammonium_n",
                "全磷酐":"total_p2o5","水溶性磷酐":"water_soluble_p2o5",
                "全氧化鉀":"total_k2o","水溶性氧化鉀":"water_soluble_k2o"}
    entries = []
    for row in products.itertuples(index=False):
        for token in row.composition_original.split(","):
            if not token.strip():
                continue
            label,separator,value = token.partition(":")
            label,value = label.strip(),value.strip()
            numeric = float(value) if re.fullmatch(r"\d+(?:\.\d+)?",value) else None
            status = "numeric" if numeric is not None else "missing_value" if separator and not value else "unparsed"
            entries.append(dict(registration_id=row.registration_id,component_label=label,
                component_code=analytes.get(label,""),value_original=value,parse_status=status,
                numeric_value=numeric,quantity_basis="Source composition field; constituent-specific unit needs review"))
    composition = pd.DataFrame(entries)
    duplicate_keys = composition.duplicated(["registration_id","component_label"],keep=False)
    save(composition,"taiwan_fertilizer_composition_long")
    save(composition[duplicate_keys],"taiwan_fertilizer_repeated_component_keys")
    for label,code in analytes.items():
        selected = composition[(composition.component_label==label) & ~duplicate_keys].set_index("registration_id")
        products[code+"_declared_pct"] = products.registration_id.map(selected.numeric_value)
    save(products,"taiwan_fertilizer_products")
    coverage = composition.groupby("component_label").agg(declared_product_ids=("registration_id","nunique"),
        numeric_entries=("numeric_value","count"),missing_values=("parse_status",lambda s:int((s=="missing_value").sum())),
        unparsed_values=("parse_status",lambda s:int((s=="unparsed").sum()))).reset_index()
    save(coverage,"taiwan_fertilizer_component_coverage")
    METRICS["fertilizers"] = dict(products=len(products),companies=products.company_name.nunique(),
        item_labels=products.item_name.nunique(),composition_entries=len(composition),
        distinct_component_labels=composition.component_label.nunique(),
        missing_component_values=int((composition.parse_status=="missing_value").sum()),
        unparsed_component_values=int((composition.parse_status=="unparsed").sum()),
        repeated_component_rows=int(duplicate_keys.sum()),
        missing_or_invalid_dates=int(dates.isna().sum()),
        date_before_2026_11_30=int((dates<pd.Timestamp("2026-11-30")).sum()),
        total_n_declared=int(products.total_n_declared_pct.notna().sum()),
        nitrate_n_declared=int(products.nitrate_n_declared_pct.notna().sum()),
        selected_nutrient_values_outside_0_100=int(((products[[c+"_declared_pct" for c in analytes.values()]]<0) |
            (products[[c+"_declared_pct" for c in analytes.values()]]>100)).sum().sum()))


def pesticide_dissipation():
    metadata = json.loads((ROOT/"raw/DB102/figshare_metadata.json").read_text(encoding="utf-8"))
    published = [f for f in metadata["files"] if f["name"]=="es303525x_si_001.xlsx"]
    assert len(published)==1
    assert hashlib.md5((ROOT/"raw/DB102/es303525x_si_001.xlsx").read_bytes()).hexdigest()==published[0]["computed_md5"]
    raw = xlsx("DB102","es303525x_si_001.xlsx","data",header=4)
    df = raw[raw.ID.notna()].copy()
    assert df.ID.is_unique
    half_life = pd.to_numeric(df["half life\n[day]"],errors="coerce")
    assert half_life.notna().all() and (half_life>0).all()
    df["half_life_days"] = half_life
    df["validated_casrn"] = df["CAS #"].map(cas_normalize)
    save(df,"pesticide_dissipation_records")
    groups = df.groupby(["plant name","compartment","compartment class"],dropna=False).agg(
        records=("ID","size"),substance_labels=("substance name","nunique"),
        median_half_life_days=("half_life_days","median"),minimum_days=("half_life_days","min"),
        maximum_days=("half_life_days","max"),references=("reference ID","nunique")).reset_index()
    save(groups,"dissipation_plant_matrix_coverage")
    # Exact, checksum-valid identity bridge only; no crop approval or dose inference.
    bridge = pd.read_csv(table_path("chemical_identity_bridge_candidates"),dtype=str,keep_default_na=False)
    linked_codes = bridge[bridge.validated_casrn.isin(df.validated_casrn.dropna())]
    save(linked_codes,"dissipation_active_ingredient_identity_links")
    METRICS["dissipation"] = dict(records=len(df),substance_labels=df["substance name"].nunique(),
        plant_labels=df["plant name"].nunique(),validated_cas=df.validated_casrn.nunique(),
        missing_or_invalid_cas=int(df.validated_casrn.isna().sum()),references=df["reference ID"].nunique(),
        reported=int(df.source.eq("reported").sum()),calculated=int(df.source.eq("calculated").sum()),
        min_days=float(half_life.min()),median_days=float(half_life.median()),max_days=float(half_life.max()),
        percentile_2_5=float(half_life.quantile(.025)),percentile_97_5=float(half_life.quantile(.975)),
        cold_storage_marked=int(df["cold storage"].eq("x").sum()),
        greenhouse_marked=int(df.greenhouse.eq("x").sum()),
        published_checksum_verified=True,
        active_pc_codes_with_identity_match=linked_codes.pc_code.nunique(),
        maximum_record=df.loc[half_life.idxmax(),["substance name","plant name","compartment",
             "half_life_days","cold storage","reference ID"]].where(pd.notna(df.loc[half_life.idxmax()]),None).to_dict())
    fig,ax = plt.subplots(figsize=(8,4))
    ax.hist(np.log10(half_life),bins=50,color="#34785c")
    ax.set(xlabel="log10(half-life in days)",ylabel="Collated records",
           title="Pesticide dissipation: mixed plants, matrices and study conditions")
    fig.tight_layout();fig.savefig(FIGURES/"pesticide_dissipation.png",dpi=160);plt.close(fig)


def uk_residues():
    path = ROOT/"raw/DB090/2025 Competent Authority Report GB and NI Annual Data.ods"
    samples,entries,quality = [],[],[]
    sample_id_pattern = re.compile(r"([A-Za-z0-9]+/(\d{4}))(?:\s+(Organic))?")
    sample_keys = set()
    table_counts = []
    summary_counts = []
    for title,rows in ods_tables(path):
        if not title.endswith("_BNA"):
            if title.endswith("_SUM"):
                counts = [int(m[1]) for _,r in rows
                          if (m:=re.search(r":\s*(\d+) samples? analysed",str(r[0])))]
                assert counts,title
                summary_counts.append(dict(table=title[:-4]+"_BNA",source_SUM_samples=sum(counts)))
            continue
        region = title.split("_")[-2]
        header = None
        current = None
        before = len(samples)
        for source_row,values in rows:
            if values[0] == "Sample ID":
                header = {str(v):i for i,v in enumerate(values)}
                residue_positions = [i for v,i in header.items() if "residues" in v.lower() and "mg/kg" in v]
                assert len(residue_positions)==1,(title,header)
                residue_position = residue_positions[0]
                continue
            if header is None:
                continue
            first = str(values[0]).strip()
            sample_match = sample_id_pattern.fullmatch(first)
            if sample_match:
                identifier = sample_match[1]
                key = title+"|"+identifier
                assert key not in sample_keys,key
                sample_keys.add(key)
                current = dict(sample_key=key,source_sample_id=identifier,source_sample_label=first,
                    identifier_year=sample_match[2],identifier_year_differs_reporting_year=sample_match[2]!="2025",
                    organic_marked=sample_match[3] is not None,table=title,region=region,
                    food=title.rsplit("_",2)[0],source_row=source_row)
                for label,col in [("Country of Origin","country_of_origin"),("Date of Sampling","sampling_date"),
                                  ("Description","description")]:
                    index = header[label]
                    current[col] = values[index] if index<len(values) else ""
                samples.append(current)
            elif first:
                # Endnotes/table titles cannot become observations on the last sample.
                current = None
            text = str(values[residue_position]).strip() if len(values)>residue_position else ""
            if not text:
                continue
            if current is None:
                quality.append(dict(table=title,source_row=source_row,unassigned_text=text))
                continue
            for line in text.splitlines():
                line = line.strip()
                match = re.fullmatch(r"(.*?)\s+([<>]?)(\d+(?:\.\d+)?)\s*\((?:MRL\s*=\s*(.*?)|(No MRL))\)",line)
                no_detect = line == "None were detected above the set RL"
                entries.append(dict(sample_key=current["sample_key"],table=title,source_row=source_row,
                    original_text=line,status="named_result" if match else "no_detection_above_RL" if no_detect else "unparsed",
                    residue_definition=match[1] if match else "",qualifier=match[2] if match else "",
                    numeric_result_mg_kg=float(match[3]) if match else None,
                    source_mrl_text=(match[4] if match[4] is not None else match[5]) if match else ""))
        table_counts.append(dict(table=title,samples=len(samples)-before))
    sample = pd.DataFrame(samples).set_index("sample_key")
    entry = pd.DataFrame(entries)
    named = entry[entry.status=="named_result"]
    counts = named.groupby("sample_key").residue_definition.nunique()
    sample["parsed_named_residue_definitions"] = counts.reindex(sample.index,fill_value=0)
    sample["has_unparsed_text"] = sample.index.isin(entry.loc[entry.status=="unparsed","sample_key"])
    sample["explicit_no_detection_above_RL"] = sample.index.isin(entry.loc[entry.status=="no_detection_above_RL","sample_key"])
    sample["result_text_missing"] = ~sample.index.isin(entry.sample_key)
    sample["no_detect_conflicts_with_named"] = sample.explicit_no_detection_above_RL & (sample.parsed_named_residue_definitions>0)
    # Parsed counts remain lower bounds when any source result text is unresolved.
    sample["count_complete"] = ~sample.has_unparsed_text & ~sample.result_text_missing & ~sample.no_detect_conflicts_with_named
    save(sample.reset_index(),"uk_2025_sample_summary")
    save(entry,"uk_2025_residue_records")
    save(entry[entry.status=="unparsed"],"uk_2025_unparsed_result_text")
    save(pd.DataFrame(quality,columns=["table","source_row","unassigned_text"]),"uk_2025_unassigned_result_text")
    summary = sample.groupby(["region","food"]).agg(samples=("food","size"),
        with_multiple_parsed=("parsed_named_residue_definitions",lambda s:int((s>=2).sum())),
        incomplete_counts=("count_complete",lambda s:int((~s).sum())),
        max_parsed_residue_definitions=("parsed_named_residue_definitions","max")).reset_index()
    save(summary,"uk_2025_food_coverage")
    reconciliation = pd.DataFrame(table_counts).merge(pd.DataFrame(summary_counts),on="table",validate="one_to_one")
    reconciliation["difference"] = reconciliation.samples-reconciliation.source_SUM_samples
    save(reconciliation,"uk_2025_sample_count_reconciliation")
    METRICS["uk_2025"] = dict(food_region_tables=len(table_counts),samples=len(sample),result_rows=len(entry),
        named_rows=len(named),multiple_named=int((sample.parsed_named_residue_definitions>=2).sum()),
        complete_count_samples=int(sample.count_complete.sum()),unparsed_result_rows=int((entry.status=="unparsed").sum()),
        unassigned_result_rows=len(quality),missing_result_text=int(sample.result_text_missing.sum()),
        non_detect_conflicts=int(sample.no_detect_conflicts_with_named.sum()),
        regions=sample.region.value_counts().to_dict(),
        max_named=int(sample.parsed_named_residue_definitions.max()),
        source_sample_count_tables_matched=int(reconciliation.difference.eq(0).sum()),
        source_sample_count_tables_checked=len(reconciliation),
        identifier_year_anomalies=int(sample.identifier_year_differs_reporting_year.sum()))


def export_workbook():
    from openpyxl.styles import Font, PatternFill, Alignment
    sheets = {
        "Acquisition": ACQUISITION/"acquisition_manifest.csv",
        "File coverage": table_path("file_coverage"),
        "Table inventory": table_path("table_inventory"),
        "Product ingredients": table_path("epa_ingredient_summary"),
        "EPA active products": table_path("epa_active_product_catalogue"),
        "EPA active ingredients": table_path("epa_active_product_ingredients"),
        "Product composition checks": table_path("epa_product_composition_checks"),
        "CAS link candidates": table_path("chemical_identity_bridge_candidates"),
        "California crops": table_path("california_crop_summary"),
        "California residue pairs": table_path("california_residue_pairs"),
        "FDA method scopes": table_path("fda_method_scope_counts"),
        "Canada crops": table_path("canada_crop_summary"),
        "Processing coverage": table_path("processing_crop_coverage"),
        "Banana harvest": table_path("banana_harvest_by_cycle_treatment"),
        "Lettuce systems": table_path("lettuce_harvest_by_system"),
        "Mixture composition checks": table_path("panoramix_mixture_composition_checks"),
        "Mixture endpoints": table_path("panoramix_model_endpoint_coverage"),
        "Health endpoint coverage": table_path("ice_endpoint_coverage"),
    }
    for title,name in [("Fertiliser products","taiwan_fertilizer_products"),
                       ("Fertiliser composition","taiwan_fertilizer_composition_long"),
                       ("Fertiliser coverage","taiwan_fertilizer_component_coverage"),
                       ("Dissipation records","pesticide_dissipation_records"),
                       ("Dissipation crop matrices","dissipation_plant_matrix_coverage"),
                       ("UK 2025 food coverage","uk_2025_food_coverage"),
                       ("UK 2025 samples","uk_2025_sample_summary"),
                       ("UK 2025 residue records","uk_2025_residue_records"),
                       ("UK sample reconciliation","uk_2025_sample_count_reconciliation")]:
        path = table_path(name)
        if path.exists():
            sheets[title] = path
    flat = [dict(topic=topic,metric=key,value=value) for topic,values in METRICS.items()
            if isinstance(values,dict) for key,value in values.items()
            if isinstance(value,(str,int,float,bool,np.generic))]
    WORKBOOKS.mkdir(parents=True,exist_ok=True)
    with pd.ExcelWriter(WORKBOOKS/"eda_summary.xlsx",engine="openpyxl") as writer:
        pd.DataFrame(flat).to_excel(writer,sheet_name="Key metrics",index=False)
        for title,path in sheets.items():
            pd.read_csv(path,keep_default_na=False,dtype={
                "pc_code":str,"registration_id":str,"pc_pct_raw":str,"cancel_date":str
            }).to_excel(writer,sheet_name=title,index=False)
        for sheet in writer.book:
            sheet.freeze_panes = "A2"
            sheet.auto_filter.ref = sheet.dimensions
            for cell in sheet[1]:
                cell.fill = PatternFill("solid",fgColor="2F6B4F")
                cell.font = Font(color="FFFFFF",bold=True)
            for row in sheet.iter_rows(min_row=2):
                for cell in row:
                    if cell.data_type == "f":
                        cell.data_type = "s"
                    cell.alignment = Alignment(vertical="top",wrap_text=True)
            for column in sheet.columns:
                sheet.column_dimensions[column[0].column_letter].width = 25


def main():
    analyses = [products_and_health,california_residues,fda_residues,canadian_residues,
                processing,crop_trials,metals,mixtures,health_endpoint_coverage,
                fertilizer_catalogue,pesticide_dissipation,uk_residues]
    parser = argparse.ArgumentParser()
    parser.add_argument("--analyses",nargs="+",choices=[f.__name__ for f in analyses])
    args = parser.parse_args()
    TABLES.mkdir(parents=True,exist_ok=True)
    FIGURES.mkdir(parents=True,exist_ok=True)
    METADATA.mkdir(parents=True,exist_ok=True)
    with (ACQUISITION/"acquisition_manifest.csv").open(encoding="utf-8-sig",newline="") as f:
        manifest = list(csv.DictReader(f))
    if args.analyses:
        METRICS.update(json.loads((METADATA/"metrics.json").read_text(encoding="utf-8")))
    profile_batch(manifest)
    for function in analyses:
        if args.analyses and function.__name__ not in args.analyses:
            continue
        print("Analyzing",function.__name__,flush=True)
        function()
    (METADATA/"metrics.json").write_text(json.dumps(METRICS,indent=2,ensure_ascii=False,default=scalar),encoding="utf-8")
    (METADATA/"environment.json").write_text(json.dumps(dict(python=sys.version,pandas=pd.__version__,
        openpyxl=openpyxl.__version__,numpy=np.__version__,matplotlib=matplotlib.__version__),indent=2),encoding="utf-8")
    export_workbook()
    print(json.dumps(METRICS,default=scalar),flush=True)


if __name__ == "__main__":
    main()
