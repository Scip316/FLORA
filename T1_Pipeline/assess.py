"""Retrieve sourced T1 findings for a crop and optional manufacturer products.

This research prototype does not predict a fruit residue from an applied product
or turn an exploratory association into a health/safety classification.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
TABLE_ROOT = ROOT / 'data/derived/T1/evidence'
CATALOGUE_ROOT = ROOT / 'data/catalogues'
STUDIES = ROOT / 'research notes/notes/orange_treatment_studies.csv'
PAIRED_MEASUREMENTS = ROOT / 'research notes/notes/orange_paired_measurements.csv'
INPUT_COLUMNS = ['crop', 'product_id', 'scenario_id', 'actual_product_mass_g']
REQUIRED = {
    'measurements': ['observation_id', 'programme', 'sample_key', 'food', 'fruit_group',
        'scope', 'matrix_basis', 'chemical', 'concentration_mg_kg', 'unit_original',
        'value_original', 'reference_uuid', 'identity_match_status', 'source_table'],
    'chemicals': ['chemical', 'reference_uuid'],
    'sample_reporting_states': ['programme', 'sample_key', 'food', 'fruit_group', 'scope',
        'matrix_basis', 'reporting_state'],
    'associations': ['programme', 'food', 'fruit_group', 'scope', 'matrix_basis',
        'feature', 'target', 'n', 'spearman_rho', 'q_BY', 'source_table'],
    'parent_metabolite': ['programme', 'sample_key', 'food', 'fruit_group', 'scope',
        'matrix_basis', 'parent_measured_name', 'metabolite_measured_name'],
    'source_manifest': [],
}


def key(value):
    return re.sub(r'\s+', ' ', str(value).strip().casefold())


def read_csv(path, required):
    if not path.is_file():
        raise ValueError(f'Required input is missing: {path}. Run the consolidation or label collection first.')
    columns = pd.read_csv(path, nrows=0).columns
    lexical = {c: str for c in columns if c.endswith('_original') or c == 'value_original'}
    frame = pd.read_csv(path, keep_default_na=False, dtype=lexical)
    missing = set(required) - set(frame.columns)
    if missing:
        raise ValueError(f'{path.name} is missing required columns: {", ".join(sorted(missing))}')
    return frame


def records(frame):
    return frame.astype(object).where(pd.notna(frame), None).to_dict('records')


def fingerprint(path, role):
    path = path.resolve()
    display = path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)
    return dict(role=role, file=display, sha256=hashlib.sha256(path.read_bytes()).hexdigest(), bytes=path.stat().st_size)


def load_inputs(table_root=TABLE_ROOT, catalogue_root=CATALOGUE_ROOT):
    path = table_root / 'validation.json'
    if not path.is_file():
        raise ValueError(f'Consolidation validation is missing: {path}')
    validation = json.loads(path.read_text(encoding='utf-8'))
    if validation.get('status') != 'passed' or validation.get('generated_sample') is not False:
        raise ValueError('T1 requires a passed full consolidation; pilot/incomplete outputs cannot be used.')
    if validation.get('input_sha256_unchanged') is not True:
        raise ValueError('Consolidation input integrity is not verified; rebuild the research tables before assessment.')
    frames = {name: read_csv(table_root / (name + '.csv'), columns)
              for name, columns in REQUIRED.items()}
    counts = validation.get('counts', {})
    for name in ['measurements', 'chemicals', 'sample_reporting_states', 'associations', 'parent_metabolite']:
        if counts.get(name) != len(frames[name]):
            raise ValueError(f'Consolidated {name} count disagrees with its validation record.')
    values = pd.to_numeric(frames['measurements'].concentration_mg_kg, errors='raise')
    if not values.map(math.isfinite).all() or not values.gt(0).all():
        raise ValueError('The selected positive-concentration view contains invalid or nonpositive values.')
    if not frames['measurements'].observation_id.is_unique:
        raise ValueError('Duplicate consolidated observation identifiers.')
    frames['measurements']['concentration_mg_kg'] = values
    frames['products'] = read_csv(catalogue_root / 'manufacturer_products.csv',
        ['product_id', 'product_name', 'manufacturer', 'market', 'label_url'])
    frames['ingredients'] = read_csv(catalogue_root / 'manufacturer_ingredients.csv',
        ['product_id', 'chemical', 'amount_value', 'amount_unit', 'quantity_basis', 'source_url'])
    frames['usage'] = read_csv(catalogue_root / 'usage_scenarios.csv',
        ['scenario_id', 'product_id', 'fruit_group', 'source_url', 'provenance', 'status'])
    if not frames['products'].product_id.is_unique or not frames['usage'].scenario_id.is_unique:
        raise ValueError('Product or usage-scenario identifiers are not unique.')
    ids = set(frames['products'].product_id)
    if not set(frames['ingredients'].product_id).issubset(ids) or not set(frames['usage'].product_id).issubset(ids):
        raise ValueError('Ingredient/scenario rows refer to unknown products.')
    paths = [(table_root / (name+'.csv'), 'consolidated '+name) for name in REQUIRED]
    paths += [(path, 'consolidation validation')]
    paths += [(catalogue_root / name, 'curated manufacturer input') for name in
              ['manufacturer_products.csv','manufacturer_ingredients.csv','usage_scenarios.csv']]
    frames['input_manifest'] = pd.DataFrame([fingerprint(p, role) for p, role in paths])
    return frames


def number(value, label):
    if value is None or str(value).strip() == '':
        return None
    try:
        result = float(value)
    except (TypeError, ValueError):
        raise ValueError(f'{label} must be a finite, nonnegative number in grams.') from None
    if not math.isfinite(result) or result < 0:
        raise ValueError(f'{label} must be a finite, nonnegative number in grams.')
    return result


def parse_excel(path):
    try:
        rows = pd.read_excel(path, sheet_name='Assessment', keep_default_na=False)
    except (OSError, ValueError) as exc:
        raise ValueError(f'Cannot read the Assessment sheet: {exc}') from exc
    if set(rows.columns) != set(INPUT_COLUMNS):
        raise ValueError('Assessment columns must be: ' + ', '.join(INPUT_COLUMNS))
    rows = rows[rows.apply(lambda r: any(str(v).strip() for v in r), axis=1)]
    crops = {str(v).strip() for v in rows.crop if str(v).strip()}
    if len(crops) != 1:
        raise ValueError('Assessment must identify exactly one crop; repeat it on product rows if needed.')
    crop = next(iter(crops))
    requests = []
    for row in rows.itertuples(index=False):
        pid = str(row.product_id).strip()
        mass = number(row.actual_product_mass_g, 'actual_product_mass_g')
        scenario = str(row.scenario_id).strip()
        if not pid:
            if mass is not None or scenario:
                raise ValueError('A scenario or mass override requires a product_id on the same row.')
            continue
        requests.append(dict(product_id=pid, scenario_id=scenario, actual_product_mass_g=mass))
    return crop, requests


def crop_rows(frame, crop):
    return frame[frame.fruit_group.map(key).eq(crop) | frame.food.map(key).eq(crop)].copy()


def resolve_crop(requested, measurements):
    crop = key(requested)
    aliases = {'oranges': 'orange', 'apples': 'apple', 'bananas': 'banana',
               'strawberries': 'strawberry', 'mangoes': 'mango', 'grapes': 'grape'}
    crop = aliases.get(crop, crop)
    selected = crop_rows(measurements, crop)
    if selected.empty:
        options = sorted({str(v) for v in measurements.fruit_group if str(v).strip()})
        raise ValueError(f'No concentration evidence for crop {requested!r}. Available fruit groups: ' + ', '.join(options))
    return crop, selected


def ingredient_load(ingredient, product_mass_g):
    """Only an explicitly declared mass fraction can convert product grams."""
    unit = key(ingredient.get('amount_unit', ''))
    basis = key(ingredient.get('quantity_basis', ''))
    declared = key(ingredient.get('declared_basis', ''))
    percent_unit = unit in ['%', '% w/w', '%w/w', 'percent w/w', 'mass_percent']
    explicit_mass = basis in ['100 g product', 'per 100 g product'] or (
        'w/w' in unit and basis in ['100 g', '100 g of product'])
    # A mass-basis field never overrides an explicitly conflicting w/v unit.
    conflicting = 'w/v' in unit or 'w/v' in declared or 'g/l' in unit or 'volume' in declared
    if not percent_unit or not explicit_mass or conflicting:
        return None, 'No compatible explicit mass-per-mass basis; volume, unspecified percent and salt/base equivalences are not inferred.'
    try:
        percent = float(ingredient.get('amount_value', ''))
    except (ValueError, TypeError):
        return None, 'Declared percentage is missing or nonnumeric.'
    if not math.isfinite(percent) or not 0 <= percent <= 100:
        raise ValueError('Declared ingredient percentage must be finite and between zero and 100.')
    if product_mass_g is None:
        return None, 'No actual product mass supplied; the label usage scenario is retained without inventing an application total.'
    return product_mass_g * percent / 100, 'Calculated declared ingredient mass for user-reported product grams; not food residue, absorbed dose or proof of actual application.'


def assess(frames, requested_crop, requests, studies_path=STUDIES, paired_measurements_path=PAIRED_MEASUREMENTS):
    crop, measured = resolve_crop(requested_crop, frames['measurements'])
    pids = [r['product_id'] for r in requests]
    if len(set(pids)) != len(pids):
        raise ValueError('Use one row per product; duplicate product rows cannot represent an application history in this prototype.')
    unknown = set(pids) - set(frames['products'].product_id)
    if unknown:
        options = ', '.join(frames['products'].product_id)
        raise ValueError('Unknown product_id: ' + ', '.join(sorted(unknown)) + '. Available: ' + options)
    products = frames['products'][frames['products'].product_id.isin(pids)].copy()
    ingredients = frames['ingredients'][frames['ingredients'].product_id.isin(pids)].copy()
    scenarios = []
    gaps = [
        'Monitoring sample commodity/portion labels do not establish household washing or edible-flesh preparation.',
        'Selected manufacturer products are not linked to the measured monitoring batches; ingredient matching is retrieval only.',
        'Paired product/application-to-fruit, before/after washing and dietary/internal-dose outcomes remain incomplete.',
        'Associations and parent/metabolite references do not establish chemical reaction, combined toxicity or clinical harm.',
    ]
    loads = []
    for request in requests:
        pid = request['product_id']
        mass = number(request.get('actual_product_mass_g'), f'{pid} actual_product_mass_g')
        options = frames['usage'][frames['usage'].product_id.eq(pid) & frames['usage'].fruit_group.map(key).eq(crop)]
        sid = request.get('scenario_id', '')
        if sid:
            options = options[options.scenario_id.eq(sid)]
            if options.empty:
                raise ValueError(f'Scenario {sid!r} does not match product {pid!r} and crop {crop!r}.')
        if options.empty:
            gaps.append(f'No curated usage scenario for {pid} / {crop}; no usage or dilution is inferred.')
        selection_status = 'user_selected_scenario' if sid else 'automatic_single_label_scenario' if len(options)==1 else 'alternative_scenarios_method_unresolved'
        for option in records(options):
            option['selection_status'] = selection_status
            option['application_status'] = 'Scenario assumption/source direction; actual treatment not established'
            scenarios.append(option)
        if len(options)>1:
            gaps.append(f'{pid} has multiple label methods; scenarios are alternatives, not jointly assumed applications. Select a scenario_id when the method is known.')
        for ingredient in records(ingredients[ingredients.product_id.eq(pid)]):
            amount, detail = ingredient_load(ingredient, mass)
            loads.append(dict(product_id=pid, chemical=ingredient['chemical'],
                chemical_form=ingredient.get('chemical_form', ''),
                actual_product_mass_g=mass, declared_ingredient_mass_g=amount,
                source_url=ingredient['source_url'], quantity_basis=ingredient['quantity_basis'],
                interpretation=detail))
    unidentified = ingredients.chemical.map(key).eq('other ingredients (undisclosed mixture)')
    if 'identity_status' in ingredients:
        unidentified = unidentified | ingredients.identity_status.map(key).eq('unresolved mixture')
    selected_chemicals = {key(v) for v in ingredients.loc[~unidentified, 'chemical']}
    if unidentified.any():
        gaps.append('Manufacturer labels declare an undisclosed other-ingredient remainder. Its constituents and individual quantities are unknown; the aggregate is retained in composition but is not an identified analyte.')
    identity_links = []
    for ingredient in records(ingredients):
        chemical = key(ingredient['chemical'])
        references = frames['chemicals'][frames['chemicals'].chemical.map(key).eq(chemical)]
        label_cas = str(ingredient.get('casrn_as_labelled', '')).strip()
        reference_cas = {str(v).strip() for v in references.get('validated_casrn', pd.Series(dtype=str)) if str(v).strip()}
        status = 'nominal_name_retrieval_only'
        if chemical not in selected_chemicals:
            status = 'undisclosed_aggregate_unresolved'
        elif label_cas and reference_cas and label_cas not in reference_cas:
            status = 'label_reference_CAS_conflict_do_not_merge'
            gaps.append(f'{ingredient["product_id"]} declares {ingredient["chemical"]} with label CAS {label_cas}, while the same-name research reference has {" | ".join(sorted(reference_cas))}. Form/identity equivalence is unresolved; retrieval uses the nominal name without substituting CAS or converting salt/base quantities.')
        elif label_cas and reference_cas:
            status = 'nominal_name_and_CAS_agree_form_applicability_still_requires_review'
        if 'unresolved' in key(ingredient.get('identity_status', '')) and chemical in selected_chemicals:
            gaps.append(f'{ingredient["product_id"]} ingredient identity remains unresolved in the source record: {ingredient["identity_status"]}.')
        identity_links.append(dict(product_id=ingredient['product_id'],chemical=ingredient['chemical'],
            chemical_form=ingredient.get('chemical_form', ''),label_casrn=label_cas,
            research_reference_casrn=' | '.join(sorted(reference_cas)),match_status=status,
            source_url=ingredient['source_url'],
            interpretation='Product-to-reference retrieval audit; monitoring samples are not attributed to this formulation.'))
    relevant = measured if not requests else measured[measured.chemical.map(key).isin(selected_chemicals)]
    summaries = []
    for columns, group in relevant.groupby(['programme', 'food', 'matrix_basis', 'chemical'], sort=True):
        values = group.concentration_mg_kg
        summaries.append(dict(zip(['programme', 'food', 'matrix_basis', 'chemical'], columns)) | dict(
            source_scopes=' | '.join(sorted(set(group.scope))),
            observations=len(group), source_sample_units=group.sample_key.nunique(),
            minimum_mg_kg=float(values.min()), median_mg_kg=float(values.median()), maximum_mg_kg=float(values.max()),
            reference_uuids=' | '.join(sorted({x for x in group.reference_uuid if x})),
            source_tables=' | '.join(sorted(set(group.source_table))),
            interpretation='Conditional on exact reported positive results; not all-fruit mean, washed-flesh estimate or product-specific prediction'))
    if requests and relevant.empty:
        gaps.append('No exact-name measured concentration match for the selected declared ingredients in this crop.')
    missing = selected_chemicals - {key(v) for v in relevant.chemical}
    if missing:
        gaps.append('No same-name measured crop result for: ' + ', '.join(sorted(missing)) + '; absence of a match is not a nondetection.')
    associations = crop_rows(frames['associations'], crop)
    if requests:
        associations = associations[associations.feature.map(key).isin(selected_chemicals) | associations.target.map(key).isin(selected_chemicals)]
    pairs = crop_rows(frames['parent_metabolite'], crop)
    if requests:
        pairs = pairs[pairs.parent_measured_name.map(key).isin(selected_chemicals) | pairs.metabolite_measured_name.map(key).isin(selected_chemicals)]
    if pairs.empty:
        gaps.append('No separately co-measured parent/metabolite pair for this selected crop/ingredient view.')
    states = crop_rows(frames['sample_reporting_states'], crop)
    state_summary = states.groupby(['programme', 'food', 'matrix_basis', 'reporting_state']).size().reset_index(name='sample_units')
    chemistry = frames['chemicals'][frames['chemicals'].chemical.map(key).isin(
        selected_chemicals if requests else {key(v) for v in measured.chemical})]
    studies = pd.DataFrame()
    if studies_path.is_file():
        available = read_csv(studies_path, ['fruit_group'])
        studies = available[available.fruit_group.map(key).isin([crop, 'citrus' if crop in ['orange','lemon','lime','grapefruit','tangerine'] else crop])]
    else:
        gaps.append('Paired-treatment study inventory is not yet populated locally.')
    treatment_measurements = pd.DataFrame()
    if paired_measurements_path.is_file():
        available = read_csv(paired_measurements_path, ['fruit_group', 'chemical', 'parent_chemical',
            'matrix_basis', 'value_original', 'qualifier', 'concentration_mg_kg', 'source_url', 'limits'])
        treatment_measurements = available[available.fruit_group.map(key).isin(
            [crop, 'citrus' if crop in ['orange','lemon','lime','grapefruit','tangerine'] else crop])]
        if requests:
            treatment_measurements = treatment_measurements[
                treatment_measurements.chemical.map(key).isin(selected_chemicals) |
                treatment_measurements.parent_chemical.map(key).isin(selected_chemicals)]
    if treatment_measurements.empty:
        gaps.append('No extracted paired-treatment measurement rows for the selected crop/ingredients; no washing or storage factor is inferred.')
    input_manifest = records(frames['input_manifest'])
    for path, role in [(studies_path, 'curated paired-study inventory'),
                       (paired_measurements_path, 'curated treatment measurements')]:
        if path.is_file():
            input_manifest.append(fingerprint(path, role))
    return dict(
        assessment_type='source-linked research retrieval prototype', crop=crop, requested_crop=requested_crop,
        retrieved_evidence_scopes=sorted(set(measured.scope)),
        mode='product-and-crop' if requests else 'produce-only',
        generated_at_utc=datetime.now(timezone.utc).isoformat(),
        selected_products=records(products), declared_ingredients=records(ingredients),
        product_identity_links=identity_links,
        usage_scenarios=scenarios, application_mass_calculations=loads,
        measured_concentration_summaries=summaries,
        measured_concentration_records=records(relevant), sample_reporting_states=records(state_summary),
        exploratory_associations=records(associations), measured_parent_metabolite_pairs=records(pairs),
        chemical_reference_coverage=records(chemistry), paired_treatment_studies=records(studies),
        paired_treatment_measurements=records(treatment_measurements),
        source_manifest=records(frames['source_manifest']),
        assessment_input_manifest=input_manifest, requested_product_inputs=requests,
        gaps=gaps,
        interpretation='Source-linked findings with declared assumptions; no predicted food residue, safety classification, disease probability or product-substitution recommendation.')


def write_outputs(result, output_dir):
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir/'t1_assessment.json'
    workbook_path = output_dir/'t1_assessment.xlsx'
    if json_path.exists() or workbook_path.exists():
        raise ValueError(f'Assessment output already exists in {output_dir}; choose a new output directory.')
    text = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)
    tables = {
        'Products': 'selected_products', 'Declared ingredients': 'declared_ingredients',
        'Product identity links': 'product_identity_links',
        'Usage scenarios': 'usage_scenarios', 'Applied mass calculations': 'application_mass_calculations',
        'Concentration summary': 'measured_concentration_summaries',
        'Observed records': 'measured_concentration_records', 'Reporting states': 'sample_reporting_states',
        'Associations': 'exploratory_associations', 'Parent metabolite pairs': 'measured_parent_metabolite_pairs',
        'Chemical reference coverage': 'chemical_reference_coverage', 'Treatment studies': 'paired_treatment_studies',
        'Treatment measurements': 'paired_treatment_measurements',
        'Source manifest': 'source_manifest',
        'Assessment input manifest': 'assessment_input_manifest',
    }
    with pd.ExcelWriter(workbook_path, engine='openpyxl') as writer:
        pd.DataFrame([{'field': k, 'value': result[k]} for k in ['assessment_type','crop','mode','generated_at_utc','interpretation']]).to_excel(writer, sheet_name='Read me', index=False)
        pd.DataFrame({'gap': result['gaps']}).to_excel(writer, sheet_name='Gaps', index=False)
        for title, field in tables.items():
            frame = pd.DataFrame(result[field])
            if frame.empty:
                frame = pd.DataFrame({'status': ['No matching source rows; see Gaps and scope notes.']})
            frame.to_excel(writer, sheet_name=title, index=False)
        for sheet in writer.sheets.values():
            sheet.freeze_panes='A2'; sheet.auto_filter.ref=sheet.dimensions
    json_path.write_text(text, encoding='utf-8')
    return json_path, workbook_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--crop', help='Fruit group or exact source commodity label, for example orange.')
    parser.add_argument('--products', nargs='*', default=[], metavar='PRODUCT_ID')
    parser.add_argument('--product-mass-g', action='append', default=[], metavar='PRODUCT_ID=GRAMS')
    parser.add_argument('--input', type=Path, help='Excel workbook with an Assessment sheet.')
    parser.add_argument('--output-dir', type=Path)
    parser.add_argument('--table-root', type=Path, default=TABLE_ROOT)
    parser.add_argument('--catalogue-root', type=Path, default=CATALOGUE_ROOT)
    args = parser.parse_args()
    try:
        if args.input:
            if args.crop or args.products or args.product_mass_g:
                raise ValueError('--input cannot be combined with CLI crop/product/quantity inputs.')
            crop, requests = parse_excel(args.input)
        else:
            if not args.crop:
                raise ValueError('Supply --crop or --input. Product input is optional for produce-only exploration.')
            crop=args.crop
            masses={}
            for item in args.product_mass_g:
                pid, separator, amount=item.partition('=')
                if not separator or pid not in args.products or pid in masses:
                    raise ValueError('--product-mass-g requires a unique selected PRODUCT_ID=GRAMS.')
                masses[pid]=number(amount,'--product-mass-g')
            requests=[dict(product_id=pid,scenario_id='',actual_product_mass_g=masses.get(pid)) for pid in args.products]
        frames=load_inputs(args.table_root,args.catalogue_root)
        result=assess(frames,crop,requests)
        if args.input:
            result['assessment_input_manifest'].append(fingerprint(args.input, 'user input workbook'))
        directory=args.output_dir or ROOT/'data/derived/T1/runs'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        paths=write_outputs(result,directory)
        print(json.dumps(dict(crop=result['crop'],mode=result['mode'],products=len(result['selected_products']),
            measured_records=len(result['measured_concentration_records']),
            observed_groups=len(result['measured_concentration_summaries']),associations=len(result['exploratory_associations']),
            gaps=len(result['gaps']),outputs=[str(p) for p in paths]),indent=2))
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        parser.exit(2, f'T1 assessment failed: {exc}\n')


if __name__=='__main__':
    main()
