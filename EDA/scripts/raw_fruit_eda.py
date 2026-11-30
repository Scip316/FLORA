"""Extend acquired-data EDA with within-commodity concentrations and cluster fits.

Run --sample first. Raw downloads and the earlier 140-hypothesis outputs are
preserved. All four monitoring programmes remain separate; no nondetect is zero.
"""
import argparse
import hashlib
import itertools
import json
import platform
import re
import time
import warnings

import numpy as np
import pandas as pd
from scipy import stats
from sklearn import __version__ as sklearn_version
from sklearn.cluster import KMeans
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

import hypothesis_eda as previous
from complete_eda import numeric

eda = previous.eda
SEED = previous.SEED
OUT = eda.TABLES / 'raw_fruit'
FIGURES = eda.FIGURES / 'raw_fruit'
META = ['programme', 'food', 'matrix_basis', 'cohort_id', 'scope', 'fruit_group']
KEY = ['programme', 'sample_key', 'food', 'matrix_basis', 'chemical']
FRUITS = {
    'apple': ['apple', 'apples'], 'apricot': ['apricot'], 'avocado': ['avocado'],
    'banana': ['banana'], 'blackberry': ['blackberry', 'blackberries'],
    'blueberry': ['blueberry', 'blueberries'], 'cactus pear': ['cactus pear'],
    'cantaloupe': ['cantaloupe'], 'cherry': ['cherry', 'cherry fruit'],
    'clementine': ['clementine'], 'coconut': ['coconut'],
    'cranberry': ['cranberry', 'cranberries'], 'currant': ['currant'],
    'dragonfruit': ['dragonfruit'], 'fig': ['fig', 'figs'],
    'grape': ['grape', 'grapes'], 'grapefruit': ['grapefruit'], 'guava': ['guava'],
    'honeydew': ['honeydew', 'honeydew melon'], 'kiwi': ['kiwi', 'kiwi fruit'],
    'lemon': ['lemon'], 'lime': ['lime'], 'longan': ['longan'], 'mango': ['mango'],
    'mangosteen': ['mangosteen'], 'nectarine': ['nectarine'], 'orange': ['orange'],
    'papaya': ['papaya'], 'peach': ['peach'], 'pear': ['pear'],
    'persimmon': ['persimmon'], 'pineapple': ['pineapple'], 'plantain': ['plantain'],
    'plum': ['plum', 'plums'], 'pomegranate': ['pomegranate'], 'pomelo': ['pomelo'],
    'quince': ['quince'], 'rambutan': ['rambutan'],
    'raspberry': ['raspberry', 'raspberries'], 'saskatoon berry': ['saskatoon berry'],
    'strawberry': ['strawberry', 'strawberries'], 'tangelo': ['tangelo'],
    'tangerine': ['tangerine'], 'tejocote': ['tejocote'],
    'watermelon': ['watermelon', 'watermelons'],
}


def save(frame, name):
    OUT.mkdir(parents=True, exist_ok=True)
    frame.to_csv(OUT / (name + '.csv'), index=False, encoding='utf-8-sig')


def fold(value):
    return re.sub(r'\s+', ' ', str(value).strip().casefold())


def food_scope(value):
    """Classify labels for navigation, never to certify raw preparation/edibility."""
    text = fold(value)
    if re.search(r'juice|puree|dried|paste|jam|jelly|preserve|candied|raisin|prune|oil|wine|canned|chocolate|protein|infant|bread|processed', text):
        return 'processed_or_other_background', ''
    if re.search(r'leaf and stem|root and tuber|fruit used as vegetable|microgreen|blossom', text):
        return 'other_food_context', ''
    if text == 'peaches_nectarines':
        return 'fresh_fruit_candidate', 'peach/nectarine combined'
    for fruit, names in FRUITS.items():
        if any(re.match(re.escape(n) + r'(?:\b|_)', text) for n in names):
            # An explicitly Asian pear label stays separate in cross-source views.
            return 'fresh_fruit_candidate', 'asian pear' if 'asian' in text else fruit
    if any(x in text for x in ['(berry)', '(citrus)', '(pit fruit)', '(core fruit)', '(vine fruit)', 'tropical fruit']):
        return 'fruit_candidate_identity_unresolved', text
    return 'other_food_context', ''


def decorate(frame):
    frame = frame.copy()
    frame['food'] = frame.food.astype(str).str.strip()
    frame['matrix_basis'] = frame.matrix_basis.astype(str)
    scopes = frame.food.map(food_scope)
    frame['scope'] = scopes.map(lambda x: x[0])
    frame['fruit_group'] = scopes.map(lambda x: x[1])
    frame['cohort_id'] = (frame.programme + '|' + frame.food + '|' + frame.matrix_basis).map(
        lambda x: hashlib.sha256(x.encode('utf-8')).hexdigest()[:12])
    return frame


