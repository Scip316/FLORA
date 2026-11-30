"""Explore the registered residue/by-product hypotheses without altering source data.

Run --sample before the complete pass. Associations are exploratory; health
effects require paired exposure/outcome evidence absent from monitoring alone.
"""
import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import re
import warnings
import zipfile

# Bound local work to one CPU rather than relying on unavailable Windows core
# enumeration. No multiprocessing is needed for these small matrices.
os.environ.setdefault('LOKY_MAX_CPU_COUNT','1')

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

import eda
from complete_eda import numeric

PROJECT=eda.PROJECT_ROOT
REGISTER=PROJECT/'research notes/hypotheses/hypothesis_register.csv'
OUTPUT=eda.TABLES/'hypotheses'
FIGURES=eda.FIGURES/'hypotheses'
RESULTS=[]
CONTRASTS=[]
CACHE={}
SEED=20261130
PERMUTATIONS=4999


def save(df,name):
    OUTPUT.mkdir(parents=True,exist_ok=True)
    df.to_csv(OUTPUT/(name+'.csv'),index=False,encoding='utf-8-sig')


def prior(name):
    return pd.read_csv(eda.table_path(name),keep_default_na=False)


def cached(key,function):
    if key not in CACHE:CACHE[key]=function()
    return CACHE[key]


def result(h,status,n=0,detail='',value=None):
    RESULTS.append(dict(hypothesis_id=h.hypothesis_id,topic=h.topic,question=h.question,
        status=status,observations=int(n),value=value,detail=detail,
        interpretation='Exploratory; no causal, synergistic, safety or clinical-effect conclusion'))


def correlation(x,y,permutations=0,seed=SEED):
    x=np.asarray(x,dtype=float);y=np.asarray(y,dtype=float)
    assert len(x)==len(y) and np.isfinite(x).all() and np.isfinite(y).all()
    if len(x)<3 or np.unique(x).size<2 or np.unique(y).size<2:return np.nan,np.nan
    rx=stats.rankdata(x);ry=stats.rankdata(y);rx-=rx.mean();ry-=ry.mean()
    denominator=np.linalg.norm(rx)*np.linalg.norm(ry)
    rho=float(rx@ry/denominator)
    if not permutations:return rho,np.nan
    rng=np.random.default_rng(seed);extreme=0
    # A fixed seed and bounded batches make this reproducible and inexpensive.
    for start in range(0,permutations,250):
        size=min(250,permutations-start)
        values=np.array([rng.permutation(ry) for _ in range(size)])
        extreme+=int((np.abs(values@rx/denominator)>=abs(rho)-1e-12).sum())
    return rho,(extreme+1)/(permutations+1)


def add_correlation(h,frame,x,y,label,unit,min_n=20,inference=True):
    data=frame[[x,y]].apply(pd.to_numeric,errors='coerce').dropna()
    if len(data)<min_n or data[x].nunique()<2 or data[y].nunique()<2:return False
    rho,p=correlation(data[x],data[y],PERMUTATIONS if inference else 0)
    CONTRASTS.append(dict(hypothesis_id=h.hypothesis_id,topic=h.topic,contrast=label,
        n=len(data),feature=x,target=y,unit=unit,spearman_rho=rho,
        permutation_p=p,permutations=PERMUTATIONS if inference else 0,
        target_median=float(data[y].median()),target_minimum=float(data[y].min()),
        target_maximum=float(data[y].max()),
        inference_scope='conditional-on-reported-positive exploratory permutation' if inference else 'descriptive only; study/plot dependence not resolved'))
    return True


def uk_data():
    def load():
        records=prior('uk_2025_residue_records');samples=prior('uk_2025_sample_summary')
        assert samples.sample_key.is_unique
        named=records[records.status.eq('named_result')].copy()
        assert not named.duplicated(['sample_key','residue_definition']).any()
        named['concentration_mg_kg']=named.numeric_result_mg_kg.map(numeric)
        named=named.merge(samples[['sample_key','food','region','organic_marked','country_of_origin','sampling_date']],
            on='sample_key',how='left',validate='many_to_one',indicator=True)
        assert named._merge.eq('both').all()
        named['day_of_year']=pd.to_datetime(named.sampling_date,dayfirst=True,errors='coerce').dt.dayofyear
        named['organic_annotation']=named.organic_marked.astype(str).str.casefold().eq('true').astype(int)
        named['region_NI']=named.region.eq('NI').astype(int)
        good=named.qualifier.eq('')&named.concentration_mg_kg.gt(0)&np.isfinite(named.concentration_mg_kg)
        save(pd.DataFrame([dict(named_rows=len(named),eligible_exact_positive_rows=int(good.sum()),
            excluded_unquantified_or_qualified_rows=int((~good).sum()),no_detection_rows=int(records.status.eq('no_detection_above_RL').sum()),
            no_detection_policy='not assigned a concentration; no zero imputation',
            population='2025 source monitoring sample; measured positive results only')]),'uk_target_audit')
        cohort=named[good].copy();save(cohort.drop(columns='_merge'),'uk_target_records')
        return cohort,samples
    return cached('uk',load)


