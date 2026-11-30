"""Reconcile acquired-file EDA coverage and export the complete-batch workbook.

Run after eda.py and complete_eda.py. No source downloads are changed.
"""
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import re

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import eda
import complete_eda

ROOT=eda.ROOT
OUT=eda.OUT
REPORT="docs/research/reports/EDA_COMPLETE_2026-11-30.md"

STREAMS={
    "DB001":("Mixture response experiments","mixture_responses","mixtures/panoramix_dose_response_coverage.csv"),
    "DB004":("Mixture design and chemical identity","mixture_responses","mixtures/panoramix_toxcast_input_mixture_checks.csv"),
    "DB005":("Toxicity reference and study entities","toxicity_references","health/oft_entity_repetition_audit.csv"),
    "DB012":("Banana agronomic calculator","crop_environment","crops/banana_npk_calculator_structure.csv"),
    "DB021":("Banana growth, environment and management","remaining_experiments","crops/banana_growth_environment_summary.csv"),
    "DB028":("ADME and toxicity endpoints","toxicity_references","health/ice_numeric_endpoint_summary.csv"),
    "DB040":("Residue processing","remaining_experiments","processing/processing_individual_evaluation_flags.csv"),
    "DB044":("Pesticide products, identities and crop sites","product_sites","products/epa_site_selected_crop_candidates.csv"),
    "DB054":("Drug liver-injury reference","drug_reference","health/drug_reference_dilirank_classes.csv"),
    "DB057":("Historical total-diet monitoring","tds_history","residues/tds_archive_file_quality.csv"),
    "DB058":("PFAS food monitoring","pfas","residues/pfas_2024_results_long.csv"),
    "DB060":("Human biomarker summaries and metabolites","exposome","health/exposome_biomarker_unit_summary.csv"),
    "DB066":("Phytate and food composition","food_composition","composition/food_composition_component_summary.csv"),
    "DB067":("West African food composition and recipe context","reference_structure","composition/wafct_retention_factor_summary.csv"),
    "DB068":("Flavonoid composition and study values","flavonoids","composition/flavonoid_table_inventory.csv"),
    "DB070":("UK food composition","food_composition","composition/food_composition_component_summary.csv"),
    "DB079":("Lettuce growth and nutrient-solution dosing","remaining_experiments","crops/lettuce_solution_summary.csv"),
    "DB085":("Published apple-patulin survey aggregates","patulin_report","residues/patulin_published_category_summary.csv"),
    "DB086":("Food-contact migration chemical identifiers","food_contact","products/food_contact_identity_overlap.csv"),
    "DB087":("Food-contact chemical inventory","food_contact","products/food_contact_source_flags.csv"),
    "DB090":("UK food residue monitoring","uk_2025","residues/uk_2025_food_coverage.csv"),
    "DB096":("Prepared-food metal occurrence","prepared_metals","residues/prepared_food_metals_group_distributions.csv"),
    "DB097":("FDA food residue monitoring","fda","residues/fda_original_food_sample_portions.csv"),
    "DB098":("Canadian food residue monitoring","canada","residues/canada_crop_summary.csv"),
    "DB099":("California produce residue monitoring","california","residues/california_crop_summary.csv"),
    "DB101":("Taiwan fertiliser declarations","fertilizers","products/taiwan_fertilizer_component_coverage.csv"),
    "DB102":("Plant and matrix dissipation","dissipation","persistence/dissipation_plant_matrix_coverage.csv"),
}


def read(name):
    return pd.read_csv(eda.table_path(name),keep_default_na=False)


def add_access_profiles(expanded,baseline):
    inventory=read("table_inventory");columns=read("column_profiles");files=read("file_coverage")
    inventory=inventory[inventory.source_id!="DB068"].copy()
    columns=columns[columns.source_id!="DB068"].copy()
    tables=[];profiles=[]
    for item in expanded["flavonoids"]["tables"]:
        frame=read(item["output_table"])
        assert len(frame)==item["source_header_rows"]
        common=dict(source_id="DB068",file="Flav_R03-3.accdb",table=item["table"])
        tables.append(dict(**common,nonempty_rows_including_candidate_header=len(frame)+1,
            columns_scanned=len(frame.columns),encoding="Access; upstream pure-Python row decoder",
            notes="Rows reconciled with Access table header; primary-key-ID metadata correction documented"))
        for position,column in enumerate(frame.columns,1):
            numeric=pd.to_numeric(frame[column],errors="coerce")
            occupied=frame[column].astype(str).str.strip().ne("")
            profiles.append(dict(**common,column_position=position,candidate_header=column,body_rows=len(frame),
                nonblank=int(occupied.sum()),blank=int((~occupied).sum()),numeric_cells=int(numeric.notna().sum()),
                numeric_min=numeric.min(),numeric_max=numeric.max()))
    inventory=pd.concat([inventory,pd.DataFrame(tables)],ignore_index=True)
    columns=pd.concat([columns,pd.DataFrame(profiles)],ignore_index=True)
    files.loc[files.source_id=="DB068","status"]="profiled; all 10 scientific/reference tables reconciled to source row counts"
    eda.save(inventory,"table_inventory");eda.save(columns,"column_profiles");eda.save(files,"file_coverage")
    baseline["batch"]["tables"]=len(inventory);baseline["batch"]["unsupported"]=[]
    (eda.METADATA/"metrics.json").write_text(json.dumps(baseline,indent=2,default=eda.scalar),encoding="utf-8")
    return inventory,files