def monitoring():
    """Adapt established source tables, with two narrowly added concentration adapters."""
    records, samples = [], []
    uk = previous.prior('uk_2025_residue_records')
    us = previous.prior('uk_2025_sample_summary')
    assert us.sample_key.is_unique
    s = pd.DataFrame(dict(programme='UK_2025', sample_key=us.sample_key, food=us.food,
        matrix_basis='source commodity; washing and edible portion unresolved',
        origin=us.country_of_origin, organic=us.organic_marked.astype(str),
        date=pd.to_datetime(us.sampling_date, dayfirst=True, errors='raise').dt.strftime('%Y-%m-%d')))
    r = uk.merge(s, on='sample_key', validate='many_to_one')
    r['chemical'] = r.residue_definition
    r['value_original'] = r.numeric_result_mg_kg.astype(str)
    r['unit_original'] = 'mg/kg'
    r['eligible_source'] = r.status.eq('named_result') & r.qualifier.eq('')
    r['source_state'] = r.status
    records.append(r); samples.append(s)

    fda = previous.prior('fda_named_residue_records')
    fs = previous.prior('fda_original_food_sample_portions')
    assert fs.portion_key.is_unique
    s = pd.DataFrame(dict(programme='FDA_FY2024', sample_key=fs.portion_key, food=fs['product'],
        matrix_basis='FDA source portion code=' + fs.portion.astype(str),
        origin=fs.origin, organic='not available in adapter', date=''))
    r = fda.rename(columns={'portion_key': 'sample_key'}).merge(s, on='sample_key', validate='many_to_one')
    assert r.ProdName.str.strip().eq(r.food.str.strip()).all()
    r['chemical'] = r.ResName
    r['value_original'] = r.Found.astype(str); r['unit_original'] = r.Unit
    r['eligible_source'] = r.Unit.eq('M') & r.Trace.eq('')
    r['source_state'] = 'unit=' + r.Unit + ';trace=' + r.Trace
    records.append(r); samples.append(s)

    ca = pd.read_excel(next((eda.ROOT / 'raw/DB099').glob('*.xlsx')), header=1, keep_default_na=False)
    ca = ca[ca['LABORATORY NUMBER'].astype(str).str.strip().ne('') & ca['SAMPLE TYPE'].eq('Original Sample')].copy()
    for column in ['LABORATORY NUMBER', 'COMMODITY', 'PESTICIDE RESIDUE']:
        ca[column] = ca[column].astype(str).str.strip()
    assert ca.groupby('LABORATORY NUMBER').COMMODITY.nunique().max() == 1
    ca['sample_key'] = ca['LABORATORY NUMBER']
    ca['food'] = ca.COMMODITY
    ca['programme'] = 'California_2023'
    ca['matrix_basis'] = 'original sample; washing and edible portion unresolved'
    ca['origin'] = ca['STATE OR COUNTRY OF ORIGIN'].astype(str)
    ca['organic'] = ca.ORGANIC.astype(str)
    ca['date'] = pd.to_datetime(ca['SAMPLE DATE'], errors='raise').dt.strftime('%Y-%m-%d')
    s = ca[['programme', 'sample_key', 'food', 'matrix_basis', 'origin', 'organic', 'date']].drop_duplicates()
    assert s.sample_key.is_unique
    ca['chemical'] = ca['PESTICIDE RESIDUE']
    ca['value_original'] = ca['RESIDUE AMOUNT (PPM)'].astype(str)
    ca['unit_original'] = 'ppm'
    ca['eligible_source'] = ca.chemical.ne('NON-DETECT')
    ca['source_state'] = np.where(ca.eligible_source, 'named result', 'NON-DETECT marker')
    records.append(ca); samples.append(s)

    canada = pd.read_csv(next((eda.ROOT / 'raw/DB098').glob('*.csv')), encoding='utf-8-sig', keep_default_na=False)
    value_column = next(c for c in canada if c.startswith('Result - '))
    unit_column = next(c for c in canada if c.startswith('Unit - '))
    date_column = next(c for c in canada if c.startswith('Date Sampled'))
    canada['sample_key'] = canada.iloc[:, 0]
    canada['programme'] = 'Canada_2009_2010'; canada['food'] = canada.Product
    canada['matrix_basis'] = 'source commodity; washing and edible portion unresolved'
    canada['origin'] = canada.Origin; canada['organic'] = canada['Organic - Biologique ']
    canada['date'] = pd.to_datetime(canada[date_column], errors='raise').dt.strftime('%Y-%m-%d')
    s = canada[['programme', 'sample_key', 'food', 'matrix_basis', 'origin', 'organic', 'date']].drop_duplicates()
    assert s.sample_key.is_unique
    canada['chemical'] = canada.Component.str.strip()
    canada['value_original'] = canada[value_column].astype(str)
    canada['unit_original'] = canada[unit_column]
    canada['eligible_source'] = canada.chemical.ne('Pesticide Screen') & canada.unit_original.eq('\u00b5g/g')
    canada['source_state'] = np.where(canada.chemical.eq('Pesticide Screen'), 'screen summary; not concentration', 'named result')
    records.append(canada); samples.append(s)

    cols = ['programme', 'sample_key', 'food', 'matrix_basis', 'origin', 'organic', 'date',
        'chemical', 'value_original', 'unit_original', 'eligible_source', 'source_state']
    audit = decorate(pd.concat([r[cols] for r in records], ignore_index=True))
    audit['source_row_in_adapter'] = audit.groupby('programme').cumcount() + 1
    audit['chemical'] = audit.chemical.map(fold)
    audit['concentration_mg_kg'] = audit.value_original.map(numeric)
    audit['eligible_numeric'] = audit.eligible_source & audit.concentration_mg_kg.gt(0) & np.isfinite(audit.concentration_mg_kg)
    # 1 ppm by mass = 1 mg/kg; 1 microgram/gram = 1 mg/kg. Original units retained.
    audit['decision'] = np.where(audit.eligible_numeric, 'exact_positive_candidate', 'excluded_source_state_or_nonpositive_or_nonexact')
    good = audit[audit.eligible_numeric].copy()
    distinct = good.groupby(KEY).concentration_mg_kg.nunique()
    conflicts = distinct[distinct.gt(1)].reset_index(name='distinct_concentrations')
    conflict_index = pd.MultiIndex.from_frame(conflicts[KEY])
    ambiguous = pd.MultiIndex.from_frame(good[KEY]).isin(conflict_index)
    audit.loc[good.index[ambiguous], 'decision'] = 'excluded_conflicting_sample_analyte_results'
    good = good[~ambiguous].copy()
    duplicates = good.duplicated(KEY)
    audit.loc[good.index[duplicates], 'decision'] = 'collapsed_repeated_identical_sample_analyte_result'
    target = good[~duplicates].copy()
    audit.loc[target.index, 'decision'] = 'included_exact_positive'
    assert not target.duplicated(KEY).any()
    sample_frame = decorate(pd.concat(samples, ignore_index=True))
    assert not sample_frame.duplicated(['programme', 'sample_key']).any()
    save(audit, 'source_record_decisions'); save(conflicts, 'ambiguous_sample_analytes')
    save(target, 'target_records'); save(sample_frame, 'sample_metadata')
    return target, sample_frame, audit