def residue_metadata(h):
    df,_=uk_data();df=df[df.food.eq(h.scope)]
    before=len(CONTRASTS);eligible=0
    for residue,part in df.groupby('residue_definition'):
        if h.analysis=='uk_date':
            feature='day_of_year';part=part[part[feature].notna()]
            if part[feature].nunique()<4:continue
        else:
            feature='region_NI' if h.analysis=='uk_region' else 'organic_annotation'
            if part[feature].value_counts().reindex([0,1],fill_value=0).min()<10:continue
        eligible+=len(part)
        add_correlation(h,part,feature,'concentration_mg_kg',h.scope+' | '+residue,'mg/kg')
    count=len(CONTRASTS)-before
    result(h,'evaluated_association' if count else 'insufficient_comparable_records',eligible,
        f'{count} within-food/definition contrasts; >=20 observations, binary groups >=10 each, dates >=4 distinct. Organic unmarked is not certified conventional; sampling date is not application interval.')


def paired_frame(scope):
    food,a,b=scope.split('|');df,_=uk_data()
    d=df[df.food.eq(food)&df.residue_definition.isin([a,b])]
    wide=d.pivot(index='sample_key',columns='residue_definition',values='concentration_mg_kg')
    if not {a,b}.issubset(wide):return pd.DataFrame(columns=[a,b])
    return wide[[a,b]].dropna()


def residue_pair(h):
    food,a,b=h.scope.split('|');df=paired_frame(h.scope)
    okay=add_correlation(h,df,a,b,h.scope,'mg/kg; co-detected subset')
    result(h,'evaluated_association' if okay else 'insufficient_comparable_records',len(df),
        'Positive, separately named measurements in the same sample. Co-occurrence is not a reaction or synergistic toxicity. No absence or zero is imputed.')


def fda_burden(h):
    def load():
        named=prior('fda_named_residue_records');samples=prior('fda_original_food_sample_portions')
        assert samples.portion_key.is_unique
        named=named.merge(samples[['portion_key','named_residues_detected']],on='portion_key',validate='many_to_one')
        named['concentration_mg_kg']=named.Found.map(numeric)
        named['other_named_residues']=pd.to_numeric(named.named_residues_detected)-1
        return named[named.Unit.eq('M')&named.Trace.eq('')&named.concentration_mg_kg.gt(0)].copy()
    df=cached('fda',load);df=df[df.ProdName.str.contains(h.scope,case=False,regex=False)]
    before=len(CONTRASTS)
    for (food,residue),d in df.groupby(['ProdName','ResName']):
        # Analytical rows may repeat; use a source portion only when its numeric
        # analyte result is unambiguous. Original rows remain in the source table.
        check=d.groupby('portion_key').concentration_mg_kg.nunique()
        d=d[d.portion_key.isin(check[check.eq(1)].index)].drop_duplicates('portion_key')
        add_correlation(h,d,'other_named_residues','concentration_mg_kg',food.strip()+' | '+residue,'mg/kg (source M = ppm)')
    count=len(CONTRASTS)-before
    result(h,'evaluated_association' if count else 'insufficient_comparable_records',len(df),
        f'{count} within-food/chemical contrasts. Exact M/ppm results only; trace excluded; detection scope and selection can confound concentration/burden.')


def processing(h):
    def load():
        p=next((eda.ROOT/'raw/DB040').glob('*.xlsx'))
        df=pd.read_excel(p,sheet_name='List Median PF',keep_default_na=False)
        df['factor']=df['Median PF'].map(numeric)
        df['study_count']=df['Number Individual PF Included In Median'].map(numeric)
        return df
    raw=cached('processing',load)
    df=raw[raw['Processed Commodity'].astype(str).str.contains(h.scope,case=False,regex=True)]
    df=df[df['Median PF reliable?'].eq('yes')&df['Median PF <?'].eq('')&df.factor.gt(0)].copy()
    if df.empty:result(h,'insufficient_comparable_records',detail='No reliable, exact factors match this source process label.');return
    blocks=df.groupby(['Active Substance','Raw Primary Commodity']).agg(factor=('factor','median'),study_count=('study_count','median')).reset_index()
    if h.analysis=='processing_direction':
        values=blocks.factor
        result(h,'descriptive_association',len(blocks),
            f'{len(df)} source rows; one median per chemical/raw-commodity cell. Below one: {values.lt(1).mean():.3f}; above one: {values.gt(1).mean():.3f}. Expected direction is a hypothesis, not a filtering rule.',float(values.median()))
    else:
        okay=add_correlation(h,blocks,'study_count','factor',h.scope,'dimensionless processing factor',min_n=10,inference=False)
        result(h,'descriptive_association' if okay else 'insufficient_comparable_records',len(blocks),
            'Study-count association only; shared reference/study dependencies are unresolved and no inferential p-value is reported.')


