"""Complete source-specific EDA for the acquired batch, preserving raw data.

Run baseline eda.py first, then this script. Use --only to rerun a repaired group.
Access parsing optionally uses access-parser==0.0.6 from the selected environment.
"""
import argparse
import csv
import hashlib
import io
import inspect
import json
from pathlib import Path
import re
import sys
import textwrap
import zipfile
from collections import Counter

import numpy as np
import openpyxl
import pandas as pd
from pypdf import PdfReader

import eda

ROOT = eda.ROOT
OUT = eda.OUT
RESULTS = {}
ACCESS_PACKAGE_PATH = None


def save(df,name):
    eda.save(df,name)


def workbook(source):
    return next((ROOT/"raw"/source).glob("*.xlsx"))


def excel(source,sheet=0,header=0):
    return pd.read_excel(workbook(source),sheet_name=sheet,header=header,keep_default_na=False)


NUMBER = re.compile(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?")


def numeric(value):
    """Unqualified numbers only. Preserve '<', Tr, NR, N and bracketed values."""
    if value is None or isinstance(value,bool):
        return np.nan
    text = str(value).strip()
    return float(text) if NUMBER.fullmatch(text) else np.nan


def status(value):
    text = str(value).strip() if value is not None else ""
    if not text or text.lower() in {"nan","none"}:
        return "missing"
    if NUMBER.fullmatch(text):
        return "unqualified_numeric"
    if text.startswith(("<",">","≤","≥")):
        return "qualified_or_bound"
    if text.startswith("[") and text.endswith("]"):
        return "source_bracketed"
    return "non_numeric_or_flag"


def cell_summary(frame,columns,group_fields,source):
    records=[]
    groups=frame.groupby(group_fields,dropna=False) if group_fields else [((),frame)]
    for key,part in groups:
        key = key if isinstance(key,tuple) else (key,)
        group=dict(zip(group_fields,key))
        for column in columns:
            values=part[column].map(numeric)
            available=values.dropna()
            counts=Counter(part[column].map(status))
            records.append(dict(source_id=source,**group,field=str(column),records=len(part),
                unqualified_numeric=counts["unqualified_numeric"],missing=counts["missing"],
                qualified_or_bound=counts["qualified_or_bound"],source_bracketed=counts["source_bracketed"],
                non_numeric_or_flag=counts["non_numeric_or_flag"],
                minimum=available.min() if len(available) else np.nan,
                median=available.median() if len(available) else np.nan,
                maximum=available.max() if len(available) else np.nan))
    return pd.DataFrame(records)


def decode(content):
    try:
        return content.decode("utf-8-sig"),"utf-8-sig"
    except UnicodeDecodeError:
        return content.decode("cp1252"),"cp1252"


def read_zip_table(path,member):
    with zipfile.ZipFile(path) as archive:
        text,encoding=decode(archive.read(member))
    first=text.splitlines()[0]
    sep="\t" if "\t" in first else ","
    return pd.read_csv(io.StringIO(text),sep=sep,dtype=str,keep_default_na=False),encoding


def tds_history():
    summaries=[];files=[];crop_tables=[]
    for archive in sorted((ROOT/"raw/DB057").glob("*.zip")):
        family=archive.name.split("_")[0]
        with zipfile.ZipFile(archive) as z:
            members=z.namelist()
        for member in members:
            df,encoding=read_zip_table(archive,member)
            df.columns=df.columns.str.strip()
            df=df.rename(columns={"Food No":"Food No.","ReplicateNo":"Replicate No.",
                                  "Pesticide":"Residue","Radionuclides":"Radionuclide"})
            analyte=next(c for c in ["Element","Residue","Radionuclide"] if c in df)
            assert {"MB","Food No.","Food Name","Conc","Unit"}.issubset(df.columns),member
            df["year"]=df.MB.map(lambda v:int(v[:4]) if len(v)>=6 else 2000+int(v[:2]))
            df["numeric_result"]=df.Conc.map(numeric)
            df["trace_flag"]=df.Trace.str.strip().ne("") if "Trace" in df else False
            # Source zeros encode non-detection, not measured absolute chemical absence.
            df["source_zero"]=df.numeric_result.eq(0)
            keys=["year",analyte,"Unit"]
            result=df.groupby(keys,dropna=False).agg(records=("Conc","size"),
                source_zero_records=("source_zero","sum"),trace_flagged=("trace_flag","sum"),
                missing_numeric=("numeric_result",lambda s:int(s.isna().sum())),
                minimum_reported=("numeric_result","min"),maximum_reported=("numeric_result","max")).reset_index()
            result=result.rename(columns={analyte:"analyte","Unit":"source_unit"})
            result.insert(0,"family",family);summaries.append(result)
            crop=df.groupby("Food Name").agg(records=("Conc","size"),food_codes=("Food No.","nunique"),
                source_zero_records=("source_zero","sum"),trace_flagged=("trace_flag","sum")).reset_index()
            crop.insert(0,"family",family);crop.insert(1,"member",member);crop_tables.append(crop)
            files.append(dict(family=family,member=member,rows=len(df),encoding=encoding,
                years=";".join(map(str,sorted(df.year.unique()))),
                food_basket_keys=df[["MB","Food No."]].drop_duplicates().shape[0],
                exact_duplicate_rows=int(df.drop(columns=["year","numeric_result","trace_flag","source_zero"]).duplicated().sum()),
                source_zero_records=int(df.source_zero.sum())))
    coverage=pd.DataFrame(files)
    save(pd.concat(summaries,ignore_index=True),"tds_analyte_year_summary")
    save(pd.concat(crop_tables,ignore_index=True),"tds_food_coverage")
    save(coverage,"tds_archive_file_quality")
    RESULTS["tds_history"]={"members":len(coverage),"analytical_rows":int(coverage.rows.sum()),
        "source_zero_records":int(coverage.source_zero_records.sum()),
        "family_rows":coverage.groupby("family").rows.sum().to_dict(),
        "limits":"Do not treat source zero as absence; method/unit and study-design changes preclude pooled risk/trend estimates"}


def pfas():
    wb=openpyxl.load_workbook(workbook("DB058"),read_only=False,data_only=True)
    sheet=wb["Results"]
    names=[sheet.cell(5,c).value for c in range(2,30)]
    records=[]
    for row in range(8,98):
        food=sheet.cell(row,1).value
        assert food
        for col,analyte in enumerate(names,2):
            cell=sheet.cell(row,col);value=cell.value
            kind="below_MDL" if value=="<MDL" else "not_reported" if value=="NR" else "numeric" if pd.notna(numeric(value)) else "unparsed"
            records.append(dict(source_excel_row=row,food=food,analyte=analyte,result_original=value,
                status=kind,numeric_ppt=numeric(value),unit="ng/kg (ppt)",
                italic_trace_flag=bool(cell.font.italic),MDL_original=sheet.cell(6,col).value,
                LOQ_original=sheet.cell(7,col).value))
    df=pd.DataFrame(records);assert not df.status.eq("unparsed").any()
    save(df,"pfas_2024_results_long")
    summary=df.groupby(["analyte","status"],dropna=False).size().reset_index(name="records")
    save(summary,"pfas_2024_detection_coverage")
    save(df[df.status=="numeric"],"pfas_2024_reported_numeric_results")
    RESULTS["pfas"]={"food_rows":df.source_excel_row.nunique(),"analytes":len(names),
        "cells":len(df),"status_counts":df.status.value_counts().to_dict(),
        "italic_trace_cells":int(df.italic_trace_flag.sum()),
        "foods_with_numeric_results":df.loc[df.status=="numeric","food"].nunique()}
    wb.close()


def exposures():
    archive=ROOT/"raw/DB060/concentrations.csv.zip"
    frame,_=read_zip_table(archive,"concentrations.csv")
    assert frame.ID.is_unique
    numeric_fields=[c for c in ["Measurement size","Detected (nb)","Detected (%)","Arithmetic mean","Geometric mean","Median"] if c in frame]
    save(cell_summary(frame,numeric_fields,["Biospecimen","Unit"],"DB060"),"exposome_biomarker_unit_summary")
    for column in ["Biospecimen","Unit","Population","Country"]:
        save(frame[column].value_counts(dropna=False).rename_axis(column).reset_index(name="records"),
             "exposome_"+column.lower()+"_coverage")
    metabolites,_=read_zip_table(ROOT/"raw/DB060/microbial_metabolites.csv.zip","microbial_metabolites.csv")
    metabolites["validated_casrn"]=metabolites["CAS Number"].map(eda.cas_normalize)
    save(metabolites[["ID","Name","Classification","CAS Number","validated_casrn"]],"exposome_metabolite_identity")
    RESULTS["exposome"]={"biomarker_summary_rows":len(frame),"biospecimens":frame.Biospecimen.nunique(),
        "units":frame.Unit.nunique(),"biomarker_labels":frame.Biomarker.nunique(),
        "parented_subgroup_rows":int(frame["Parent ID"].ne("").sum()),"microbial_metabolite_records":len(metabolites),
        "valid_cas":metabolites.validated_casrn.nunique(),
        "limits":"Published aggregate/subgroup records, not independent people; concentrations in different matrices/units are not pooled"}


def food_contact():
    migration=excel("DB086")
    migration["validated_casrn"]=migration.CAS.map(eda.cas_normalize)
    inventory=excel("DB087","FCCdb_FINAL_LIST")
    cas_column=inventory.columns[1]
    inventory["validated_casrn"]=inventory[cas_column].map(eda.cas_normalize)
    flags=[]
    for column in inventory.columns[4:6]:
        flags.append(dict(field=column,source_yes=int(inventory[column].astype(str).str.startswith("yes").sum()),
                          blank=int(inventory[column].astype(str).str.strip().eq("").sum()),records=len(inventory)))
    overlap=set(migration.validated_casrn.dropna()) & set(inventory.validated_casrn.dropna())
    save(pd.DataFrame(flags),"food_contact_source_flags")
    joined=migration[["Common_Name","CAS","validated_casrn"]].copy()
    joined["in_fccdb_inventory"]=joined.validated_casrn.isin(overlap)
    bridge=pd.read_csv(eda.table_path("chemical_identity_bridge_candidates"),dtype=str,keep_default_na=False)
    joined["in_active_product_cas_bridge"]=joined.validated_casrn.isin(bridge.validated_casrn)
    save(joined,"food_contact_identity_overlap")
    # Alternative-format consistency: identify records using the XLSX key fields.
    csv_content=(ROOT/"raw/DB086/S112_FCCMIGEX.csv").read_bytes()
    try: csv_text=csv_content.decode("utf-8-sig");encoding="utf-8-sig"
    except UnicodeDecodeError:csv_text=csv_content.decode("latin-1");encoding="latin-1"
    alternative=pd.read_csv(io.StringIO(csv_text),dtype=str,keep_default_na=False)
    assert len(alternative)==len(migration),(len(alternative),len(migration))
    RESULTS["food_contact"]={"migration_identifier_rows":len(migration),"inventory_rows":len(inventory),
        "migration_valid_cas":migration.validated_casrn.nunique(),"inventory_valid_cas":inventory.validated_casrn.nunique(),
        "overlapping_valid_cas":len(overlap),"alternative_csv_rows":len(alternative),"csv_encoding":encoding,
        "limits":"Identifier/use/hazard inventories; no migration concentrations, farm application histories or measured human dietary risk"}


def food_composition():
    results={};summaries=[];foods=[]
    # CoFID: first three rows are names, tags and plain component names.
    source="DB070";book=pd.ExcelFile(workbook(source));sizes=[]
    for sheet in book.sheet_names:
        if not sheet.startswith("1.") or sheet=="1.1 Notes":continue
        df=pd.read_excel(book,sheet_name=sheet,header=0,keep_default_na=False)
        codes=df.iloc[:,0].astype(str).str.strip()
        df=df[codes.str.fullmatch(r"\d{2}-\d{3,4}")].copy()
        if df.empty:raise ValueError("CoFID sheet has no recognised food IDs: "+sheet)
        duplicates=int(df.iloc[:,0].duplicated().sum())
        df["source_table"]=sheet
        columns=[c for c in df.columns[7:] if c!="source_table" and not str(c).startswith("Unnamed")]
        summary=cell_summary(df,columns,["source_table"],source);summaries.append(summary)
        sizes.append(dict(table=sheet,food_rows=len(df),components=len(columns),duplicate_food_codes=duplicates))
        if sheet=="1.4 Inorganics":
            food=df.iloc[:,:4].copy();food.columns=["food_code","food_name","description","source_group"]
            food.insert(0,"source_id",source);foods.append(food)
    results[source]={"tables":sizes,"food_rows":sizes[0]["food_rows"],
                     "distinct_food_codes":foods[0].food_code.nunique(),
                     "basis":"per 100g food except per 100g fatty-acid tables, kept separate"}
    # Western Africa: 39- and 57-component views overlap; analyse 57 as primary.
    source="DB067";df=excel(source,"05 NV_sum_57 (per 100g EP)")
    selected=df.iloc[:,0].astype(str).str.match(r"\d{2}_")
    df=df[selected].copy();assert df.Code.is_unique
    columns=[c for c in df.columns[5:] if not str(c).startswith("Unnamed")]
    summaries.append(cell_summary(df,columns,[],source))
    food=df.iloc[:,:4].copy();food.columns=["food_code","food_name","food_name_french","scientific_name"]
    food.insert(0,"source_id",source);foods.append(food)
    view39=excel(source,"03 NV_sum_39 (per 100g EP)");view39=view39[view39.iloc[:,0].astype(str).str.match(r"\d{2}_")]
    assert set(view39.Code)==set(df.Code)
    results[source]={"food_records":len(df),"component_columns":len(columns),"alternative_39_view_same_food_ids":True,
                     "basis":"per 100g edible portion; brackets/Tr and source definitions retained"}
    # Phytate: food-group sheets carry declarations/ratios with different definitions.
    source="DB066";book=pd.ExcelFile(workbook(source));collected=[]
    for sheet in book.sheet_names:
        if not re.match(r"\d{2} ",sheet):continue
        df=pd.read_excel(book,sheet_name=sheet,header=0,keep_default_na=False)
        df=df.iloc[df.iloc[:,0].astype(str).str.fullmatch(r"\d{8}").to_numpy()].copy()
        if df.empty:continue
        df["source_table"]=sheet;collected.append(df)
        columns=[c for c in df.columns[26:] if c!="source_table" and not str(c).startswith("Unnamed")]
        summaries.append(cell_summary(df,columns,["source_table"],source))
        food=df.iloc[:,[0,12,14,9,13]].copy();food.columns=["food_code","food_name","scientific_name","country_region","processing_code"]
        food.insert(0,"source_id",source);foods.append(food)
    joined=pd.concat(collected,ignore_index=True);assert joined.iloc[:,0].is_unique
    results[source]={"food_records":len(joined),"food_group_sheets":len(collected),
                     "basis":"Original component definitions, ratios and processing/fresh-dry conversion comments preserved"}
    save(pd.concat(summaries,ignore_index=True),"food_composition_component_summary")
    save(pd.concat(foods,ignore_index=True),"food_composition_food_inventory")
    RESULTS["food_composition"]=results


def crop_environment():
    summaries=[];climate=pd.read_excel(
        ROOT/"raw/DB021/climate.xlsx",sheet_name="NCT_2021_2022",keep_default_na=False)
    climate.columns=climate.columns.str.strip()
    summaries.append(cell_summary(climate,["Rain","Min_Temp","Max_Temp","Wind","Global_Radiation"],[],"DB021_climate"))
    growth=[];phenology=[]
    for cycle in [1,2,3]:
        p=ROOT/"raw/DB021"/f"banana_cycle_{cycle}.xlsx"
        g=pd.read_excel(p,sheet_name="C10",keep_default_na=False);g["cycle"]=cycle
        g["Treatment"]=g.Treatment.str.strip();growth.append(g)
        f=pd.read_excel(p,sheet_name="FLOWERING",keep_default_na=False);f["cycle"]=cycle
        f["Treatment"]=f.Treatment.str.strip();phenology.append(f)
    g=pd.concat(growth,ignore_index=True)
    fields=[c for c in ["Circ10","LAI","BAN_DM_g","Leaf_N_content","Leaf_C_content"] if c in g]
    summaries.append(cell_summary(g,fields,["cycle","Treatment"],"DB021_growth"))
    f=pd.concat(phenology,ignore_index=True)
    summaries.append(cell_summary(f,[c for c in ["WAP","NDM","NDD","C100","C10","ht","NF"] if c in f],
                                  ["cycle","Treatment"],"DB021_flowering"))
    for filename,sheet in [("Soil_N.xlsx","Soil_N"),("cover_crop.xlsx","cover_crop")]:
        df=pd.read_excel(ROOT/"raw/DB021"/filename,sheet_name=sheet,keep_default_na=False)
        df.columns=df.columns.str.strip();df["Treatment"]=df.Treatment.str.strip()
        fields=[c for c in df.columns if c not in {"Treatment","Block","Plot","Date","WAP","Location","Species_type"}]
        summaries.append(cell_summary(df,fields,["Treatment"],"DB021_"+sheet))
    save(pd.concat(summaries,ignore_index=True),"banana_growth_environment_summary")
    RESULTS["crop_environment"]={"climate_days":len(climate),"growth_rows":len(g),"plant_ids":g.Banana_ID.nunique(),
        "flowering_rows":len(f),"cycle3_missing_flowering_dates":int(f.loc[f.cycle==3,"Flowering_date"].astype(str).eq("").sum()),
        "limits":"Repeated plants/plots; treatment bundles differ. Climate/soil associations are exploratory, not causal food-health effects"}
    # NRCB workbook is a calculator, not a set of observed application trials.
    wb=openpyxl.load_workbook(workbook("DB012"),read_only=True,data_only=False)
    rows=[]
    for sheet in wb:
        formulas=[c for row in sheet for c in row if c.data_type=="f"]
        rows.append(dict(cultivar_sheet=sheet.title,formula_cells=len(formulas),
                         role="agronomic scenario calculator; cached outputs are not observed farmer use or food residues"))
    save(pd.DataFrame(rows),"banana_npk_calculator_structure")
    RESULTS["npk_calculator"]={"cultivar_sheets":len(rows),"formula_cells":sum(r["formula_cells"] for r in rows)}


def toxicity_references():
    summaries=[];coverage=[]
    for path in sorted((ROOT/"raw/DB028").glob("*.xlsx")):
        book=pd.ExcelFile(path)
        for sheet in book.sheet_names:
            if sheet=="Notes":continue
            df=pd.read_excel(book,sheet_name=sheet,keep_default_na=False)
            df.columns=[str(c).replace("."," ") for c in df.columns]
            keys=[c for c in ["Data Name","Data Type","Data Version","Species","Route","Sex","Lifestage","Assay","Endpoint","Response Unit"] if c in df]
            assert "Response" in df
            summary=cell_summary(df,["Response"],keys,"DB028")
            summary["file"]=path.name;summary["table"]=sheet;summaries.append(summary)
            coverage.append(dict(file=path.name,table=sheet,records=len(df),
                unique_record_ids=df["Record ID"].nunique() if "Record ID" in df else None))
    save(pd.concat(summaries,ignore_index=True),"ice_numeric_endpoint_summary")
    book=pd.ExcelFile(workbook("DB005"));ref=pd.read_excel(book,sheet_name="FLEX_SUM.ToxRefValues",keep_default_na=False)
    fields=[]
    for c in ref.columns:
        if str(c).endswith((".lowerValue",".upperValue",".Unit",".AssessmentBody")):
            counts=Counter(ref[c].map(status));fields.append(dict(field=c,records=len(ref),
                populated=len(ref)-counts["missing"],unqualified_numeric=counts["unqualified_numeric"],
                non_numeric_or_qualified=len(ref)-counts["missing"]-counts["unqualified_numeric"]))
    save(pd.DataFrame(fields),"oft_reference_value_field_coverage")
    human=pd.read_excel(book,sheet_name="END_STUDY_REC.HumanHealth",usecols=[1,4,6,8],keep_default_na=False)
    counts=human.groupby([human.columns[1],human.columns[2],human.columns[3]],dropna=False).size().reset_index(name="records")
    save(counts,"oft_human_health_endpoint_coverage")
    RESULTS["toxicity_references"]={"ice_tables":coverage,"oft_reference_rows":len(ref),"oft_human_health_study_rows":len(human),
        "limits":"Different species, routes, endpoints, data types, units and historical assessments remain separate; no universal toxicity average"}
    current=excel("DB054","version 2",header=1);current=current[current.LTKBID.astype(str).str.startswith("LT")]
    save(current.groupby("vDILI-Concern").size().reset_index(name="drug_records"),"drug_reference_dilirank_classes")
    RESULTS["drug_reference"]={"current_drug_records":len(current),"unique_ids":current.LTKBID.nunique(),
        "limits":"Drug liver-injury reference; no food-dose or farming-product outcome labels"}


def mixture_responses():
    archive=next((ROOT/"raw/DB001").glob("*.zip"))
    with zipfile.ZipFile(archive) as z:book=pd.ExcelFile(io.BytesIO(z.read(z.namelist()[0])))
    summaries=[];quality=[]
    for sheet in book.sheet_names[1:9]:
        df=pd.read_excel(book,sheet_name=sheet,keep_default_na=False)
        response=next(c for c in df if str(c).strip().upper()=="RESPONSE")
        df["response_numeric"]=df[response].map(numeric)
        df["concentration_numeric"]=df.Concentration.map(numeric)
        summary=df.groupby(["ID_Endpoint","ID_CODE","Unit"],dropna=False).agg(
            response_rows=(response,"size"),studies=("ID_STUDY","nunique"),
            dose_levels=("concentration_numeric","nunique"),minimum_dose=("concentration_numeric","min"),
            maximum_dose=("concentration_numeric","max"),minimum_response=("response_numeric","min"),
            median_response=("response_numeric","median"),maximum_response=("response_numeric","max")).reset_index()
        summary.insert(0,"source_sheet",sheet);summaries.append(summary)
        quality.append(dict(sheet=sheet,rows=len(df),missing_numeric_response=int(df.response_numeric.isna().sum()),
            missing_numeric_dose=int(df.concentration_numeric.isna().sum()),
            zero_dose_control_rows=int(df.concentration_numeric.eq(0).sum()),
            negative_dose_rows=int(df.concentration_numeric.lt(0).sum())))
    save(pd.concat(summaries,ignore_index=True),"panoramix_dose_response_coverage")
    save(pd.DataFrame(quality),"panoramix_response_quality")
    mixtures=excel("DB004","Mixtures_upload")
    check=mixtures.groupby("Barcode_mixture").agg(component_rows=("Barcode_parent","size"),
        summed_aliquot_volume=("Aliquot_Volume","sum"),stock_concentrations=("ALIQUOT_CONCENTRATION","nunique")).reset_index()
    save(check,"panoramix_toxcast_input_mixture_checks")
    RESULTS["mixture_responses"]={"raw_response_rows":sum(r["rows"] for r in quality),"assay_sheets":len(quality),
        "dose_response_groups":sum(len(d) for d in summaries),"quality":quality,
        "toxcast_input_mixtures":len(check),"limits":"Assay-specific response descriptors; not synergy, human-dose risk or compatibility verdicts"}


def product_sites():
    active=pd.read_csv(eda.table_path("epa_active_product_catalogue"),dtype=str,keep_default_na=False)
    active_ids=set(active.registration_id)
    def lines(name):
        with zipfile.ZipFile(ROOT/"raw/DB044"/name) as z:return z.read(z.namelist()[0]).decode("cp1252").splitlines()
    vocab=lines("sitename.zip");site_rows=pd.DataFrame([dict(site_code=s[:9],site_name=s[9:].strip()) for s in vocab])
    names=site_rows.groupby("site_code").site_name.agg(lambda s:" | ".join(sorted(set(s)))).to_dict()
    counts=Counter();candidates=[];unmapped=0;total=0
    terms=re.compile(r"\b(?:BANANAS?|APPLES?|TOMATO(?:ES)?|LETTUCE|CUCUMBERS?|STRAWBERR(?:Y|IES))\b",re.I)
    for line in lines("prodsite.zip"):
        assert len(line)==20
        registration,site=line[:11],line[11:]
        if registration not in active_ids:continue
        total+=1;counts[registration]+=1
        if site not in names:unmapped+=1;continue
        if terms.search(names[site]):candidates.append(dict(registration_id=registration,site_code=site,source_site_name=names[site]))
    save(pd.DataFrame([dict(registration_id=k,site_records=v) for k,v in counts.items()]),"epa_site_counts")
    save(pd.DataFrame(candidates),"epa_site_selected_crop_candidates")
    RESULTS["product_sites"]={"active_site_records":total,"active_products_with_sites":len(counts),
        "unmapped_site_records":unmapped,"selected_keyword_candidate_records":len(candidates),
        "limits":"Exported site associations/keyword candidates, not a current manufacturer-label usage or approval check"}


def prepared_metals():
    summaries=[]
    for substance in ["arsenic","cadmium"]:
        p=ROOT/"raw/DB096"/f"2024-04-23_Occurrence_of_{substance}_in_prepared_foods_of_BfR_MEAL_study.xlsx"
        df=pd.read_excel(p,sheet_name=substance.title(),keep_default_na=False)
        df=df[df.Unit=="mg/kg"].copy();df["substance"]=substance
        summaries.append(cell_summary(df,["1Result mLB","1Result UB","LOD","LOQ"],
            ["substance","Main food group","Unit"],"DB096"))
    save(pd.concat(summaries,ignore_index=True),"prepared_food_metals_group_distributions")
    RESULTS["prepared_metals"]={"food_pool_records_per_substance":869,
        "limits":"Composite prepared-food bounds retained; total arsenic not treated as inorganic arsenic; no crop-product attribution"}


def remaining_experiments():
    wb=openpyxl.load_workbook(workbook("DB079"),read_only=True,data_only=True)
    records=[]
    for name in ["Treatment 1","Treatment 2","Control"]:
        rows=list(wb[name].values)
        starts=[i for i,r in enumerate(rows) if str(r[0]).startswith("System ") or r[0]=="Control"]
        for start in starts:
            system=str(rows[start][0]);date=None
            for column in range(4,len(rows[start])):
                if isinstance(rows[start][column],eda.datetime):date=rows[start][column]
                assert date is not None
                for row in rows[start+2:start+11]:
                    if not row[0]:continue
                    value=row[column]
                    records.append(dict(treatment=name,system=system,date=date.date().isoformat(),
                        phase=str(rows[start+1][column] or "not stated").strip(),
                        nutrient=row[0],source_chemical_basis=str(row[1] or ""),
                        source_dilution_cell=str(row[2] or ""),target_original=row[3],
                        unit="mg/L" if row[0]!="EC" else "EC; source unit not specified here",
                        result_original=value,result_numeric=numeric(value)))
    df=pd.DataFrame(records);save(df,"lettuce_solution_results_long")
    summaries=cell_summary(df,["result_original"],["treatment","system","nutrient","source_chemical_basis","unit"],"DB079")
    save(summaries,"lettuce_solution_summary")
    pairs=df[df.phase.isin(["Pre dose","Post dose"])].pivot(
        index=["treatment","system","date","nutrient","source_chemical_basis","unit"],
        columns="phase",values="result_numeric").reset_index()
    pairs=pairs.dropna(subset=["Pre dose","Post dose"])
    pairs["post_minus_pre"]=pairs["Post dose"]-pairs["Pre dose"]
    save(pairs,"lettuce_solution_paired_dose_changes")
    economics=wb["Econimic analysis"]
    claims=[dict(excel_row=r,measure=economics.cell(r,1).value,
                 treatment2_mean_original=economics.cell(r,4).value,
                 treatment1_mean_original=economics.cell(r,5).value,
                 source_test=economics.cell(r,6).value,source_p_value=economics.cell(r,8).value,
                 role="published calculation; original test not revalidated; clustering matters") for r in [3,4]]
    save(pd.DataFrame(claims),"lettuce_source_economic_calculations");wb.close()
    dm=pd.read_excel(ROOT/"raw/DB021/banana_cycle_1.xlsx",sheet_name="DM_ratio",keep_default_na=False)
    dm["Treatment"]=dm.Treatment.str.strip()
    save(cell_summary(dm,list(dm.columns[5:]),["Treatment"],"DB021_DM_ratio"),"banana_dry_matter_summary")
    management=pd.read_excel(ROOT/"raw/DB021/management.xlsx",sheet_name="farming_practices",header=1,keep_default_na=False)
    management=management.rename(columns={management.columns[0]:"date"})
    events=management.melt(id_vars="date",var_name="treatment",value_name="source_practice")
    events=events[events.source_practice.astype(str).str.strip().ne("")]
    save(events,"banana_management_events")
    save(events.groupby(["treatment","source_practice"]).size().reset_index(name="event_records"),"banana_management_event_counts")
    proc=excel("DB040","ProcStudies Evaluation")
    save(proc.groupby(["PF Acceptable?","PF < or PF > ?","pre-harvest treatment","post-harvest treatment","spiked samples"],dropna=False).size().reset_index(name="study_rows"),
         "processing_individual_evaluation_flags")
    save(cell_summary(proc,["Individual PF"],["PF Acceptable?","PF < or PF > ?"],"DB040"),
         "processing_individual_factor_summary")
    RESULTS["remaining_experiments"]={"lettuce_solution_cells":len(df),"paired_pre_post_cells":len(pairs),
        "banana_dry_matter_plants":len(dm),"management_event_records":len(events),
        "processing_individual_rows":len(proc),"processing_study_reference_labels":proc["Study Reference"].nunique(),
        "limits":"Solution nutrients are not edible tissue residues. EC units are unresolved and dilution cells include source Excel time coercions. Economic sheet claims remain source calculations, not validated independent-plant tests."}


def reference_structure():
    # Count endpoint entities separately from flattened export rows.
    book=pd.ExcelFile(workbook("DB005"));rows=[]
    for sheet in book.sheet_names:
        columns=list(pd.read_excel(book,sheet_name=sheet,nrows=0).columns)
        selected=[c for c in columns if c in ["Document UUID","Parent UUID","Definition"]]
        if not selected:continue
        df=pd.read_excel(book,sheet_name=sheet,usecols=selected,keep_default_na=False)
        rows.append(dict(table=sheet,export_rows=len(df),
            distinct_document_uuids=df["Document UUID"].nunique() if "Document UUID" in df else None,
            distinct_parent_uuids=df["Parent UUID"].nunique() if "Parent UUID" in df else None,
            exact_duplicate_selected_keys=int(df.duplicated().sum()),
            role="flattened reference/study entities; export rows are not independent studies or people"))
    save(pd.DataFrame(rows),"oft_entity_repetition_audit")
    # Recipe/calculation helpers are kept separate from composition observations.
    yield_frame=excel("DB067","07 Yield factors, sing_ing")
    yf=yield_frame[yield_frame.iloc[:,0].astype(str).str.fullmatch(r"\d{2}_\d+")]
    save(cell_summary(yf,[yf.columns[3]],[],"DB067_yield_factors"),"wafct_yield_factor_summary")
    ret=excel("DB067","08 Retention factors")
    ret=ret[ret.iloc[:,1].astype(str).str.strip().ne("")].iloc[1:]
    save(cell_summary(ret,list(ret.columns[4:]),[],"DB067_retention_factors"),"wafct_retention_factor_summary")
    recipes=excel("DB067","09 Mixed dishes")
    recipe_headers=recipes[recipes.iloc[:,0].map(numeric).notna()]
    save(recipe_headers,"wafct_recipe_headers")
    RESULTS["reference_structure"]={"oft_entity_tables":rows,"wafct_yield_factor_rows":len(yf),
        "wafct_retention_rows":len(ret),"wafct_recipe_headers":len(recipe_headers),
        "limits":"Reference, calculation, mapping and alternative-view tables receive structural/coverage EDA; they are not pooled with independent experiments"}


def access_flavonoids():
    if ACCESS_PACKAGE_PATH:
        sys.path.insert(0,str(ACCESS_PACKAGE_PATH))
    from access_parser import AccessParser
    import access_parser.access_parser as reader
    # The pinned reader incorrectly resolves primary-key IDs through column
    # positions. DATA_SRC has column ID 9 at position 0 after a source edit.
    # Correct only that metadata lookup; retain the upstream row decoder.
    original=reader.AccessTable._get_table_columns
    source=textwrap.dedent(inspect.getsource(original))
    old="column_dict[col.col_id].col_name_str"
    assert source.count(old)==1,"Recheck adapter against the installed reader"
    source=source.replace(old,"next(c.col_name_str for c in columns if c.column_id == col.col_id)")
    scope=dict(original.__globals__)
    exec(compile(source,"<access-parser primary-key metadata adapter>","exec"),scope)
    reader.AccessTable._get_table_columns=scope["_get_table_columns"]
    database=AccessParser(str(ROOT/"raw/DB068/Flav_R03-3.accdb"))
    exports=[];frames={}
    try:
        for name in database.catalog:
            if name.startswith(("MSys","~","f_")):continue
            metadata=database.get_table(name)
            table=database.parse_table(name)
            lengths={len(v) for v in table.values()};assert len(lengths)==1,(name,lengths)
            df=pd.DataFrame(table)
            expected=metadata.table_header.number_of_rows
            assert len(df)==expected,(name,len(df),expected)
            safe=re.sub(r"[^A-Za-z0-9_]","_",name).lower()
            save(df,"flavonoid_table_"+safe);frames[name]=df
            exports.append(dict(table=name,records=len(df),source_header_rows=expected,
                columns=len(df.columns),output_table="flavonoid_table_"+safe))
    finally:
        reader.AccessTable._get_table_columns=original
    assert exports
    foods=frames["FOOD_DES"];nutrients=frames["NUTR_DEF"];values=frames["FLAV_DAT"]
    assert foods.NDB_No.is_unique and nutrients.Nutr_no.is_unique
    linked=values.merge(foods,on="NDB_No",how="left",validate="many_to_one",indicator=True)
    assert linked._merge.eq("both").all();linked=linked.drop(columns="_merge")
    linked=linked.merge(nutrients,on="Nutr_no",how="left",validate="many_to_one",indicator=True)
    assert linked._merge.eq("both").all()
    save(cell_summary(linked,["Flav_Val"],["Flav_Class","Nutrient name","Unit"],"DB068"),
         "flavonoid_component_summary")
    individual=frames["FLAV_IND"]
    save(individual.groupby(["Method","Rptd_Units","Fresh Dry_Wt","LT"],dropna=False).size().reset_index(name="records"),
         "flavonoid_individual_method_coverage")
    save(pd.DataFrame(exports),"flavonoid_table_inventory")
    RESULTS["flavonoids"]={"tables":exports,"food_description_rows":len(foods),
        "foods_with_summary_values":values.NDB_No.nunique(),"summary_values":len(values),
        "individual_values":len(individual),"reader":"access-parser 0.0.6 with documented primary-key-ID metadata correction; upstream row decoder unchanged; every table count reconciled to source header",
        "excluded_objects":"MSys system objects and one f_ Access UI attachment, not scientific tables",
        "limits":"Source tables remain distinct; measured, calculated, converted and summary values must not be pooled as independent observations"}


def reference_documents():
    rows=[]
    for source in ["DB044","DB085","DB097"]:
        for p in (ROOT/"raw"/source).glob("*.pdf"):
            doc=PdfReader(p);texts=[page.extract_text() or "" for page in doc.pages]
            rows.append(dict(source_id=source,file=p.name,pages=len(doc.pages),
                extractable_characters=sum(map(len,texts)),role="published reference/report; not individual analytical observations"))
    # Kept with structural profiles, never counted as scientific sample rows.
    path=eda.table_path("eda_reference_documents")
    pd.DataFrame(rows).to_csv(path,index=False,encoding="utf-8-sig")
    RESULTS["reference_documents"]={"documents":rows}


def patulin_report():
    # Explicit transcription of published aggregate Table 3, PDF page 12.
    # No sample-level records are reconstructed from category summaries.
    rows=[
        ("NFC juice",231,168,"<LOR","532",32,33,"leaf"),
        ("NFC cloudy juice",181,128,"<LOR","532",35,37,"subset of NFC juice"),
        ("Reconstituted juice",18,6,"<LOR","44",4.3,7.6,"leaf"),
        ("Fresh juice",10,1,"<LOR","15",1.5,6.0,"leaf"),
        ("All juice",259,175,"<LOR","532",29,30,"subtotal"),
        ("Apple puree",5,5,"6.2","14",9.2,9.2,"leaf"),
        ("Apple sauce",4,1,"<LOR","21",5.3,9.0,"leaf"),
        ("Canned apple",3,3,"6","13",8.8,8.8,"leaf"),
        ("Dried apple",4,0,"<LOR","<LOR",0.0,5.0,"leaf"),
        ("Infant/small-child products: apple main ingredient",14,4,"<LOR","15",3.1,6.6,"leaf"),
        ("Infant/small-child products: apple sole ingredient",10,5,"<LOR","12",4.6,7.1,"leaf"),
    ]
    df=pd.DataFrame(rows,columns=["category","samples","detections","minimum_original","maximum_original",
                                 "mean_LB_ug_kg","mean_UB_ug_kg","hierarchy"])
    df["source_id"]="DB085";df["source_table"]="Table 3";df["PDF_page"]=12;df["LOR_ug_kg"]=5.0
    leaf=df[df.hierarchy=="leaf"]
    assert leaf.samples.sum()==299 and leaf.detections.sum()==193
    assert df.mean_LB_ug_kg.le(df.mean_UB_ug_kg).all()
    document=PdfReader(next((ROOT/"raw/DB085").glob("*.pdf")))
    assert "NFC juice 231 168" in document.pages[11].extract_text()
    save(df,"patulin_published_category_summary")
    RESULTS["patulin_report"]={"published_samples":299,"published_detections_above_LOR":193,
        "LOR_ug_kg":5,"maximum_reported_ug_kg":532,"source_table_pdf_page":12,
        "table_narrative_disagreement":"Page 10 swaps cloudy-juice LB/UB values; Table 3 page 12 gives LB35/UB37; table values retained",
        "limits":"Australian 2021-22 targeted category summaries in a 2023 report; overlapping subtotal/subset rows excluded from total. Report's dietary-risk conclusion is population/scenario-specific, not a farming-product interaction finding"}


GROUPS={"tds_history":tds_history,"pfas":pfas,"exposome":exposures,"food_contact":food_contact,
        "food_composition":food_composition,"crop_environment":crop_environment,
        "toxicity_references":toxicity_references,"mixture_responses":mixture_responses,
        "product_sites":product_sites,"prepared_metals":prepared_metals,
        "remaining_experiments":remaining_experiments,"reference_structure":reference_structure,
        "flavonoids":access_flavonoids,"reference_documents":reference_documents,"patulin_report":patulin_report}


def main():
    global ACCESS_PACKAGE_PATH
    parser=argparse.ArgumentParser();parser.add_argument("--only",nargs="+",choices=list(GROUPS))
    parser.add_argument("--access-package-path",type=Path);args=parser.parse_args()
    ACCESS_PACKAGE_PATH=args.access_package_path
    eda.METADATA.mkdir(parents=True,exist_ok=True)
    metrics_path=eda.METADATA/"complete_metrics.json"
    if args.only and metrics_path.exists():RESULTS.update(json.loads(metrics_path.read_text(encoding="utf-8")))
    manifest=list(csv.DictReader((eda.ACQUISITION/"acquisition_manifest.csv").open(encoding="utf-8-sig")))
    acquired=[r for r in manifest if r["status"]=="acquired"]
    for r in acquired:assert hashlib.sha256((ROOT.parent/r["local_file"]).read_bytes()).hexdigest()==r["sha256"]
    error_path=eda.table_path("eda_analysis_errors")
    errors=[]
    if args.only and error_path.exists():
        # Preserve unresolved errors from groups not being retried.
        previous=pd.read_csv(error_path,keep_default_na=False)
        errors=[r for r in previous.to_dict("records") if r["analysis"] not in args.only]
    for name,function in GROUPS.items():
        if args.only and name not in args.only:continue
        print("Analyzing",name,flush=True)
        RESULTS.pop(name,None)
        try:function()
        except Exception as error:
            RESULTS.pop(name,None)
            errors.append(dict(analysis=name,error_type=type(error).__name__,error=str(error)))
            print("FAILED",name,type(error).__name__,str(error),flush=True)
        metrics_path.write_text(json.dumps(RESULTS,indent=2,ensure_ascii=False,default=eda.scalar),encoding="utf-8")
    save(pd.DataFrame(errors,columns=["analysis","error_type","error"]),"eda_analysis_errors")
    print(json.dumps({"completed_groups":list(RESULTS),"errors":errors},default=eda.scalar),flush=True)
    if errors:raise SystemExit(1)


if __name__=="__main__":main()