def distributions(target, samples, audit):
    rows = []
    for keys, s in samples.groupby(META, sort=True):
        d = target[target.cohort_id.eq(keys[3])]
        counts = d.groupby('sample_key').size()
        rows.append(dict(zip(META, keys)) | dict(source_samples=len(s), exact_positive_samples=d.sample_key.nunique(),
            exact_positive_analyte_records=len(d), chemicals=d.chemical.nunique(),
            samples_with_at_least_two_exact_positives=int(counts.ge(2).sum()),
            preparation_status='Commodity/portion labels do not verify household washing or edible flesh'))
    cohorts = pd.DataFrame(rows); save(cohorts, 'cohort_coverage')
    summaries = target.groupby(META + ['chemical']).concentration_mg_kg.agg(
        n='size', minimum='min', q25=lambda s:s.quantile(.25), median='median',
        q75=lambda s:s.quantile(.75), maximum='max', distinct_values='nunique').reset_index()
    save(summaries, 'concentration_distributions')
    decisions = audit.groupby(['programme', 'decision']).size().reset_index(name='records')
    assert decisions.records.sum() == len(audit)
    save(decisions, 'record_eligibility_counts')
    return cohorts


def pairs_and_metadata(target, sample=False):
    """Scan every eligible pair and metadata field, recording insufficient cases."""
    rows, candidates, matrices = [], [], {}
    permutations = 199 if sample else 19999
    groups = list(target.groupby(META, sort=True))
    if sample:
        chosen = [x for x in groups if x[0][1] in ['Mango', 'STRAWBERRY', 'Apple']]
        groups = chosen[:3]
    for keys, d in groups:
        context = dict(zip(META, keys))
        # Continue all available-data EDA, including background food cohorts.
        # Scope labels keep those results distinct from the raw-fruit target.
        wide = d.pivot(index='sample_key', columns='chemical', values='concentration_mg_kg')
        # Pairs with <20 marginal observations cannot have 20 complete pairs.
        columns = sorted(wide.columns[wide.notna().sum().ge(20)])
        metadata = d.drop_duplicates('sample_key').set_index('sample_key')
        for chemical in wide.columns:
            a = wide[chemical].dropna()
            for field in ['date_ordinal', 'organic_annotation']:
                meta = metadata.reindex(a.index)
                x = pd.to_datetime(meta.date.replace('', pd.NA), errors='coerce').map(
                    lambda t:t.toordinal() if pd.notna(t) else np.nan) if field == 'date_ordinal' else meta.organic.map(
                        lambda t:1. if fold(t) in ['true', 'yes', 'yes - oui'] else 0. if fold(t) in ['false', 'no', 'no - non'] else np.nan)
                pair = pd.DataFrame({'x':x, 'y':a}).dropna()
                counts = pair.x.value_counts()
                okay = len(pair) >= 20 and pair.y.nunique() >= 2 and (
                    pair.x.nunique() >= 4 if field == 'date_ordinal' else len(counts)==2 and counts.min()>=10)
                if okay:
                    rho, p = previous.correlation(pair.x, pair.y, permutations)
                    rows.append(context | dict(test_type='metadata', feature=field, target=chemical,
                        n=len(pair), spearman_rho=rho, permutation_p=p,
                        inference='Exploratory positive-result subset; date is not time since application; UK unmarked organic is not certified conventional'))
        for a, b in itertools.combinations(columns, 2):
            pair = wide[[a,b]].dropna()
            okay = len(pair) >= 20 and pair[a].nunique() >= 2 and pair[b].nunique() >= 2
            cid = hashlib.sha256((keys[3]+'|'+a+'|'+b).encode()).hexdigest()[:14]
            cluster_ok = okay and len(pair) >= 30 and len(pair.drop_duplicates()) >= 10
            candidates.append(context | dict(analysis_id=cid, feature=a, target=b, n=len(pair),
                unique_profiles=len(pair.drop_duplicates()), correlation_eligible=okay,
                clustering_eligible=cluster_ok, gap='' if cluster_ok else 'Requires >=30 complete positive samples, >=10 joint values and both axes varying'))
            if okay:
                rho, p = previous.correlation(pair[a], pair[b], permutations)
                rows.append(context | dict(test_type='chemical_pair', feature=a, target=b,
                    n=len(pair), spearman_rho=rho, permutation_p=p,
                    inference='Two separately named concentrations in the same sample; no causal interaction or toxicity inference'))
            if cluster_ok:
                matrices[cid] = (context | dict(analysis_id=cid, features=[a,b], profile_type='pair'), pair)
        # One broader profile per cohort: every marginally eligible chemical.
        # Complete-case loss is audited rather than filled with zero.
        if len(columns) >= 3:
            complete = wide[columns].dropna()
            varying = len(complete)>0 and all(complete[c].nunique()>=2 for c in columns)
            cluster_ok = len(complete) >= max(30, 10*len(columns)) and len(complete.drop_duplicates())>=10 and varying
            cid = hashlib.sha256((keys[3]+'|multivariate|'+'|'.join(columns)).encode()).hexdigest()[:14]
            candidates.append(context | dict(analysis_id=cid, feature=' | '.join(columns), target='joint profile',
                n=len(complete), unique_profiles=len(complete.drop_duplicates()), correlation_eligible=False,
                clustering_eligible=cluster_ok, gap='' if cluster_ok else 'Multivariate complete-case coverage/dimensionality insufficient; no imputation'))
            if cluster_ok:
                matrices[cid] = (context | dict(analysis_id=cid, features=columns, profile_type='multivariate'), complete)
        if columns:
            print('Scanned',context['programme'],context['food'], 'eligible cluster profiles',len(matrices),flush=True)
    contrasts = pd.DataFrame(rows)
    if not contrasts.empty:
        contrasts['q_BY'] = stats.false_discovery_control(contrasts.permutation_p, method='by')
        contrasts['q_BH'] = stats.false_discovery_control(contrasts.permutation_p, method='bh')
        contrasts['signal_BY_005'] = contrasts.q_BY.le(.05)
        contrasts['permutations'] = permutations
    save(contrasts, 'association_contrasts')
    save(pd.DataFrame(candidates), 'pair_and_profile_eligibility')
    return contrasts, matrices