def persistence(h):
    raw=cached('dissipation',lambda:prior('pesticide_dissipation_records'))
    df=raw.copy();df['half_life_days']=df.half_life_days.map(numeric)
    df=df[df.half_life_days.gt(0)]
    if h.analysis=='persistence_flag':
        df['flag_marked']=df[h.feature].astype(str).str.strip().ne('')
        # Matched chemical/plant cells prevent gross cross-crop pooling; blanks
        # remain undocumented rather than a known absence of the condition.
        grouped=df.groupby(['substance name','plant name','flag_marked']).half_life_days.median().unstack()
        if not {True,False}.issubset(grouped):paired=pd.DataFrame()
        else:paired=grouped.dropna(subset=[True,False])
        if len(paired):
            ratio=paired[True]/paired[False]
            result(h,'descriptive_association',len(paired),
                f'Matched chemical/plant cells with both annotation states. Median marked/undocumented half-life ratio {ratio.median():.3g}; undocumented is not an experimental control.',float(ratio.median()))
        else:result(h,'insufficient_comparable_records',detail='No matched chemical/plant cells with both source annotation states.')
    elif h.feature=='year':
        d=df.groupby(['reference ID','substance name','plant name']).agg(year=('year',lambda s:pd.to_numeric(s,errors='coerce').median()),half_life_days=('half_life_days','median')).reset_index()
        okay=add_correlation(h,d,'year','half_life_days','reference/chemical/plant medians','days',inference=False)
        result(h,'descriptive_association' if okay else 'insufficient_comparable_records',len(d),'Publication year is not a treatment or climate effect.')
    else:
        d=df.groupby([h.feature,'reference ID','substance name','plant name']).half_life_days.median().reset_index()
        summary=d.groupby(h.feature).half_life_days.agg(['size','median','min','max']).reset_index()
        summary.insert(0,'hypothesis_id',h.hypothesis_id);save(summary,'persistence_'+h.hypothesis_id)
        result(h,'descriptive_association',len(d),f'{len(summary)} source categories; heterogeneity described without causal class comparisons or treating repeated study rows as independent.')


def banana(h):
    def load():
        harvest=prior('banana_harvest_source_records');frames=[]
        for cycle in [1,2]:
            flower=pd.read_excel(eda.ROOT/f'raw/DB021/banana_cycle_{cycle}.xlsx',sheet_name='FLOWERING',keep_default_na=False)
            for col in ['Treatment','Plot','Banana_ID']:flower[col]=flower[col].astype(str).str.strip()
            flower['cycle']=cycle;frames.append(flower)
        flowers=pd.concat(frames,ignore_index=True)
        for col in ['Treatment','Plot','Banana_ID']:harvest[col]=harvest[col].astype(str).str.strip()
        merged=flowers.merge(harvest[['Banana_ID','cycle','Bunch_FM_g','Harvest_date']],on=['Banana_ID','cycle'],how='left',validate='one_to_one')
        merged['Bunch_FM_g']=merged.Bunch_FM_g.map(numeric)
        date1=pd.to_datetime(merged.Flowering_date,errors='coerce');date2=pd.to_datetime(merged.Harvest_date,errors='coerce')
        merged=merged[date1.notna()&date2.notna()&date1.le(date2)&merged.Bunch_FM_g.gt(0)].copy()
        return merged
    df=cached('banana',load);df=df[df.cycle.eq(int(h.scope))].copy()
    df[h.feature]=df[h.feature].map(numeric)
    plots=df.groupby(['Treatment','Plot']).agg(feature_mean=(h.feature,'mean'),bunch_mass_g=('Bunch_FM_g','mean'),plants=('Bunch_FM_g','size')).reset_index()
    plots=plots[plots.plants.ge(3)]
    okay=add_correlation(h,plots,'feature_mean','bunch_mass_g','cycle '+h.scope+' | '+h.feature,'g; plot means',min_n=10,inference=False)
    result(h,'descriptive_association' if okay else 'insufficient_comparable_records',len(plots),
        f'{len(df)} plants with later measured harvest; >=3 plants per plot. Treatment bundles, blocks and informative harvest missingness limit causal interpretation.')


