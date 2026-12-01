"""Build linked T1 research views from validated EDA exports, preserving sources.

Run --sample first. This is consolidation, not another inference/model fit.
It retains source labels and scope; monitoring fruit is not assumed washed flesh.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

import eda

ROOT = eda.PROJECT_ROOT
OUTPUT = ROOT / 'data/processed/t1'
SOURCES = {
    'measurements': 'EDA/tables/raw_fruit/target_records.csv',
    'source_decisions': 'EDA/tables/raw_fruit/source_record_decisions.csv',
    'chemicals': 'EDA/tables/monitoring_followup/full_identity_audit.csv',
    'aliases': 'EDA/tables/monitoring_followup/identity_alias_candidates.csv',
    'sample_reporting_states': 'EDA/tables/monitoring_followup/sample_reporting_states.csv',
    'associations': 'EDA/tables/raw_fruit/association_contrasts.csv',
    'parent_metabolite': 'EDA/tables/monitoring_followup/expanded_same_sample_parent_metabolite.csv',
    'origin_associations': 'EDA/tables/monitoring_followup/origin_concentration_tests.csv',
    'origin_groups': 'EDA/tables/monitoring_followup/origin_concentration_groups.csv',
    'cluster_profiles': 'EDA/tables/raw_fruit/cluster_selections.csv',
}
SAMPLE_KEY = ['programme', 'sample_key']
OBSERVATION_KEY = ['programme', 'sample_key', 'food', 'matrix_basis', 'chemical']


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def identifier(prefix, values):
    """Hash explicit source keys; all original keys remain as separate columns."""
    content = json.dumps(list(values), ensure_ascii=False, separators=(',', ':'))
    return prefix + hashlib.sha256(content.encode('utf-8')).hexdigest()[:24]


def ids(frame, prefix, columns):
    return [identifier(prefix, values) for values in frame[columns].itertuples(index=False, name=None)]


def source_view(name):
    path = ROOT / SOURCES[name]
    frame = pd.read_csv(path, dtype=str, keep_default_na=False)
    # Retain source values lexically; pandas must not turn qualifiers/empty strings
    # into synthetic numbers, booleans or missing scientific measurements.
    frame['source_table'] = SOURCES[name]
    frame['source_row_number'] = np.arange(2, len(frame) + 2)
    return frame


def load():
    manifest = []
    for name, relative in SOURCES.items():
        path = ROOT / relative
        if not path.is_file():
            raise FileNotFoundError(f'Required validated EDA input missing: {relative}')
        manifest.append(dict(source_name=name, path=relative, bytes=path.stat().st_size, sha256=digest(path)))
    for relative, key in [
        ('EDA/tables/raw_fruit/validation.json', 'validation_status'),
        ('EDA/tables/monitoring_followup/validation.json', 'status'),
    ]:
        path = ROOT / relative
        status = json.loads(path.read_text(encoding='utf-8'))
        if status.get(key) != 'passed':
            raise ValueError(f'Upstream validation has not passed: {relative}')
        manifest.append(dict(source_name='validation', path=relative, bytes=path.stat().st_size, sha256=digest(path)))
    raw_manifest = eda.ACQUISITION / 'acquisition_manifest.csv'
    raw = pd.read_csv(raw_manifest, dtype=str, keep_default_na=False)
    acquired = raw[raw.status.eq('acquired')]
    for row in acquired.itertuples(index=False):
        assert digest(ROOT / row.local_file) == row.sha256, row.local_file
    manifest.append(dict(source_name='raw_acquisition_manifest', path=raw_manifest.relative_to(ROOT).as_posix(),
        bytes=raw_manifest.stat().st_size, sha256=digest(raw_manifest)))
    return {name: source_view(name) for name in SOURCES}, pd.DataFrame(manifest)


def sample_selection(frames):
    """Keep whole source units: positives, trace/nondetection and linked pairs."""
    samples = frames['sample_reporting_states']
    chosen = []
    for _, group in samples.groupby('programme', sort=True):
        fresh = group[group.scope.eq('fresh_fruit_candidate')]
        chosen.append(fresh.head(2))
        chosen.append(fresh[fresh.fruit_group.eq('orange')].head(2))
        for state in ['exact_positive_reported', 'trace_only_no_exact_positive',
                      'source_nondetect_marker_no_named', 'canada_all_screen_counts_zero_no_named']:
            chosen.append(fresh[fresh.reporting_state.eq(state)].head(1))
    pairs = frames['parent_metabolite']
    linked_keys = pairs[pairs.scope.eq('fresh_fruit_candidate')][SAMPLE_KEY].drop_duplicates().head(4)
    chosen.append(samples.merge(linked_keys, on=SAMPLE_KEY, validate='one_to_one'))
    selected = pd.concat(chosen, ignore_index=True).drop_duplicates(SAMPLE_KEY)
    keys = pd.MultiIndex.from_frame(selected[SAMPLE_KEY])
    for name in ['measurements', 'parent_metabolite']:
        frame = frames[name]
        frames[name] = frame[pd.MultiIndex.from_frame(frame[SAMPLE_KEY]).isin(keys)].copy()
    frames['sample_reporting_states'] = selected
    cohorts = set(selected.cohort_id)
    for name in ['associations', 'origin_associations', 'origin_groups', 'cluster_profiles']:
        frames[name] = frames[name][frames[name].cohort_id.isin(cohorts)].copy()
    return frames


def consolidate(frames):
    measurements = frames['measurements'].copy()
    chemicals = frames['chemicals'].copy()
    samples = frames['sample_reporting_states'].copy()
    decisions = frames['source_decisions']
    assert chemicals.chemical.is_unique and not samples.duplicated(SAMPLE_KEY).any()
    assert not measurements.duplicated(OBSERVATION_KEY).any()
    numeric = pd.to_numeric(measurements.concentration_mg_kg, errors='raise')
    assert numeric.gt(0).all() and np.isfinite(numeric).all()
    assert measurements.eligible_numeric.eq('True').all()
    # Source `decision` in the earlier target export predates its audit's final
    # label. Preserve it, and validate eligibility against the final decision audit.
    audit = decisions[['programme', 'source_row_in_adapter', 'decision']].rename(columns={'decision': 'consolidation_status'})
    assert not audit.duplicated(['programme', 'source_row_in_adapter']).any()
    measurements = measurements.merge(audit, on=['programme', 'source_row_in_adapter'],
        how='left', validate='one_to_one', indicator='_audit_match')
    assert measurements._audit_match.eq('both').all()
    assert measurements.consolidation_status.eq('included_exact_positive').all()
    measurements = measurements.drop(columns='_audit_match')

    chemicals['chemical_id'] = ids(chemicals, 'C_', ['chemical'])
    chemicals['identity_match_status'] = chemicals.match_status
    chemicals['identity_scope'] = 'Exact reference alias for a reported analyte/residue-definition label; not an exposure or toxicity conclusion'
    assert chemicals.chemical_id.is_unique
    identity_columns = ['chemical', 'chemical_id', 'reference_uuid', 'identity_match_status', 'candidate_count',
        'reference_name', 'validated_casrn', 'composite_definition_candidate']
    measurements = measurements.merge(chemicals[identity_columns], on='chemical', how='left',
        validate='many_to_one', indicator='_identity_match')
    assert measurements._identity_match.eq('both').all()
    measurements = measurements.drop(columns='_identity_match')
    measurements['observation_id'] = ids(measurements, 'O_', OBSERVATION_KEY)
    measurements['sample_id'] = ids(measurements, 'S_', SAMPLE_KEY)
    measurements['concentration_unit'] = 'mg/kg'
    measurements['edible_part_status'] = 'unresolved_source_matrix'
    measurements['washing_status'] = 'unresolved'
    measurements['stage_status'] = 'source_monitoring_stage_unresolved'
    measurements['evidence_type'] = 'measured_exact_positive'
    assert measurements.observation_id.is_unique

    samples['sample_id'] = ids(samples, 'S_', SAMPLE_KEY)
    samples['edible_part_status'] = 'unresolved_source_matrix'
    samples['washing_status'] = 'unresolved'
    assert samples.sample_id.is_unique and set(measurements.sample_id).issubset(samples.sample_id)
    metadata = samples[['sample_id', 'food', 'matrix_basis', 'cohort_id']].rename(columns={
        c: 'sample_' + c for c in ['food', 'matrix_basis', 'cohort_id']})
    checked = measurements.merge(metadata, on='sample_id', validate='many_to_one')
    for column in ['food', 'matrix_basis', 'cohort_id']:
        assert checked[column].eq(checked['sample_' + column]).all(), column

    associations = frames['associations'].copy()
    association_keys = ['programme', 'food', 'matrix_basis', 'test_type', 'feature', 'target']
    associations['association_id'] = ids(associations, 'A_', association_keys)
    associations['stage_status'] = 'source_monitoring_stage_unresolved'
    associations['evidence_type'] = 'exploratory_association_result'
    associations['result_scope'] = 'Original full source-cohort result; not inference on this consolidated view or pilot subset'
    assert associations.association_id.is_unique

    parent = frames['parent_metabolite'].copy()
    parent['pair_id'] = ids(parent, 'PM_', SAMPLE_KEY + ['parent_measured_name', 'metabolite_measured_name'])
    parent['sample_id'] = ids(parent, 'S_', SAMPLE_KEY)
    lookup = measurements[['programme', 'sample_key', 'chemical', 'observation_id', 'reference_uuid', 'concentration_mg_kg']]
    for role, field in [('parent', 'parent_measured_name'), ('metabolite', 'metabolite_measured_name')]:
        view = lookup.rename(columns={'chemical': field, 'observation_id': role + '_observation_id',
            'reference_uuid': role + '_resolved_reference_uuid', 'concentration_mg_kg': role + '_source_concentration'})
        parent = parent.merge(view, on=SAMPLE_KEY + [field], how='left', validate='many_to_one')
        assert parent[role + '_observation_id'].notna().all()
        assert parent[role + '_reference_uuid'].eq(parent[role + '_resolved_reference_uuid']).all()
        assert np.allclose(pd.to_numeric(parent[role + '_mg_kg']), pd.to_numeric(parent[role + '_source_concentration']))
        parent = parent.drop(columns=[role + '_resolved_reference_uuid', role + '_source_concentration'])
    parent['stage_status'] = 'source_monitoring_stage_unresolved'
    assert parent.pair_id.is_unique

    aliases = frames['aliases'].merge(chemicals[['chemical', 'chemical_id']], on='chemical', validate='many_to_one')
    result = {name: frames[name].copy() for name in ['origin_associations', 'origin_groups', 'cluster_profiles']}
    for frame in result.values():
        frame['result_scope'] = 'Original full source-cohort result; no recomputed inference or model fit'
    result.update(measurements=measurements, chemicals=chemicals, sample_reporting_states=samples,
        associations=associations, parent_metabolite=parent, aliases=aliases)
    return result


def validate_and_export(frames, output, manifest, sample):
    output.mkdir(parents=True, exist_ok=True)
    for row in manifest.itertuples(index=False):
        assert digest(ROOT / row.path) == row.sha256, row.path
    source_counts = {name: len(frame) for name, frame in frames.items()}
    assert source_counts['chemicals'] == 309
    assert frames['chemicals'].reference_uuid.ne('').sum() == 181
    if not sample:
        assert source_counts['measurements'] == 20943
        assert source_counts['sample_reporting_states'] == 13730
        assert source_counts['associations'] == 254 and source_counts['parent_metabolite'] == 48
        assert source_counts['origin_associations'] == 37 and source_counts['cluster_profiles'] == 74
        counts = frames['sample_reporting_states'].exact_positive_analytes.astype(int)
        assert counts.sum() == source_counts['measurements']
    # Preserve every original input column value, not just aggregate row counts.
    for name in ['measurements', 'chemicals', 'sample_reporting_states', 'associations', 'parent_metabolite']:
        original = pd.read_csv(ROOT / SOURCES[name], dtype=str, keep_default_na=False)
        frame = frames[name]
        row_numbers = frame.source_row_number.astype(int).to_numpy() - 2
        expected = original.iloc[row_numbers].reset_index(drop=True)
        actual = frame[original.columns].reset_index(drop=True).astype(str)
        pd.testing.assert_frame_equal(actual, expected, check_dtype=False)
    for name, frame in frames.items():
        frame.to_csv(output / (name + '.csv'), index=False, encoding='utf-8-sig')
    manifest.to_csv(output / 'source_manifest.csv', index=False, encoding='utf-8-sig')
    for row in manifest.itertuples(index=False):
        assert digest(ROOT / row.path) == row.sha256, row.path
    validation = dict(status='passed', generated_sample=sample, contract_version=1, counts=source_counts,
        source_files=len(manifest), input_sha256_unchanged=True, source_column_values_preserved=True,
        observation_ids_unique=True, sample_and_chemical_foreign_keys_valid=True,
        parent_metabolite_observation_links_valid=True, identity_policy='181 uniquely exact-matched reference aliases / 309 labels',
        concentration_scope='Exact positive measurements only; absent/trace/nondetected concentrations not imputed',
        sample_scope='Sample/portion reporting states retained separately; no claim of measured household washing or edible flesh',
        original_inference_preserved=True)
    (output / 'validation.json').write_text(json.dumps(validation, indent=2), encoding='utf-8')
    print(json.dumps(validation, indent=2), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sample', action='store_true', help='Representative source units; isolate outputs in sample/')
    args = parser.parse_args()
    frames, manifest = load()
    if args.sample:
        frames = sample_selection(frames)
    consolidated = consolidate(frames)
    validate_and_export(consolidated, OUTPUT / 'sample' if args.sample else OUTPUT, manifest, args.sample)


if __name__ == '__main__':
    main()