def fit_model(method, k, x, seed, starts=10):
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always', ConvergenceWarning)
        if method == 'kmeans':
            model = KMeans(n_clusters=k, n_init=starts, random_state=seed).fit(x)
        else:
            model = GaussianMixture(n_components=k, covariance_type='full', n_init=starts,
                reg_covar=1e-4, max_iter=1000, random_state=seed).fit(x)
    return model, ' | '.join(sorted({str(w.message) for w in caught}))


def cluster_profiles(matrices, sample=False):
    grid, selections, stability, assignments, centres = [], [], [], [], []
    for number, (cid, (context, frame)) in enumerate(matrices.items(), 1):
        raw = frame.to_numpy(dtype=float)
        assert np.isfinite(raw).all() and (raw>0).all()
        logs = np.log10(raw)
        scaler = StandardScaler().fit(logs); x = scaler.transform(logs)
        assert np.all(scaler.var_ > 0)
        models, local = {}, []
        for method in ['kmeans','gmm']:
            for k in range(2 if method=='kmeans' else 1, min(6 if method=='kmeans' else 5, len(frame)//5)+1):
                model, warning = fit_model(method,k,x,SEED,starts=20 if method=='kmeans' else 10)
                labels = model.predict(x); groups, counts = np.unique(labels, return_counts=True)
                converged = bool(getattr(model,'converged_',True)) and not warning
                row = dict(analysis_id=cid, method=method, components=k, n=len(x), dimensions=x.shape[1],
                    distinct_profiles=len(frame.drop_duplicates()), converged=converged, warning=warning,
                    occupied_groups=len(groups), minimum_group_size=int(counts.min()),
                    silhouette=float(silhouette_score(x,labels)) if 1<len(groups)<len(x) else np.nan,
                    bic=float(model.bic(x)) if method=='gmm' else np.nan,
                    inertia=float(model.inertia_) if method=='kmeans' else np.nan)
                grid.append(row); local.append(row); models[(method,k)] = model
        local = pd.DataFrame(local)
        chosen = {}
        for method in ['kmeans','gmm']:
            valid = local[local.method.eq(method)&local.converged&local.occupied_groups.eq(local.components)]
            valid = valid[valid.silhouette.notna()] if method=='kmeans' else valid
            if valid.empty:
                selections.append({k:v for k,v in context.items() if k!='features'} | dict(method=method,status='no_valid_candidate'))
                continue
            winner = valid.loc[valid.silhouette.idxmax() if method=='kmeans' else valid.bic.idxmin()]
            k = int(winner.components); model = models[(method,k)]; labels = model.predict(x)
            chosen[method] = labels
            rng = np.random.default_rng(SEED)
            aris = []
            for repeat in range(3 if sample else 20):
                selected = rng.choice(len(x),int(.8*len(x)),replace=False)
                # Refit preprocessing too: quantify the whole subsample pipeline.
                subscaler = StandardScaler().fit(logs[selected])
                submodel, warning = fit_model(method,k,subscaler.transform(logs[selected]),SEED+repeat+1,starts=5)
                ok = bool(getattr(submodel,'converged_',True)) and not warning
                ari = float(adjusted_rand_score(labels,submodel.predict(subscaler.transform(logs)))) if ok else np.nan
                if ok: aris.append(ari)
                stability.append(dict(analysis_id=cid,method=method,repeat=repeat,components=k,converged=ok,
                    adjusted_rand_to_full_fit=ari,warning=warning))
            median_ari = float(np.median(aris)) if aris else np.nan
            flags = []
            if int(winner.minimum_group_size)<5: flags.append('group_under_five')
            if not np.isfinite(median_ari) or median_ari<.7: flags.append('subsample_ARI_under_0.7')
            if len(aris)<(3 if sample else 20): flags.append('some_refits_failed_convergence')
            if k==1: flags.append('one_component_no_partition')
            baseline = local[local.method.eq('gmm')&local.components.eq(1)].bic.iloc[0]
            selection = {key:value for key,value in context.items() if key!='features'} | dict(
                method=method,status='fitted',features=' | '.join(frame.columns),n=len(frame),dimensions=len(frame.columns),
                components=k,minimum_group_size=int(winner.minimum_group_size),
                median_subsample_ARI=median_ari,silhouette=winner.silhouette,
                bic=winner.bic,bic_improvement_over_one=float(baseline-winner.bic) if method=='gmm' else np.nan,
                review_flags=';'.join(flags),exploratory_partition=not flags)
            selections.append(selection)
            prob = model.predict_proba(x) if method=='gmm' else None
            if prob is not None: assert np.allclose(prob.sum(axis=1),1)
            for i,sample_key in enumerate(frame.index):
                assignments.append(dict(analysis_id=cid,programme=context['programme'],sample_key=sample_key,
                    food=context['food'],matrix_basis=context['matrix_basis'],method=method,cluster=int(labels[i]),
                    maximum_membership_probability=float(prob[i].max()) if prob is not None else np.nan,
                    review_flags=';'.join(flags)))
            for label in sorted(set(labels)):
                group=frame.iloc[labels==label]
                for chemical in frame.columns:
                    centres.append(dict(analysis_id=cid,method=method,cluster=int(label),chemical=chemical,
                        n=len(group),median_mg_kg=float(group[chemical].median()),
                        minimum_mg_kg=float(group[chemical].min()),maximum_mg_kg=float(group[chemical].max())))
        if number<=6 and len(frame.columns)==2 and len(chosen)==2:
            FIGURES.mkdir(parents=True,exist_ok=True)
            fig,axes=eda.plt.subplots(1,2,figsize=(11,4))
            for ax,(method,labels) in zip(axes,chosen.items()):
                ax.scatter(raw[:,0],raw[:,1],c=labels,cmap='viridis',s=25,alpha=.7)
                ax.set(xscale='log',yscale='log',xlabel=frame.columns[0]+' mg/kg',ylabel=frame.columns[1]+' mg/kg',title=method)
            fig.suptitle(context['programme']+' / '+context['food']+'; n='+str(len(frame)))
            fig.text(.05,.01,'Co-positive subset; concentrations define groups. Colours do not indicate human safety.',fontsize=9)
            fig.tight_layout(rect=(0,.05,1,.95));fig.savefig(FIGURES/(cid+'.png'),dpi=160);eda.plt.close(fig)
        print('Clustered',number,'of',len(matrices),context['programme'],context['food'],cid,flush=True)
    for name,rows in [('model_selection_grid',grid),('cluster_selections',selections),('cluster_stability',stability),
                      ('cluster_assignments',assignments),('cluster_concentration_summaries',centres)]:
        save(pd.DataFrame(rows),name)
    return pd.DataFrame(selections)


def byproducts(target):
    """Reuse explicit identity/relationship adapters; never split reported sums."""
    old_output = previous.OUTPUT
    previous.OUTPUT = OUT/'reference_audit'
    try:
        _,identities,links,endpoints,_,_ = previous.health_data()
    finally:
        previous.OUTPUT = old_output
    identity = identities.copy(); identity['chemical']=identity.residue_definition.map(fold)
    mapping = identity.set_index('chemical').unique_reference_uuid.to_dict()
    measured = target[['programme','sample_key','food','matrix_basis','cohort_id','scope','chemical','concentration_mg_kg']].copy()
    measured['reference_uuid']=measured.chemical.map(mapping).fillna('')
    save(measured.groupby(['programme','scope','chemical','reference_uuid']).size().reset_index(name='exact_positive_records'),'identity_coverage')
    parents = measured[measured.reference_uuid.ne('')].rename(columns={'reference_uuid':'parent_reference_uuid','chemical':'parent_measured_name','concentration_mg_kg':'parent_mg_kg'})
    children = measured[measured.reference_uuid.ne('')].rename(columns={'reference_uuid':'metabolite_reference_uuid','chemical':'metabolite_measured_name','concentration_mg_kg':'metabolite_mg_kg'})
    relation = links[links.link_resolved & links.parent_reference_uuid.ne(links.metabolite_reference_uuid)].drop_duplicates(['parent_reference_uuid','metabolite_reference_uuid'])
    linked = parents.merge(relation[['parent_reference_uuid','metabolite_reference_uuid','parent_name','metabolite_name']],on='parent_reference_uuid',how='inner',validate='many_to_many')
    same = linked.merge(children[['programme','sample_key','metabolite_reference_uuid','metabolite_measured_name','metabolite_mg_kg']],
        on=['programme','sample_key','metabolite_reference_uuid'],how='inner',validate='many_to_many')
    same['interpretation']='Explicit reference relation and same-sample measurements; formation pathway and health effect not established'
    save(same,'same_sample_parent_metabolite')
    combined = target[target.chemical.str.contains(r'\((?:partial )?sum\)|sum of',regex=True,case=False)]
    save(combined.groupby(['programme','scope','food','chemical']).size().reset_index(name='reported_sum_records'),'combined_definition_coverage')
    return dict(same_sample_parent_metabolite_rows=len(same),
        fresh_fruit_same_sample_rows=int(same.scope.eq('fresh_fruit_candidate').sum()),
        reported_combined_definition_records=len(combined),
        mapping_policy='Reuse unambiguous exact UK/OpenFoodTox alias identities only; other unmatched programme names remain unresolved')


def association_views(contrasts, target, sample=False):
    """Describe cross-programme agreement and robustness without adding tests."""
    pairs = contrasts[contrasts.test_type.eq('chemical_pair') & contrasts.scope.eq('fresh_fruit_candidate')].copy()
    keys = ['fruit_group','feature','target']
    coverage = pairs.groupby(keys).programme.nunique().rename('programmes_with_pair').reset_index()
    comparison = pairs.merge(coverage,on=keys,validate='many_to_one')
    comparison['interpretation'] = 'Separate monitoring populations/years/portions; agreement is a follow-up lead, not pooled replication or causal proof'
    save(comparison,'cross_programme_pair_comparison')
    sensitivity=[]
    for row in pairs[pairs.signal_BY_005].itertuples(index=False):
        d = target[target.cohort_id.eq(row.cohort_id)]
        wide = d.pivot(index='sample_key',columns='chemical',values='concentration_mg_kg')[[row.feature,row.target]].dropna()
        context = dict(programme=row.programme,food=row.food,cohort_id=row.cohort_id,feature=row.feature,target=row.target,n=len(wide))
        origins=d.drop_duplicates('sample_key').set_index('sample_key').origin
        for origin, group in wide.join(origins).groupby('origin'):
            if len(group)<10: continue
            rho,_=previous.correlation(group[row.feature],group[row.target])
            sensitivity.append(context | dict(check='within source origin',label=origin,value=rho,check_n=len(group)))
        influence=[]
        for i in range(len(wide)):
            subset=wide.iloc[np.arange(len(wide))!=i]
            rho,_=previous.correlation(subset[row.feature],subset[row.target])
            if np.isfinite(rho): influence.append(rho)
        for label,value in [('minimum',min(influence)),('maximum',max(influence))]:
            sensitivity.append(context | dict(check='leave one sample out',label=label,value=value,check_n=len(wide)-1))
        rng=np.random.default_rng(SEED);boot=[]
        for _ in range(50 if sample else 500):
            subset=wide.iloc[rng.integers(0,len(wide),len(wide))]
            rho,_=previous.correlation(subset[row.feature],subset[row.target])
            if np.isfinite(rho): boot.append(rho)
        for label,value in zip(['2.5 percentile','97.5 percentile'],np.quantile(boot,[.025,.975])):
            sensitivity.append(context | dict(check='sample bootstrap; unmeasured farm/batch dependence unresolved',label=label,value=float(value),check_n=len(wide)))
    sensitivity=pd.DataFrame(sensitivity,columns=['programme','food','cohort_id','feature','target','n','check','label','value','check_n'])
    save(sensitivity,'fruit_signal_sensitivity')
    FIGURES.mkdir(parents=True,exist_ok=True)
    display=pairs.assign(strength=pairs.spearman_rho.abs()).nlargest(12,'strength').sort_values('spearman_rho')
    if len(display):
        fig,ax=eda.plt.subplots(figsize=(12,7))
        labels=display.programme+' / '+display.food+'\n'+display.feature+' / '+display.target+'; n='+display.n.astype(str)
        ax.barh(labels,display.spearman_rho,color=np.where(display.signal_BY_005,'#34785c','#a8b6b0'))
        ax.set(xlim=(-1,1),xlabel='Spearman rank correlation in the co-positive subset',title='Largest absolute fresh-fruit pair associations in this exploratory scan')
        ax.axvline(0,color='black',linewidth=.6)
        fig.text(.02,.01,'Selected display only; all tests retained in CSV. Dark green: global BY q <= 0.05. Association does not establish toxicity.',fontsize=9)
        fig.tight_layout(rect=(0,.04,1,1));fig.savefig(FIGURES/'fruit_pair_associations.png',dpi=170);eda.plt.close(fig)
    return dict(fruit_pair_tests=len(pairs),pairs_with_multiple_programmes=int(coverage.programmes_with_pair.gt(1).sum()),
        descriptive_sensitivity_rows=len(sensitivity))


def coverage_and_hashes():
    manifest=pd.read_csv(eda.ACQUISITION/'acquisition_manifest.csv',keep_default_na=False)
    acquired=manifest[manifest.status.eq('acquired')]
    rows=[]
    for r in acquired.itertuples(index=False):
        path=eda.PROJECT_ROOT/r.local_file
        actual=hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual==r.sha256,path
        rows.append(dict(source_id=r.source_id,file=r.local_file,sha256=actual))
    save(pd.DataFrame(rows),'source_hash_verification')
    files=previous.prior('eda_file_completion');tables=previous.prior('eda_table_completion')
    assert len(files)==len(rows)==52 and len(tables)==340
    assert files.status.eq('complete_first_pass').all() and tables.status.eq('complete_first_pass').all()
    assert set(files.local_file)==set(acquired.local_file)
    for path in set(files.output_table) | set(tables.analysis_output):
        assert (eda.PROJECT_ROOT/path).is_file(),path
    assert previous.prior('eda_analysis_errors').empty
    files['extension_status']=files.source_id.map(lambda x:'concentration/association/cluster extension' if x in ['DB090','DB097','DB098','DB099']
        else 'existing completed source-specific EDA retained; not a paired monitoring cohort')
    save(files,'acquired_file_coverage')
    stages=pd.read_csv(eda.PROJECT_ROOT/'research notes/notes/fruit_lifecycle_coverage.csv',keep_default_na=False)
    stages['extension_evidence']='Existing source-specific EDA retained; additional paired stage-specific data required'
    stages.loc[stages.stage_id.eq('L03'),'extension_evidence']='Measured monitoring concentrations extended; farming-product/application history not paired'
    stages.loc[stages.stage_id.eq('L09'),'extension_evidence']='Background EDA retained; cooking not in active raw-fruit pathway'
    stages.loc[stages.stage_id.eq('L10'),'extension_evidence']='Sample preparation/washing unverified; no causal washing reduction estimate'
    save(stages,'stage_data_readiness')
    return len(rows),len(tables)


def export(summary, sample):
    (OUT/'run_summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False),encoding='utf-8')
    if not sample:
        with pd.ExcelWriter(eda.WORKBOOKS/'raw_fruit_eda.xlsx',engine='openpyxl') as writer:
            pd.DataFrame([{'key':k,'value':json.dumps(v) if isinstance(v,(dict,list)) else v} for k,v in summary.items()]).to_excel(writer,sheet_name='Read me',index=False)
            for p in sorted(OUT.glob('*.csv')):
                frame=pd.read_csv(p,keep_default_na=False)
                assert len(frame)<1048575,p
                frame.to_excel(writer,sheet_name=p.stem[:31],index=False)
            for sheet in writer.sheets.values():
                sheet.freeze_panes='A2';sheet.auto_filter.ref=sheet.dimensions
    print(json.dumps(summary,indent=2,allow_nan=False),flush=True)


def main():
    global OUT,FIGURES
    parser=argparse.ArgumentParser();parser.add_argument('--sample',action='store_true');args=parser.parse_args()
    if args.sample: OUT=OUT/'sample';FIGURES=FIGURES/'sample'
    started=time.monotonic();OUT.mkdir(parents=True,exist_ok=True)
    # Meaningful guardrails: qualified/zero results cannot become concentrations.
    assert np.isnan(numeric('<0.01')) and np.isnan(numeric('Tr'))
    assert food_scope('Apple Juice')[0]=='processed_or_other_background'
    assert food_scope('Pineapple (Subtropical and Tropical Fruit)')[1]=='pineapple'
    assert food_scope('Banana Blossoms (Leaf AND Stem Vegetable)')[0]=='other_food_context'
    assert np.isclose(previous.correlation([1,2,3],[3,2,1])[0],-1)
    raw_count,table_count=coverage_and_hashes()
    target,samples,audit=monitoring()
    cohorts=distributions(target,samples,audit)
    contrasts,matrices=pairs_and_metadata(target,args.sample)
    clusters=cluster_profiles(matrices,args.sample)
    metabolites=byproducts(target)
    followup=association_views(contrasts,target,args.sample)
    summary=dict(sample_run=args.sample,raw_files_hash_verified=raw_count,existing_profiled_tables=table_count,
        source_record_rows=len(audit),exact_positive_analyte_records=len(target),source_sample_units=len(samples),
        cohort_labels=len(cohorts),fresh_fruit_cohort_labels=int(cohorts.scope.eq('fresh_fruit_candidate').sum()),
        programmes=target.programme.value_counts().to_dict(),association_tests=len(contrasts),
        association_BY_signals=int(contrasts.signal_BY_005.sum()) if len(contrasts) else 0,
        fresh_fruit_BY_signals=int((contrasts.signal_BY_005 & contrasts.scope.eq('fresh_fruit_candidate')).sum()) if len(contrasts) else 0,
        clustering_profiles=len(matrices),cluster_method_fits=int(clusters.status.eq('fitted').sum()) if len(clusters) else 0,
        fresh_fruit_cluster_method_fits=int((clusters.status.eq('fitted') & clusters.scope.eq('fresh_fruit_candidate')).sum()) if len(clusters) else 0,
        cluster_review_flags=clusters.review_flags.value_counts().to_dict() if len(clusters) and 'review_flags' in clusters else {},
        byproducts=metabolites,association_followup=followup,seed=SEED,permutations=199 if args.sample else 19999,
        cluster_transform='log10 positive mg/kg then within-cohort StandardScaler',
        cluster_search='K-means k=2..6 silhouette; full-covariance EM/GMM k=1..5 BIC',
        cluster_subsample_refits=3 if args.sample else 20,
        cluster_subsample_fraction=.8,
        multiplicity='Global BY primary and BH sensitivity across all tests in this extension; separate exploratory family from the earlier pass',
        interpretation='Concentrations define clusters; no held-out target prediction, clinical labels, chemical-reaction proof or safety classes',
        preparation='Fresh-fruit candidate is a commodity-label classification; washed state and edible-part basis remain source-specific unresolved fields',
        environment=dict(python=platform.python_version(),numpy=np.__version__,pandas=pd.__version__,sklearn=sklearn_version),
        elapsed_seconds=round(time.monotonic()-started,2))
    export(summary,args.sample)


if __name__=='__main__':
    with threadpool_limits(limits=1):main()