def mixture(h):
    def load():
        p=next((eda.ROOT/'raw/DB001').glob('*.zip'))
        with zipfile.ZipFile(p) as z:return pd.ExcelFile(io.BytesIO(z.read(z.namelist()[0])))
    book=cached('mixture_book',load)
    df=pd.read_excel(book,sheet_name=h.scope,keep_default_na=False)
    response=next(c for c in df if str(c).strip().upper()=='RESPONSE')
    df['dose']=df.Concentration.map(numeric);df['response']=df[response].map(numeric)
    rows=[]
    for key,d in df.groupby(['ID_Endpoint','ID_CODE','ID_STUDY','Unit'],dropna=False):
        d=d.groupby('dose').response.mean().dropna().reset_index()
        if len(d)<5 or d.response.nunique()<2:continue
        rho,_=correlation(d.dose,d.response)
        rows.append(dict(endpoint=key[0],chemical_or_mixture=key[1],study=key[2],unit=key[3],distinct_doses=len(d),spearman_rho=rho))
    if rows:
        table=pd.DataFrame(rows);save(table,'dose_response_'+h.hypothesis_id)
        result(h,'descriptive_association',len(table),f'Within-study/endpoint dose summaries; median rho {table.spearman_rho.median():.3g}. Direction depends on assay; no synergy null model or human-dose bridge.',float(table.spearman_rho.median()))
    else:result(h,'insufficient_comparable_records',detail='No eligible within-study curves with >=5 distinct doses.')


def health_data():
    def load():
        p=next((eda.ROOT/'raw/DB005').glob('*.xlsx'));book=pd.ExcelFile(p)
        ref=pd.read_excel(book,sheet_name='REF_SUB',keep_default_na=False)
        sub=pd.read_excel(book,sheet_name='SUB',keep_default_na=False)
        met=pd.read_excel(book,sheet_name='FLEX_SUM.Metabolites',keep_default_na=False)
        tox=pd.read_excel(book,sheet_name='FLEX_SUM.ToxRefValues',keep_default_na=False)
        assert ref['Document UUID'].is_unique and sub['Document UUID'].is_unique
        ref=ref.copy();ref['reference_uuid']=ref['Document UUID']
        def cas(row):
            values={eda.cas_normalize(row[c]) for c in ['Inventory.CASNumber','CAS number'] if c in row}
            values.discard(None);return next(iter(values)) if len(values)==1 else ''
        ref['validated_casrn']=ref.apply(cas,axis=1)
        aliases={}
        for c in ['ReferenceSubstanceName','CAS name','Name','PARAM NAME','COM NAME [EFSA OFT2.0]']:
            for uuid,name in zip(ref.reference_uuid,ref[c]):
                key=re.sub(r'\s+',' ',str(name).strip().casefold())
                if key:aliases.setdefault(key,set()).add(uuid)
        named,_=uk_data();identities=[]
        for name in sorted(named.residue_definition.unique()):
            candidates=aliases.get(re.sub(r'\s+',' ',name.strip().casefold()),set())
            if '(sum)' in name.casefold() or '(partial sum)' in name.casefold():candidates=set()
            identities.append(dict(residue_definition=name,candidate_reference_uuids=' | '.join(sorted(candidates)),
                unique_reference_uuid=next(iter(candidates)) if len(candidates)==1 else '',
                match_status='unique_exact_name' if len(candidates)==1 else 'ambiguous_exact_name' if len(candidates)>1 else 'unmatched_or_combined_definition'))
        identities=pd.DataFrame(identities);save(identities,'monitored_identity_audit')
        sub_ref=sub.set_index('Document UUID')['ReferenceSubstance.ReferenceSubstance'].to_dict()
        ref_name=ref.set_index('reference_uuid').ReferenceSubstanceName.to_dict()
        ref_cas=ref.set_index('reference_uuid').validated_casrn.to_dict()
        links=met[['Parent UUID','ListMetabolites.Metabolites.LinkMetaboliteDataset']].copy()
        links.columns=['parent_substance_uuid','metabolite_substance_uuid']
        links['parent_reference_uuid']=links.parent_substance_uuid.map(sub_ref).fillna('')
        links['metabolite_reference_uuid']=links.metabolite_substance_uuid.map(sub_ref).fillna('')
        links['parent_name']=links.parent_reference_uuid.map(ref_name).fillna('')
        links['metabolite_name']=links.metabolite_reference_uuid.map(ref_name).fillna('')
        links['parent_casrn']=links.parent_reference_uuid.map(ref_cas).fillna('')
        links['metabolite_casrn']=links.metabolite_reference_uuid.map(ref_cas).fillna('')
        links['link_resolved']=links.parent_name.ne('')&links.metabolite_name.ne('')
        # The biological relation is explicit ListMetabolites.LinkMetaboliteDataset,
        # not an assumption that every generic Parent UUID denotes metabolism.
        links=links.drop_duplicates();save(links,'explicit_metabolite_links')
        endpoints=[]
        for column in tox:
            if not column.endswith('.lowerValue'):continue
            endpoint='ADI' if 'AcceptableDailyIntake.' in column else 'ARfD' if 'AcuteReferenceDose.' in column else None
            if endpoint is None:continue
            prefix=column[:-len('.lowerValue')]
            for idx,row in tox.iterrows():
                value=numeric(row[column])
                if not np.isfinite(value) or value<=0:continue
                endpoints.append(dict(substance_uuid=row['Parent UUID'],reference_uuid=sub_ref.get(row['Parent UUID'],''),
                    source_document_uuid=row['Document UUID'],endpoint=endpoint,value_original=row[column],
                    qualifier=row.get(prefix+'.lowerQualifier',''),unit_original=row.get(prefix+'.Unit',''),
                    assessment_body=row.get(prefix+'.AssessmentBody',''),
                    interpretation='historical source reference; applicability, duration, units and original assessment require review'))
        assert endpoints,'No ADI/ARfD lower-value fields were resolved'
        endpoints=pd.DataFrame(endpoints).drop_duplicates();save(endpoints,'oral_reference_coverage')
        adme=pd.read_excel(eda.ROOT/'raw/DB028/ADME_Parameters.xlsx',usecols=['CASRN'],keep_default_na=False)
        adme_cas={v for v in adme.CASRN.map(eda.cas_normalize) if v}
        return named,identities,links,endpoints,adme_cas,ref_cas
    return cached('health',load)