def role(source,table):
    t=table.lower()
    if any(word in t for word in ["read_me","readme","read me","notes","contents","dictionary","copyright","introduction","biblio","references","legal","about"]):
        return "documentation or reference metadata"
    if source=="DB004":return "experimental input design or chemical identity; no outcome observations"
    if source=="DB005":return "flattened study/reference entities; repetition and coverage audited"
    if source=="DB012":return "agronomic scenario calculator; not observed applications"
    if source=="DB054":return "drug reference release; latest analysed, previous version not pooled"
    if source=="DB090":return "monitoring sample details" if "bna" in t else "summary, analytical scope or reference layout; reconciled where applicable"
    if source=="DB067":
        if "nv_stat" in t or "nv_sum_39" in t:return "alternative/statistical view of shared food records; not independent observations"
        if any(s in t for s in ["yield","retention","mixed dishes"]):return "food calculation context or recipe reference"
    if source=="DB068":return "food composition summary/individual values" if table in {"FLAV_DAT","FLAV_IND","Nut_Val_CR"} else "identity, source or alternative food reference"
    if source=="DB079" and "econ" in t:return "published economic calculations; source inferential claims not revalidated"
    if source=="DB021" and table in {"TREATMENT","farming_practices"}:return "treatment definition or dated management events"
    if source=="DB040" and "median" in t:return "aggregated processing factors; not independent of individual studies"
    if source in {"DB086","DB087"}:return "chemical identity/use/hazard inventory; no measured migration concentrations"
    if source=="DB060":return "published biomarker aggregate/subgroup records" if "concentration" in t else "chemical/metabolite reference"
    if source=="DB066" and not re.match(r"\d{2} ",table):return "composition definitions or bibliographic mapping"
    return "source-specific data or lookup; descriptive and structural EDA, no pooled causal inference"


def completion(manifest,inventory,files,metrics):
    expected=set(complete_eda.GROUPS)
    assert expected.issubset(metrics),"Missing completed analysis groups: "+str(expected-set(metrics))
    errors=read("eda_analysis_errors");assert errors.empty,errors.to_dict("records")
    rows=[]
    for record in manifest.to_dict("records"):
        source=record["source_id"];stream,group,artifact=STREAMS[source]
        assert group in metrics,(source,"missing completed analysis",group)
        path=ROOT.parent/record["local_file"]
        assert hashlib.sha256(path.read_bytes()).hexdigest()==record["sha256"],path
        assert (OUT/"tables"/artifact).exists(),artifact
        profiles=files[(files.source_id==source)&(files.file==path.name)]
        assert len(profiles)==1,(source,path.name)
        count=inventory[(inventory.source_id==source)&inventory.file.str.split("::").str[0].eq(path.name)].shape[0]
        rows.append(dict(source_id=source,file=path.name,local_file=record["local_file"],sha256=record["sha256"],
            stream=stream,status="complete_first_pass",profiled_tables=count,
            role="tabular data/reference" if count else "reference/report/metadata; not counted as sample rows",
            analysis_group=group,output_table="EDA/tables/"+artifact,
            source_url=record["url"] or record["landing_url"],
            limits="Role-appropriate EDA; not every possible hypothesis, causal effect or risk assessment"))
    file_matrix=pd.DataFrame(rows);eda.save(file_matrix,"eda_file_completion")
    table_matrix=inventory.copy()
    table_matrix["role"]=[role(s,t) for s,t in zip(inventory.source_id,inventory.table)]
    table_matrix["status"]="complete_first_pass"
    table_matrix["analysis_output"]=["EDA/tables/"+STREAMS[s][2] for s in inventory.source_id]
    table_matrix["structural_profile"]="EDA/tables/profiles/column_profiles.csv"
    eda.save(table_matrix,"eda_table_completion")
    assert len(file_matrix)==52 and file_matrix.source_id.nunique()==27
    return file_matrix,table_matrix


