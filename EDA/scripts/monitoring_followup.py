"""Continue EDA: source reporting states, origin contrasts and full identity links.

Consumes the completed raw_fruit_eda.py outputs; does not rerun or overwrite
earlier clustering. --sample validates representative cohorts before a full run.
"""
import argparse
import hashlib
import json
import time

import numpy as np
import pandas as pd
from scipy import stats
from threadpoolctl import threadpool_limits

import raw_fruit_eda as base

eda = base.eda
previous = base.previous
OUT = eda.TABLES/'monitoring_followup'
FIGURES = eda.FIGURES/'monitoring_followup'
SOURCE = eda.TABLES/'raw_fruit'
SEED = base.SEED


def save(frame,name):
    OUT.mkdir(parents=True,exist_ok=True)
    frame.to_csv(OUT/(name+'.csv'),index=False,encoding='utf-8-sig')


def read(name):
    return pd.read_csv(SOURCE/(name+'.csv'),keep_default_na=False)


def load_inputs():
    validation=json.loads((SOURCE/'validation.json').read_text(encoding='utf-8'))
    assert validation['validation_status']=='passed'
    target=read('target_records');samples=read('sample_metadata');audit=read('source_record_decisions')
    assert not target.duplicated(base.KEY).any()
    assert not samples.duplicated(['programme','sample_key']).any()
    assert target.concentration_mg_kg.gt(0).all()
    provenance=[]
    for name in ['target_records','sample_metadata','source_record_decisions','identity_coverage',
                 'cluster_selections','cluster_assignments']:
        p=SOURCE/(name+'.csv')
        provenance.append(dict(file=str(p.relative_to(eda.PROJECT_ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
    save(pd.DataFrame(provenance),'input_hashes')
    return target,samples,audit


def reporting_states(target,samples,audit):
    keys=['programme','sample_key']
    # These are counts of observed records, never zero-imputed concentrations.
    excluded_markers=audit.source_state.isin(['NON-DETECT marker','screen summary; not concentration','no_detection_above_RL'])
    named=audit[~excluded_markers]
    counts=named.groupby(keys).chemical.nunique().rename('reported_named_analytes')
    exact=target.groupby(keys).chemical.nunique().rename('exact_positive_analytes')
    trace=audit[audit.source_state.str.contains('trace=T',regex=False)].groupby(keys).size().rename('trace_rows')
    markers=audit[audit.source_state.isin(['NON-DETECT marker','no_detection_above_RL'])].groupby(keys).size().rename('nondetect_marker_rows')
    frame=samples.merge(counts.reset_index(),on=keys,how='left',validate='one_to_one')
    for count in [exact,trace,markers]:frame=frame.merge(count.reset_index(),on=keys,how='left',validate='one_to_one')
    count_cols=['reported_named_analytes','exact_positive_analytes','trace_rows','nondetect_marker_rows']
    frame[count_cols]=frame[count_cols].fillna(0).astype(int)
    assert frame.exact_positive_analytes.le(frame.reported_named_analytes).all()
    frame['generic_positive_without_named']=False
    frame['source_result_missing']=False
    fda=previous.prior('fda_original_food_sample_portions').set_index('portion_key')
    # The acquired FDA dictionary defines 000 as no residue found for an
    # analysis. This does not mean every chemical was tested or equals zero.
    source=eda.zip_table('DB097','SampleData2024.zip','SampleData2024.txt',sep='\t',dtype=str,
        keep_default_na=False,encoding='cp1252')
    source=source[source.PAC.eq('04004A') & source.Type.eq('O')].copy()
    source['sample_key']=source[['SplNo','SubNo','Portion','Type']].agg('|'.join,axis=1)
    fda_zero=source[source.ResCode.eq('000')].groupby('sample_key').size()
    frame['fda_rescode000_marker_rows']=0
    mask=frame.programme.eq('FDA_FY2024')
    frame.loc[mask,'fda_rescode000_marker_rows']=frame.loc[mask,'sample_key'].map(fda_zero).fillna(0).astype(int)
    frame.loc[mask,'nondetect_marker_rows']+=frame.loc[mask,'fda_rescode000_marker_rows']
    frame.loc[mask,'generic_positive_without_named']=frame.loc[mask,'sample_key'].map(fda.named_result_coverage_unknown).map(lambda v:str(v).casefold()=='true')
    uk=previous.prior('uk_2025_sample_summary').set_index('sample_key')
    mask=frame.programme.eq('UK_2025')
    frame.loc[mask,'source_result_missing']=frame.loc[mask,'sample_key'].map(uk.result_text_missing).map(lambda v:str(v).casefold()=='true')
    canada=previous.prior('canada_sample_summary')
    canada=canada.set_index(canada.columns[0])
    frame['canada_maximum_screen_count']=np.nan
    mask=frame.programme.eq('Canada_2009_2010')
    frame.loc[mask,'canada_maximum_screen_count']=frame.loc[mask,'sample_key'].map(canada.reported_screen_count).astype(float)
    frame['canada_named_count_differs_max_screen']=False
    frame.loc[mask,'canada_named_count_differs_max_screen']=frame.loc[mask,'sample_key'].map(canada.screen_named_count_disagree).map(lambda v:str(v).casefold()=='true')
    frame['reporting_state']=np.select([
        frame.exact_positive_analytes.gt(0),frame.trace_rows.gt(0),frame.reported_named_analytes.gt(0),
        frame.generic_positive_without_named,frame.source_result_missing,
        frame.nondetect_marker_rows.gt(0),frame.canada_maximum_screen_count.eq(0)],
        ['exact_positive_reported','trace_only_no_exact_positive','named_result_without_exact_positive',
         'generic_positive_identity_unresolved','source_result_missing','source_nondetect_marker_no_named',
         'canada_all_screen_counts_zero_no_named'],default='no_named_row_in_adapter_scope_unresolved')
    frame['nondetect_marker_with_named']=frame.nondetect_marker_rows.gt(0)&frame.reported_named_analytes.gt(0)
    frame['state_scope']='Source reporting state; not complete analyte test scope, concentration zero or market prevalence'
    save(frame,'sample_reporting_states')
    summary=frame.groupby(['programme','scope','reporting_state']).size().reset_index(name='sample_units')
    save(summary,'reporting_state_summary')
    burden=frame.groupby(base.META+['reported_named_analytes','exact_positive_analytes']).size().reset_index(name='sample_units')
    save(burden,'reported_analyte_count_distribution')
    gaps=frame.groupby(['programme','scope']).agg(sample_units=('sample_key','size'),
        nondetect_marker_with_named=('nondetect_marker_with_named','sum'),
        generic_positive_without_named=('generic_positive_without_named','sum'),
        canada_named_count_differs_max_screen=('canada_named_count_differs_max_screen','sum')).reset_index()
    gaps['interpretation']='California markers may refer to a different analytical scope; Canada max single-screen count can differ from the union across methods; do not automatically call these source errors'
    save(gaps,'reporting_scope_checks')
    assert summary.sample_units.sum()==len(samples)
    return frame


def rank_omnibus(values,labels,repeats):
    """Tie-corrected Kruskal H, with fixed-size label permutation p-value."""
    order=np.argsort(labels,kind='stable');values=np.asarray(values,dtype=float)[order];labels=np.asarray(labels)[order]
    _,counts=np.unique(labels,return_counts=True)
    assert len(counts)>=2 and counts.min()>=10 and np.isfinite(values).all()
    ranks=stats.rankdata(values);n=len(values)
    _,ties=np.unique(values,return_counts=True)
    correction=1-float(np.sum(ties**3-ties))/(n**3-n)
    assert correction>0
    starts=np.r_[0,np.cumsum(counts)[:-1]]
    def statistic(array):
        totals=np.add.reduceat(array,starts,axis=-1)
        return (12/(n*(n+1))*np.sum(totals**2/counts,axis=-1)-3*(n+1))/correction
    observed=float(statistic(ranks))
    reference=float(stats.kruskal(*np.split(values,np.cumsum(counts)[:-1])).statistic)
    assert np.isclose(observed,reference,atol=1e-9)
    rng=np.random.default_rng(SEED);extreme=0
    for start in range(0,repeats,250):
        batch=np.array([rng.permutation(ranks) for _ in range(min(250,repeats-start))])
        extreme+=int(np.sum(statistic(batch)>=observed-1e-10))
    return observed,(extreme+1)/(repeats+1)


def origin_analysis(target,sample=False):
    results=[];summaries=[];eligibility=[]
    selected=target
    if sample:selected=target[target.food.isin(['Mango','APPLE','Strawberry'])]
    for keys,d in selected.groupby(base.META+['chemical'],sort=True):
        context=dict(zip(base.META+['chemical'],keys))
        d=d.copy();d['source_origin_label']=d.origin.map(base.fold)
        d=d[~d.source_origin_label.isin(['','unknown','not known','n/a','not available'])]
        counts=d.source_origin_label.value_counts();labels=counts[counts.ge(10)].index
        included=d[d.source_origin_label.isin(labels)]
        okay=len(labels)>=2 and included.concentration_mg_kg.nunique()>=2
        eligibility.append(context|dict(positive_rows_before_origin_filter=len(d),included_rows=len(included),
            eligible_origin_groups=len(labels),status='tested' if okay else 'insufficient_groups_or_variation'))
        if not okay:continue
        h,p=rank_omnibus(included.concentration_mg_kg.to_numpy(),included.source_origin_label.to_numpy(),199 if sample else 19999)
        results.append(context|dict(n=len(included),origin_groups=len(labels),kruskal_H=h,permutation_p=p,
            descriptive_rank_effect=max(0.,(h-len(labels)+1)/(len(included)-len(labels))),
            interpretation='Positive-result conditional origin-label contrast; not geographic safety, causal effect or population exposure'))
        for label,group in included.groupby('source_origin_label'):
            values=group.concentration_mg_kg
            summaries.append(context|dict(source_origin_label=label,n=len(group),median_mg_kg=float(values.median()),
                q25_mg_kg=float(values.quantile(.25)),q75_mg_kg=float(values.quantile(.75))))
    result=pd.DataFrame(results)
    if len(result):
        result['q_BY']=stats.false_discovery_control(result.permutation_p,method='by')
        result['q_BH']=stats.false_discovery_control(result.permutation_p,method='bh')
        result['signal_BY_005']=result.q_BY.le(.05)
    save(result,'origin_concentration_tests');save(pd.DataFrame(summaries),'origin_concentration_groups')
    save(pd.DataFrame(eligibility),'origin_test_eligibility')
    return result


def full_reference_identity(target):
    """Exact aliases from the entire reference export; no fuzzy or guessed links."""
    old_output=previous.OUTPUT;previous.OUTPUT=OUT/'reference_audit'
    try:
        _,old_ids,links,endpoints,adme_cas,reference_cas=previous.health_data()
    finally:previous.OUTPUT=old_output
    ref=pd.read_excel(next((eda.ROOT/'raw/DB005').glob('*.xlsx')),sheet_name='REF_SUB',keep_default_na=False)
    columns=['ReferenceSubstanceName','CAS name','Name','PARAM NAME','COM NAME [EFSA OFT2.0]']
    aliases=ref[['Document UUID']+columns].melt(id_vars='Document UUID',var_name='alias_field',value_name='source_alias')
    aliases['chemical']=aliases.source_alias.map(base.fold)
    aliases=aliases[aliases.chemical.ne('')].drop_duplicates(['Document UUID','chemical'])
    names=target.chemical.drop_duplicates().to_frame()
    candidates=names.merge(aliases,on='chemical',how='left',validate='one_to_many')
    counts=candidates.groupby('chemical')['Document UUID'].nunique()
    identities=names.copy();identities['candidate_count']=identities.chemical.map(counts)
    unique=candidates[candidates.chemical.map(counts).eq(1)].drop_duplicates('chemical').set_index('chemical')['Document UUID']
    identities['reference_uuid']=identities.chemical.map(unique).fillna('')
    identities['match_status']=np.select([identities.candidate_count.eq(1),identities.candidate_count.gt(1)],['unique_exact_reference_alias','ambiguous_exact_alias'],default='unmatched')
    identities['composite_definition_candidate']=identities.chemical.str.contains(r'\((?:partial )?sum\)|sum of|\btotal\b',regex=True)
    identities['reference_name']=identities.reference_uuid.map(ref.set_index('Document UUID').ReferenceSubstanceName).fillna('')
    identities['validated_casrn']=identities.reference_uuid.map(reference_cas).fillna('')
    old=old_ids.set_index('residue_definition').unique_reference_uuid
    old_map={base.fold(name):value for name,value in old.items() if value}
    for name,value in old_map.items():
        actual=identities.set_index('chemical').reference_uuid.get(name)
        assert actual==value,(name,'previous exact mapping changed')
    save(candidates,'identity_alias_candidates');save(identities,'full_identity_audit')
    measured=target.merge(identities,on='chemical',validate='many_to_one')
    before=read('identity_coverage').rename(columns={'reference_uuid':'previous_reference_uuid'})
    coverage=measured.groupby(['programme','scope','chemical','reference_uuid','match_status']).size().reset_index(name='exact_positive_records')
    coverage=coverage.merge(before[['programme','scope','chemical','previous_reference_uuid']],on=['programme','scope','chemical'],validate='one_to_one')
    coverage['newly_matched']=coverage.reference_uuid.ne('')&coverage.previous_reference_uuid.eq('')
    save(coverage,'identity_coverage_extension')
    selected=measured[measured.reference_uuid.ne('') & ~measured.composite_definition_candidate].copy()
    parent=selected.rename(columns={'chemical':'parent_measured_name','concentration_mg_kg':'parent_mg_kg','reference_uuid':'parent_reference_uuid'})
    child=selected.rename(columns={'chemical':'metabolite_measured_name','concentration_mg_kg':'metabolite_mg_kg','reference_uuid':'metabolite_reference_uuid'})
    relation=links[links.link_resolved & links.parent_reference_uuid.ne(links.metabolite_reference_uuid)].drop_duplicates(['parent_reference_uuid','metabolite_reference_uuid'])
    linked=parent.merge(relation[['parent_reference_uuid','metabolite_reference_uuid','parent_name','metabolite_name']],on='parent_reference_uuid',validate='many_to_many')
    same=linked.merge(child[['programme','sample_key','metabolite_reference_uuid','metabolite_measured_name','metabolite_mg_kg']],
        on=['programme','sample_key','metabolite_reference_uuid'],validate='many_to_many')
    types=endpoints.groupby('reference_uuid').endpoint.agg(lambda x:' | '.join(sorted(set(x)))).to_dict()
    same['parent_oral_reference_types']=same.parent_reference_uuid.map(types).fillna('')
    same['metabolite_oral_reference_types']=same.metabolite_reference_uuid.map(types).fillna('')
    same['metabolite_to_parent_mass_concentration_ratio']=same.metabolite_mg_kg/same.parent_mg_kg
    same['interpretation']='Explicit reference relationship plus co-measurement; ratio is not metabolic yield or relative toxicity; oral references are historical coverage only'
    save(same,'expanded_same_sample_parent_metabolite')
    group_cols=base.META+['parent_measured_name','metabolite_measured_name']
    pairs=same.groupby(group_cols).agg(n=('sample_key','nunique'),
        median_mass_concentration_ratio=('metabolite_to_parent_mass_concentration_ratio','median')).reset_index()
    pairs['concentration_correlation_eligible']=pairs.n.ge(20)
    save(pairs,'parent_metabolite_pair_coverage')
    tests=[]
    for keys,d in same.groupby(group_cols):
        if d.sample_key.nunique()<20:continue
        assert d.sample_key.is_unique
        rho,p=previous.correlation(d.parent_mg_kg,d.metabolite_mg_kg,19999)
        if np.isfinite(rho): tests.append(dict(zip(group_cols,keys))|dict(n=len(d),spearman_rho=rho,permutation_p=p))
    tests=pd.DataFrame(tests,columns=group_cols+['n','spearman_rho','permutation_p'])
    if len(tests):
        tests['q_BY']=stats.false_discovery_control(tests.permutation_p,method='by')
        tests['q_BH']=stats.false_discovery_control(tests.permutation_p,method='bh')
    save(tests,'parent_metabolite_concentration_tests')
    return identities,coverage,same,tests


def cluster_origin_descriptions(samples):
    """Audit the existing concentration groups, without refitting or testing them."""
    assignments=read('cluster_assignments');selected=read('cluster_selections')
    joined=assignments.merge(selected[['analysis_id','method','cohort_id','scope']],on=['analysis_id','method'],validate='many_to_one')
    joined=joined.merge(samples[['programme','sample_key','origin']],on=['programme','sample_key'],validate='many_to_one')
    joined['source_origin_label']=joined.origin.map(base.fold)
    tables=[];summary=[]
    for (aid,method),d in joined.groupby(['analysis_id','method']):
        valid=d[~d.source_origin_label.isin(['','unknown','not known','n/a','not available'])]
        table=pd.crosstab(valid.cluster,valid.source_origin_label)
        defined=min(table.shape)>=2
        value=float(stats.contingency.association(table.to_numpy(),method='cramer',correction=False)) if defined else np.nan
        first=d.iloc[0]
        summary.append(dict(analysis_id=aid,method=method,programme=first.programme,food=first.food,
            scope=first.scope,n=len(d),known_origin_rows=len(valid),origin_labels=len(table.columns),
            occupied_groups=len(table.index),descriptive_cramers_V=value,
            interpretation='Unadjusted descriptive category association only; no p-value, causal origin effect or clinical conclusion; small groups and sampling mix can inflate it'))
        for cluster,row in table.iterrows():
            for label,count in row.items():
                tables.append(dict(analysis_id=aid,method=method,cluster=cluster,source_origin_label=label,sample_units=int(count)))
    save(pd.DataFrame(summary),'cluster_origin_descriptions')
    save(pd.DataFrame(tables),'cluster_origin_counts')
    assert len(summary)==len(selected)==74
    return len(summary)


def state_figure(states):
    fruit=states[states.scope.eq('fresh_fruit_candidate')]
    counts=fruit.groupby(['programme','reporting_state']).size().unstack(fill_value=0)
    labels={
        'exact_positive_reported':'Exact positive', 'trace_only_no_exact_positive':'Trace only',
        'named_result_without_exact_positive':'Other named result',
        'generic_positive_identity_unresolved':'Positive, identity unresolved',
        'source_result_missing':'Missing source result',
        'source_nondetect_marker_no_named':'Nondetect marker; no named result',
        'canada_all_screen_counts_zero_no_named':'All screen counts zero; no named result',
        'no_named_row_in_adapter_scope_unresolved':'No named row; scope unresolved'}
    fractions=counts.div(counts.sum(axis=1),axis=0)*100
    ax=fractions.rename(columns=labels).plot.barh(stacked=True,figsize=(11,5),colormap='tab20')
    ax.set(xlabel='Percent of source fresh-fruit candidate sample units',ylabel='',
        title='Reporting states in the acquired monitoring records')
    ax.legend(loc='upper center',bbox_to_anchor=(.5,-.18),ncol=2,fontsize=8)
    fig=ax.figure;fig.text(.02,.01,'Different programmes and sampling frames. These percentages are not market prevalence or safety classifications.',fontsize=8)
    fig.tight_layout(rect=(0,.04,1,1));FIGURES.mkdir(parents=True,exist_ok=True)
    fig.savefig(FIGURES/'fresh_fruit_reporting_states.png',dpi=170);eda.plt.close(fig)


def validate_and_export(target,samples,states,origins,identities,coverage,same,tests,sample,started):
    assert len(states)==len(samples)==13730 and not states.duplicated(['programme','sample_key']).any()
    assert states.exact_positive_analytes.sum()==len(target)==20943
    assert coverage.exact_positive_records.sum()==len(target)
    assert identities.chemical.is_unique
    assert (same.metabolite_to_parent_mass_concentration_ratio>0).all()
    assert not same.duplicated(['programme','sample_key','parent_measured_name','metabolite_measured_name']).any()
    if len(origins):assert origins.permutation_p.between(0,1).all() and origins.q_BY.between(0,1).all()
    for r in pd.read_csv(OUT/'input_hashes.csv').itertuples(index=False):
        assert hashlib.sha256((eda.PROJECT_ROOT/r.file).read_bytes()).hexdigest()==r.sha256,r.file
    raw=pd.read_csv(eda.ACQUISITION/'acquisition_manifest.csv',keep_default_na=False)
    acquired=raw[raw.status.eq('acquired')]
    for r in acquired.itertuples(index=False):
        assert hashlib.sha256((eda.PROJECT_ROOT/r.local_file).read_bytes()).hexdigest()==r.sha256,r.local_file
    summary=dict(sample_run=sample,source_sample_units=len(samples),positive_analyte_records=len(target),
        state_counts=states.reporting_state.value_counts().to_dict(),
        origin_tests=len(origins),origin_BY_signals=int(origins.signal_BY_005.sum()) if len(origins) else 0,
        fruit_origin_BY_signals=int((origins.signal_BY_005&origins.scope.eq('fresh_fruit_candidate')).sum()) if len(origins) else 0,
        chemical_labels=len(identities),unique_exact_identity_labels=int(identities.reference_uuid.ne('').sum()),
        newly_matched_label_programme_scope_rows=int(coverage.newly_matched.sum()),
        parent_metabolite_rows=len(same),fruit_parent_metabolite_rows=int(same.scope.eq('fresh_fruit_candidate').sum()),
        parent_metabolite_correlation_tests=len(tests),
        raw_files_hash_verified=len(acquired),prior_extension_inputs_hash_verified=True,
        method='Origin: >=10 positive samples per label, >=2 labels; tie-corrected Kruskal H with label permutations; origin family BY primary/BH sensitivity',
        origin_permutations=199 if sample else 19999,
        interpretation='Observed reporting states and conditional concentrations; no concentration-zero imputation, tested-analyte absence inference or clinical risk labels',
        existing_cluster_origin_descriptions=74,
        elapsed_seconds=round(time.monotonic()-started,2))
    (OUT/'run_summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False),encoding='utf-8')
    (OUT/'validation.json').write_text(json.dumps(dict(status='passed',sample_states_reconciled=True,
        identity_counts_reconciled=True,previous_inputs_unchanged=True,raw_hashes_verified=len(acquired)),indent=2),encoding='utf-8')
    if not sample:
        with pd.ExcelWriter(eda.WORKBOOKS/'monitoring_followup.xlsx',engine='openpyxl') as writer:
            pd.DataFrame([dict(key=k,value=json.dumps(v) if isinstance(v,dict) else v) for k,v in summary.items()]).to_excel(writer,sheet_name='Read me',index=False)
            for p in sorted(OUT.glob('*.csv')):
                pd.read_csv(p,keep_default_na=False).to_excel(writer,sheet_name=p.stem[:31],index=False)
            for ws in writer.sheets.values():ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
    print(json.dumps(summary,indent=2,allow_nan=False),flush=True)


def main():
    global OUT,FIGURES
    parser=argparse.ArgumentParser();parser.add_argument('--sample',action='store_true');args=parser.parse_args()
    if args.sample:
        OUT=OUT/'sample';FIGURES=FIGURES/'sample'
    started=time.monotonic();OUT.mkdir(parents=True,exist_ok=True)
    h,p=rank_omnibus(np.r_[np.arange(10),np.arange(10)+10],np.array(['a']*10+['b']*10),19)
    assert h>0 and 0<p<=1
    target,samples,audit=load_inputs()
    states=reporting_states(target,samples,audit)
    origins=origin_analysis(target,args.sample)
    identities,coverage,same,tests=full_reference_identity(target)
    cluster_origin_descriptions(samples)
    state_figure(states)
    validate_and_export(target,samples,states,origins,identities,coverage,same,tests,args.sample,started)


if __name__=='__main__':
    with threadpool_limits(limits=1):main()