def health(h):
    named,identities,links,endpoints,adme,ref_cas=health_data()
    monitored=set(identities.unique_reference_uuid)-{''}
    linked=links[links.parent_reference_uuid.isin(monitored)]
    parents=set(linked.parent_reference_uuid)-{''};children=set(linked.metabolite_reference_uuid)-{''}
    refs=set(endpoints.reference_uuid)-{''}
    known_units=endpoints[endpoints.qualifier.eq('')&endpoints.unit_original.ne('')]
    oral=set(known_units.reference_uuid)-{''}
    combined=named.residue_definition.str.contains(r'\((?:partial )?sum\)',case=False,regex=True)
    audit={
        'sum_definitions':(int(combined.sum()),f'{named.loc[combined,"residue_definition"].nunique()} combined/partial-sum labels; component concentrations unavailable. Sum can denote metabolites, isomers or other components; do not assign a universal meaning.'),
        'monitored_identity':(len(monitored),f'{len(identities)} monitored definition labels; exact unique alias matches only; unmatched and ambiguous names remain explicit.'),
        'parent_links':(len(parents),f'{len(linked)} distinct explicit parent/metabolite dataset-link rows for matched monitored identities; no measured metabolite concentration inferred.'),
        'link_resolution':(int(links.link_resolved.sum()),f'{len(links)} distinct source relation rows; unresolved UUIDs remain blank.'),
        'child_refs':(len(children&refs),f'{len(children)} linked metabolite reference identities for monitored parents; presence is coverage, not toxicity magnitude.'),
        'paired_reference':(int((linked.parent_reference_uuid.isin(oral)&linked.metabolite_reference_uuid.isin(oral)).sum()),'Pair has source ADI/ARfD values with explicit units/qualifiers; common endpoint, date, dose basis and applicability are not established.'),
        'child_adme':(len({ref_cas.get(x,'') for x in children}&adme),'CAS identity overlap only; human oral kinetics not established.'),
        'parent_adme':(len({ref_cas.get(x,'') for x in monitored}&adme),'CAS identity overlap only; not a match to a person or a dietary exposure.'),
        'same_sample_pairs':(len(set(named.loc[named.residue_definition.eq('dimethoate'),'sample_key'])&set(named.loc[named.residue_definition.eq('omethoate'),'sample_key'])),'Dimethoate/omethoate is a documented FAO example. Co-reporting does not prove which application or metabolic pathway produced a residue.'),
        'health_coverage':(len(endpoints),f'ADI/ARfD source-value rows; {endpoints.endpoint.value_counts().to_dict()}. AOEL/operator endpoints excluded from oral-coverage extraction; no risk quotient calculated.'),
    }
    n,detail=audit[h.scope];result(h,'coverage_evaluated',n,detail,n)