def crop_candidates():
    sources=[("California monitoring","california_crop_summary","commodity"),
        ("Canada monitoring","canada_crop_summary","product"),
        ("UK monitoring","uk_2025_food_coverage","food"),
        ("FDA food portions","fda_original_food_sample_portions","product"),
        ("Processing factors","processing_crop_coverage","Raw Primary Commodity"),
        ("Dissipation matrices","dissipation_plant_matrix_coverage","plant name"),
        ("Food composition","food_composition_food_inventory","food_name"),
        ("EPA product-site associations","epa_site_selected_crop_candidates","source_site_name")]
    patterns={"banana":r"\bbanana", "apple":r"\bapple", "tomato":r"\btomato", "lettuce":r"\blettuce",
              "cucumber":r"\bcucumber", "strawberry":r"\bstrawberr"}
    rows=[]
    for source,name,column in sources:
        df=read(name)
        for crop,pattern in patterns.items():
            matched=df[df[column].astype(str).str.contains(pattern,case=False,regex=True)]
            rows.append(dict(crop_candidate=crop,stream=source,matched_rows=len(matched),
                distinct_source_labels=matched[column].nunique(),
                example_original_labels=" | ".join(sorted(matched[column].astype(str).unique())[:12]),
                interpretation="keyword retrieval only; original labels may include juices, processed foods or compound names; manually review before crop/matrix mapping"))
    frame=pd.DataFrame(rows);eda.save(frame,"crop_source_candidate_coverage")
    return frame


def figures(base,expanded):
    eda.FIGURES.mkdir(exist_ok=True,parents=True)
    processing=base["processing"]
    fig,ax=plt.subplots(figsize=(7,4))
    values=[processing["below_one"],processing["equal_one"],processing["above_one"]]
    bars=ax.bar(["Below 1","Equal to 1","Above 1"],values,color=["#337c99","#999999","#d67b32"])
    ax.bar_label(bars);ax.set_ylabel("Reliable, unqualified median PF records")
    ax.set_title("Processing factors vary by chemical, commodity and process")
    fig.text(.05,.02,"2,132 records; concentration ratios, not dose or health-risk estimates.",fontsize=9)
    fig.tight_layout(rect=(0,.06,1,1));fig.savefig(eda.FIGURES/"processing_factor_directions.png",dpi=180);plt.close(fig)
    df=read("lettuce_solution_results_long")
    df=df[(df.nutrient=="Nitrate")&(df.system=="System 1")&df.phase.isin(["Pre dose","not stated"])]
    fig,ax=plt.subplots(figsize=(8,4))
    for treatment,part in df.groupby("treatment"):
        part=part.sort_values("date").copy();part["date"]=pd.to_datetime(part.date)
        days=(part.date-part.date.min()).dt.days
        ax.plot(days,pd.to_numeric(part.result_numeric),marker="o",label=treatment)
    ax.set(xlabel="Days since first recorded date within each series",ylabel="Solution nitrate-N (mg/L)",
           title="Lettuce: separate nutrient-solution series")
    ax.legend();fig.text(.03,.02,"One system per treatment shown; different calendar windows. Not edible-tissue residues or human risk.",fontsize=8)
    fig.tight_layout(rect=(0,.06,1,1));fig.savefig(eda.FIGURES/"lettuce_solution_nitrate_series.png",dpi=180);plt.close(fig)