def models(sample=False):
    scope='Mango|azoxystrobin|fludioxonil';food,a,b=scope.split('|');df=paired_frame(scope)
    assert len(df)>=40,'Selected joint concentration cohort has fewer than 40 complete co-detections'
    # Both axes are measured outcomes. Clustering them describes joint profiles;
    # differences on those axes are not independent prediction/validation tests.
    x=StandardScaler().fit_transform(np.log10(df[[a,b]].to_numpy(dtype=float)))
    candidates=[];fits={};convergence=[]
    with threadpool_limits(limits=1):
        for k in range(2,6):
            model=KMeans(n_clusters=k,n_init=20,random_state=SEED).fit(x)
            counts=np.bincount(model.labels_,minlength=k)
            score=silhouette_score(x,model.labels_)
            candidates.append(dict(method='kmeans',components=k,silhouette=score,BIC=np.nan,AIC=np.nan,
                inertia=model.inertia_,minimum_cluster_size=int(counts.min()),converged=True))
            fits[('kmeans',k)]=model
        for k in range(1,5):
            with warnings.catch_warnings(record=True) as messages:
                warnings.simplefilter('always',ConvergenceWarning)
                model=GaussianMixture(n_components=k,covariance_type='full',n_init=10,max_iter=1000,
                    reg_covar=1e-4,random_state=SEED).fit(x)
            convergence.extend(str(w.message) for w in messages if issubclass(w.category,ConvergenceWarning))
            labels=model.predict(x);counts=np.bincount(labels,minlength=k)
            candidates.append(dict(method='gmm',components=k,
                silhouette=silhouette_score(x,labels) if 1<len(set(labels))<len(x) else np.nan,
                BIC=model.bic(x),AIC=model.aic(x),inertia=np.nan,minimum_cluster_size=int(counts.min()),converged=model.converged_))
            fits[('gmm',k)]=model
        grid=pd.DataFrame(candidates);save(grid,'clustering_model_selection')
        km=int(grid[grid.method.eq('kmeans')].sort_values(['silhouette','components'],ascending=[False,True]).iloc[0].components)
        valid=grid[grid.method.eq('gmm')&grid.converged]
        assert not valid.empty,'No Gaussian mixture model converged'
        gm=int(valid.sort_values(['BIC','components']).iloc[0].components)
        labels_km=fits[('kmeans',km)].predict(x);labels_gm=fits[('gmm',gm)].predict(x)
        probability=fits[('gmm',gm)].predict_proba(x);assert np.allclose(probability.sum(axis=1),1)
        rows=[];rng=np.random.default_rng(SEED)
        for repeat in range(5 if sample else 30):
            selected=rng.choice(len(x),int(.8*len(x)),replace=False)
            for method,k,original in [('kmeans',km,labels_km),('gmm',gm,labels_gm)]:
                if method=='kmeans':model=KMeans(n_clusters=k,n_init=10,random_state=SEED+repeat).fit(x[selected])
                else:model=GaussianMixture(n_components=k,n_init=5,max_iter=1000,reg_covar=1e-4,random_state=SEED+repeat).fit(x[selected])
                rows.append(dict(method=method,repeat=repeat,training_fraction=.8,
                    adjusted_rand_to_full_fit=adjusted_rand_score(original,model.predict(x))))
        save(pd.DataFrame(rows),'clustering_stability')
    labels=df.reset_index();labels['kmeans_cluster']=labels_km;labels['gmm_cluster']=labels_gm
    labels['gmm_maximum_membership_probability']=probability.max(axis=1)
    save(labels,'mango_joint_concentration_clusters')
    rho,p=correlation(df[a],df[b],PERMUTATIONS)
    boot=[];rng=np.random.default_rng(SEED)
    for i in range(100 if sample else 1000):
        d=df.iloc[rng.integers(0,len(df),len(df))];r,_=correlation(d[a],d[b])
        if np.isfinite(r):boot.append(r)
    stability=pd.DataFrame(rows).groupby('method').adjusted_rand_to_full_fit.median().to_dict()
    selected_gmm=grid[grid.method.eq('gmm')&grid.components.eq(gm)].iloc[0]
    info=dict(cohort=scope,complete_codetected_samples=len(df),primary_target=b+' mg/kg',
        features=[a+' mg/kg',b+' mg/kg'],transform='log10, then StandardScaler; no zero/missing imputation',
        kmeans_selected_k=km,gmm_selected_components=gm,
        gmm_BIC_improvement_over_one=float(valid[valid.components.eq(1)].BIC.iloc[0]-valid[valid.components.eq(gm)].BIC.iloc[0]),
        median_subsample_ARI=stability,gmm_fraction_membership_below_point8=float((probability.max(axis=1)<.8).mean()),
        unique_joint_reported_values=len(df.drop_duplicates()),
        selected_gmm_minimum_cluster_size=int(selected_gmm.minimum_cluster_size),
        candidate_partition_review='Raw BIC/silhouette choices are exploratory. Clusters with fewer than 5 samples or median resampling ARI below 0.7 are flagged as fragile; this is a pilot-informed review rule, not a validated discovery threshold.',
        pair_spearman=rho,pair_permutation_p=p,pair_bootstrap_95_interval=np.quantile(boot,[.025,.975]).tolist(),
        convergence_warnings=convergence,interpretation='Exploratory joint-outcome profiles; no held-out prediction, toxic interaction, dose conversion or human-risk labels')
    (OUTPUT/'clustering_metrics.json').write_text(json.dumps(info,indent=2),encoding='utf-8')
    FIGURES.mkdir(parents=True,exist_ok=True)
    fig,axes=eda.plt.subplots(1,2,figsize=(11,4))
    for ax,labels,title in zip(axes,[labels_km,labels_gm],[f'K-means (k={km})',f'Gaussian mixture (components={gm})']):
        ax.scatter(df[a],df[b],c=labels,cmap='viridis',s=35,alpha=.75)
        ax.set(xscale='log',yscale='log',xlabel=a+' (mg/kg)',ylabel=b+' (mg/kg)',title=title)
    fig.suptitle(f'Mango: {len(df)} co-detected sample profiles')
    fig.text(.05,.015,'Positive-result subset; both axes define the clusters. Colours are not safety categories or validated exposure groups.',fontsize=9)
    fig.tight_layout(rect=(0,.06,1,.95));fig.savefig(FIGURES/'mango_concentration_clusters.png',dpi=180);eda.plt.close(fig)
    return info


def sensitivity_and_byproducts(register):
    named,_=uk_data();sensitivity=[];focus=[]
    for h in register[register.analysis.eq('uk_pair')].itertuples(index=False):
        food,a,b=h.scope.split('|');wide=paired_frame(h.scope)
        source=named[named.food.eq(food)].drop_duplicates('sample_key').set_index('sample_key')
        d=wide.join(source[['country_of_origin','region']])
        for variable in ['country_of_origin','region']:
            for label,part in d.groupby(variable):
                if len(part)<10:continue
                rho,_=correlation(part[a],part[b])
                sensitivity.append(dict(hypothesis_id=h.hypothesis_id,scope=h.scope,
                    adjustment='within '+variable,label=label,n=len(part),rho=rho,
                    interpretation='post-primary descriptive sensitivity; no additional inferential p-value'))
        # Correlate concentration ranks after removing source country/region
        # fixed effects; this is a descriptive partial rank coefficient.
        design=pd.get_dummies(d[['country_of_origin','region']],drop_first=True,dtype=float)
        design.insert(0,'intercept',1.)
        if len(d)>len(design.columns)+5:
            ranked=np.column_stack([stats.rankdata(d[a]),stats.rankdata(d[b])])
            residual=ranked-design.to_numpy()@np.linalg.lstsq(design.to_numpy(),ranked,rcond=None)[0]
            norms=np.linalg.norm(residual,axis=0)
            value=float(residual[:,0]@residual[:,1]/np.prod(norms)) if np.all(norms>1e-10) else np.nan
            sensitivity.append(dict(hypothesis_id=h.hypothesis_id,scope=h.scope,
                adjustment='partial ranks: country + region',label='all paired samples',n=len(d),rho=value,
                interpretation='descriptive residual rank association; not causal adjustment or a new confirmatory test'))
        loo=[]
        for index in range(len(d)):
            part=d.iloc[np.arange(len(d))!=index];rho,_=correlation(part[a],part[b])
            if np.isfinite(rho):loo.append(rho)
        for label,value in [('leave-one-out minimum',min(loo)),('leave-one-out maximum',max(loo))]:
            sensitivity.append(dict(hypothesis_id=h.hypothesis_id,scope=h.scope,adjustment='single-sample influence',
                label=label,n=len(d)-1,rho=value,interpretation='descriptive robustness check; no additional inferential p-value'))
        focus.extend([a,b])
    save(pd.DataFrame(sensitivity),'pair_sensitivity')
    _,identities,links,endpoints,_,_=health_data()
    selected=identities[identities.residue_definition.isin(focus)&identities.unique_reference_uuid.ne('')]
    joined=selected[['residue_definition','unique_reference_uuid']].merge(links,
        left_on='unique_reference_uuid',right_on='parent_reference_uuid',how='left',validate='one_to_many')
    oral=endpoints.groupby('reference_uuid').endpoint.agg(lambda s:' | '.join(sorted(set(s)))).to_dict()
    joined['metabolite_oral_reference_types']=joined.metabolite_reference_uuid.map(oral).fillna('')
    joined['parent_oral_reference_types']=joined.parent_reference_uuid.map(oral).fillna('')
    joined['concentration_status']='No separate by-product concentration is inferred from these reference links'
    save(joined,'selected_residue_metabolites')