def workbook_export(file_matrix,table_matrix,crops,base,expanded):
    artifacts=[]
    for p in sorted(eda.TABLES.rglob("*.csv")):
        if p.name=="eda_artifact_index.csv":continue
        df=pd.read_csv(p,keep_default_na=False)
        artifacts.append(dict(category=p.parent.name,file=p.name,rows=len(df),columns=len(df.columns),
            path=p.relative_to(ROOT.parent).as_posix(),role="derived EDA; source-specific units and limits apply"))
    artifacts=pd.DataFrame(artifacts);eda.save(artifacts,"eda_artifact_index")
    sheets={"Files completed":file_matrix,"Tables completed":table_matrix,"Artifact index":artifacts,
        "Crop candidates":crops}
    selections={"Products":"epa_ingredient_summary","Fertiliser components":"taiwan_fertilizer_component_coverage",
        "California crops":"california_crop_summary","Canada crops":"canada_crop_summary",
        "UK foods":"uk_2025_food_coverage","CA observed pairs":"california_residue_pairs",
        "FDA observed pairs":"fda_residue_pairs","TDS file quality":"tds_archive_file_quality",
        "PFAS numeric and traces":"pfas_2024_reported_numeric_results","Patulin categories":"patulin_published_category_summary",
        "Processing evaluations":"processing_individual_evaluation_flags","Processing directions":"processing_crop_coverage",
        "Dissipation coverage":"dissipation_plant_matrix_coverage","Banana harvest":"banana_harvest_by_cycle_treatment",
        "Banana environment":"banana_growth_environment_summary","Banana management":"banana_management_event_counts",
        "Lettuce systems":"lettuce_harvest_by_system","Lettuce solutions":"lettuce_solution_summary",
        "Mixture assays":"panoramix_model_endpoint_coverage","Mixture response quality":"panoramix_response_quality",
        "ICE endpoints":"ice_endpoint_coverage","OFT entity audit":"oft_entity_repetition_audit",
        "OFT reference fields":"oft_reference_value_field_coverage","Human biomarker matrices":"exposome_biospecimen_coverage",
        "Food components":"food_composition_component_summary","Flavonoid tables":"flavonoid_table_inventory",
        "Drug reference":"drug_reference_dilirank_classes","Metal food groups":"prepared_food_metals_group_distributions"}
    sheets.update({title:read(name) for title,name in selections.items()})
    instructions=pd.DataFrame([
        {"item":"Scope","meaning":"First comprehensive descriptive/structural EDA of 52 acquired files / 27 sources; raw files unchanged"},
        {"item":"Completion","meaning":"Role-appropriate first pass; every possible correlation, causal effect or health model is not implied"},
        {"item":"Samples","meaning":"Rows, studies, samples, portions, food pools, plants and reference entities have different denominators"},
        {"item":"Health interpretation","meaning":"Residue co-occurrence and biological activity do not establish a toxic interaction or quantify disease probability"},
        {"item":"Provisional defaults","meaning":"Manufacturer composition and online/video usage scenarios remain agreed next inputs; not measured farmer averages"},
        {"item":"Full outputs","meaning":"Long-form and larger data stay in CSV; Artifact index locates every derived table"},
        {"item":"Report","meaning":REPORT},
    ])
    path=eda.WORKBOOKS/"complete_eda_summary.xlsx"
    with pd.ExcelWriter(path,engine="openpyxl") as writer:
        for title,df in {"Read first":instructions,**sheets}.items():
            assert len(df)<1048575 and len(title)<=31
            df.to_excel(writer,sheet_name=title,index=False)
            ws=writer.sheets[title];ws.freeze_panes="A2";ws.auto_filter.ref=ws.dimensions
            for col in ws.iter_cols(min_row=1,max_row=1):
                ws.column_dimensions[col[0].column_letter].width=min(52,max(15,len(str(col[0].value))+2))
        for title,column,target_column in [("Files completed","output_table",None),("Artifact index","path",None)]:
            ws=writer.sheets[title];header=[c.value for c in ws[1]];position=header.index(column)+1
            for row in range(2,ws.max_row+1):
                c=ws.cell(row,position);c.hyperlink="../../"+str(c.value);c.style="Hyperlink"
    return artifacts,len(sheets)+1


def main():
    base=json.loads((eda.METADATA/"metrics.json").read_text(encoding="utf-8"))
    expanded=json.loads((eda.METADATA/"complete_metrics.json").read_text(encoding="utf-8"))
    inventory,files=add_access_profiles(expanded,base)
    manifest=pd.read_csv(eda.ACQUISITION/"acquisition_manifest.csv",keep_default_na=False)
    acquired=manifest[manifest.status=="acquired"]
    current={**base,**expanded}
    file_matrix,table_matrix=completion(acquired,inventory,files,current)
    crops=crop_candidates();figures(base,expanded)
    artifacts,sheets=workbook_export(file_matrix,table_matrix,crops,base,expanded)
    environment={"python":platform.python_version(),"packages":{},
        "access_reader":"access-parser 0.0.6, construct 2.10.70, tabulate 0.9.0; isolated temporary installation; install pinned requirements for durable reproduction",
        "access_adapter":"primary-key metadata uses column ID, not position; source header row counts checked for all 10 tables"}
    for package in ["pandas","numpy","openpyxl","matplotlib","pypdf"]:
        environment["packages"][package]=importlib.metadata.version(package)
    (eda.METADATA/"complete_environment.json").write_text(json.dumps(environment,indent=2),encoding="utf-8")
    counts=dict(acquired_files=len(file_matrix),source_ids=file_matrix.source_id.nunique(),
        structural_tables=len(table_matrix),tabular_files=int(file_matrix.profiled_tables.gt(0).sum()),
        references_or_metadata=int(file_matrix.profiled_tables.eq(0).sum()),derived_csv_files=len(artifacts)+1,
        workbook_sheets=sheets,raw_sha256_verified=len(file_matrix),analysis_groups=len(complete_eda.GROUPS))
    (eda.METADATA/"completion.json").write_text(json.dumps(counts,indent=2),encoding="utf-8")
    print(json.dumps(counts),flush=True)


if __name__=="__main__":main()