def export(register,cluster_info,sample):
    results=pd.DataFrame(RESULTS)
    assert results.hypothesis_id.is_unique and set(results.hypothesis_id)==set(register.hypothesis_id)
    contrasts=pd.DataFrame(CONTRASTS)
    if not contrasts.empty:
        finite=contrasts.permutation_p.notna()
        contrasts['q_BH']=np.nan;contrasts['q_BY']=np.nan
        if finite.any():
            contrasts.loc[finite,'q_BH']=stats.false_discovery_control(contrasts.loc[finite,'permutation_p'],method='bh')
            contrasts.loc[finite,'q_BY']=stats.false_discovery_control(contrasts.loc[finite,'permutation_p'],method='by')
        contrasts['signal_BY_005']=contrasts.q_BY.le(.05)
        counts=contrasts.groupby('hypothesis_id').agg(contrasts=('contrast','size'),BY_signals=('signal_BY_005','sum'))
        results=results.merge(counts,on='hypothesis_id',how='left',validate='one_to_one')
        results[['contrasts','BY_signals']]=results[['contrasts','BY_signals']].fillna(0).astype(int)
        # Missing statistical results are left missing; these are only counts of
        # executed contrasts, not imputed scientific measurements.
    save(results,'hypothesis_results');save(contrasts,'association_contrasts')
    manifest=pd.read_csv(eda.ACQUISITION/'acquisition_manifest.csv',keep_default_na=False)
    acquired=manifest[manifest.status.eq('acquired')]
    raw_hashes=[]
    for row in acquired.to_dict('records'):
        actual=hashlib.sha256((PROJECT/row['local_file']).read_bytes()).hexdigest()
        assert actual==row['sha256'];raw_hashes.append(dict(file=row['local_file'],sha256=actual))
    save(pd.DataFrame(raw_hashes),'source_hash_verification')
    summary=dict(hypotheses=len(results),status_counts=results.status.value_counts().to_dict(),
        contrasts=len(contrasts),inferential_contrasts=int(contrasts.permutation_p.notna().sum()) if len(contrasts) else 0,
        BY_signals=int(contrasts.signal_BY_005.sum()) if len(contrasts) else 0,
        raw_files_verified=len(raw_hashes),permutation_repeats=PERMUTATIONS,seed=SEED,
        target='Measured food residue concentration; by-product identities and human endpoint coverage audited separately',
        multiplicity='Global Benjamini-Yekutieli primary, Benjamini-Hochberg sensitivity, all executed inferential contrasts',
        sample_run=sample,clustering=cluster_info)
    (OUTPUT/'run_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    if not sample:
        eda.WORKBOOKS.mkdir(parents=True,exist_ok=True)
        with pd.ExcelWriter(eda.WORKBOOKS/'hypothesis_eda.xlsx',engine='openpyxl') as writer:
            register.to_excel(writer,sheet_name='Hypothesis register',index=False)
            results.to_excel(writer,sheet_name='Results and gaps',index=False)
            contrasts.to_excel(writer,sheet_name='Associations',index=False)
            for p in sorted(OUTPUT.glob('*.csv')):
                if p.stem in ['hypothesis_results','association_contrasts']:continue
                title=p.stem[:31]
                if title in writer.sheets:continue
                pd.read_csv(p,keep_default_na=False).to_excel(writer,sheet_name=title,index=False)
            for ws in writer.sheets.values():ws.freeze_panes='A2';ws.auto_filter.ref=ws.dimensions
    print(json.dumps({k:v for k,v in summary.items() if k!='clustering'}),flush=True)


def main():
    global OUTPUT,PERMUTATIONS
    parser=argparse.ArgumentParser();parser.add_argument('--sample',action='store_true');args=parser.parse_args()
    register=pd.read_csv(REGISTER,keep_default_na=False)
    assert register.hypothesis_id.is_unique
    if args.sample:
        register=register[register.hypothesis_id.isin(['R001','R043','P001','G001','H003'])]
        OUTPUT=OUTPUT/'sample';PERMUTATIONS=199
    OUTPUT.mkdir(parents=True,exist_ok=True)
    assert np.isclose(correlation([1,2,3],[3,2,1])[0],-1)
    assert np.isnan(correlation([1,1,1],[1,2,3])[0])
    functions={**{x:residue_metadata for x in ['uk_region','uk_date','uk_organic']},
        'uk_pair':residue_pair,'fda_burden':fda_burden,'processing_direction':processing,
        'processing_count':processing,'persistence_flag':persistence,'persistence_field':persistence,
        'banana':banana,'mixture_dose':mixture,'health_audit':health}
    for h in register.itertuples(index=False):
        print('Analyzing',h.hypothesis_id,h.analysis,flush=True)
        if h.analysis=='needs_paired_data':
            result(h,'needs_paired_data',detail=h.required_data+' No compatible paired exposure/outcome cohort is present in the acquired batch.')
        else:functions[h.analysis](h)
    cluster_info=models(sample=args.sample)
    sensitivity_and_byproducts(register)
    export(register,cluster_info,args.sample)


if __name__=='__main__':
    with threadpool_limits(limits=1):main()
