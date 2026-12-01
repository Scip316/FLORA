"""Focused semantic checks for the research retrieval prototype, using synthetic inputs."""
import importlib.util
import json
import math
from pathlib import Path
import tempfile
import unittest

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('t1_assess', ROOT/'T1_Pipeline/assess.py')
assess = importlib.util.module_from_spec(spec)
spec.loader.exec_module(assess)


def fixture():
    rows = []
    for i,(programme,food,fruit,chemical,value,matrix) in enumerate([
        ('P1','Orange','orange','imazalil',2.,'whole fruit, unwashed unknown'),
        ('P1','Orange','orange','imazalil',4.,'whole fruit, unwashed unknown'),
        ('P1','Orange','orange','thiabendazole',1.,'whole fruit, unwashed unknown'),
        ('P2','Orange','orange','imazalil',9.,'separate portion basis'),
        ('P1','Grapefruit','grapefruit','imazalil',100.,'whole fruit'),
        ('P1','OrangeJuice','','imazalil',200.,'manufactured juice'),
        ('P1','Grapes','grape','imazalil',.5,'whole fruit'),
    ]):
        rows.append(dict(observation_id=f'O{i}',programme=programme,sample_key=f'S{i}',food=food,
            fruit_group=fruit,scope='fresh_fruit_candidate' if fruit else 'processed_or_other_background',
            matrix_basis=matrix,chemical=chemical,concentration_mg_kg=value,unit_original='mg/kg',
            value_original=str(value),reference_uuid='UUID-'+chemical,identity_match_status='unique_exact_alias',source_table='synthetic.csv'))
    m = pd.DataFrame(rows)
    products = pd.DataFrame([dict(product_id=x,product_name=x,manufacturer='Synthetic test manufacturer',market='test',label_url='https://example.invalid/label')
        for x in ['P_WW','P_UNSPEC','P_NO_SCENARIO']])
    ingredients = pd.DataFrame([
        dict(product_id='P_WW',chemical='thiabendazole',chemical_form='as declared',amount_value=25,amount_unit='%w/w',quantity_basis='100 g product',declared_basis='w/w',source_url='https://example.invalid/label'),
        dict(product_id='P_UNSPEC',chemical='imazalil',chemical_form='as declared',amount_value=20,amount_unit='percent',quantity_basis='unspecified',declared_basis='percent_unspecified',source_url='https://example.invalid/label'),
        dict(product_id='P_WW',chemical='other ingredients (undisclosed mixture)',chemical_form='Undisclosed aggregate',amount_value=75,amount_unit='percent',quantity_basis='unknown constituents',declared_basis='aggregate_remainder',source_url='https://example.invalid/label'),
    ])
    usage = pd.DataFrame([dict(scenario_id=s,product_id=p,fruit_group='orange',source_url='https://example.invalid/label',provenance='synthetic_label',status='test_only')
        for p,s in [('P_WW','S_WW'),('P_UNSPEC','S_DIP'),('P_UNSPEC','S_SPRAY')]])
    return dict(measurements=m,products=products,ingredients=ingredients,usage=usage,
        chemicals=m[['chemical','reference_uuid']].drop_duplicates(),
        associations=pd.DataFrame([dict(programme='P1',food='Orange',fruit_group='orange',scope='fresh_fruit_candidate',matrix_basis='whole fruit',feature='imazalil',target='thiabendazole',n=30,spearman_rho=.5,q_BY=.1,source_table='synthetic.csv')]),
        parent_metabolite=pd.DataFrame(columns=assess.REQUIRED['parent_metabolite']),
        sample_reporting_states=m[['programme','sample_key','food','fruit_group','scope','matrix_basis']].assign(reporting_state='exact_positive_reported'),
        source_manifest=pd.DataFrame([dict(file='synthetic.csv',sha256='not_an_actual_source_hash')]),
        input_manifest=pd.DataFrame([dict(role='synthetic test fixture',file='synthetic.csv',sha256='not_an_actual_source_hash')]))


class AssessmentSemantics(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='flora_t1_test_')
        self.folder = Path(self.temp.name).resolve()
        assert self.folder.is_relative_to(Path(tempfile.gettempdir()).resolve())
        self.addCleanup(self.temp.cleanup)
        self.frames = fixture()

    def run_case(self,crop='orange',requests=None):
        return assess.assess(self.frames,crop,requests or [],self.folder/'absent_studies.csv',self.folder/'absent_measurements.csv')

    def test_produce_only_keeps_sources_and_excludes_other_fruit_and_juice(self):
        result = self.run_case()
        self.assertEqual(result['mode'],'produce-only')
        self.assertEqual(len(result['measured_concentration_records']),4)
        groups = result['measured_concentration_summaries']
        self.assertEqual(len(groups),3)
        self.assertEqual([g['median_mg_kg'] for g in groups if g['programme']=='P1' and g['chemical']=='imazalil'],[3.])
        self.assertEqual([g['median_mg_kg'] for g in groups if g['programme']=='P2'],[9.])
        self.assertFalse(any('predicted_residue' in k or 'risk_score' in k for k in result))
        grape = self.run_case('grape')
        self.assertEqual([r['food'] for r in grape['measured_concentration_records']],['Grapes'])

    def test_applied_mass_is_separate_from_unchanged_food_measurement(self):
        result = self.run_case(requests=[dict(product_id='P_WW',actual_product_mass_g=40.)])
        declared = next(r for r in result['application_mass_calculations'] if r['chemical']=='thiabendazole')
        self.assertEqual(declared['declared_ingredient_mass_g'],10.)
        self.assertEqual(result['measured_concentration_records'][0]['concentration_mg_kg'],1.)
        self.assertEqual(declared['actual_product_mass_g'],40.)
        self.assertIn('not food residue',declared['interpretation'])
        self.assertTrue(any('undisclosed' in x for x in result['gaps']))
        self.assertFalse(any('undisclosed' in r['chemical'] for r in result['chemical_reference_coverage']))

    def test_unspecified_or_volume_basis_never_becomes_mass_fraction(self):
        result = self.run_case(requests=[dict(product_id='P_UNSPEC',actual_product_mass_g=100.)])
        self.assertIsNone(result['application_mass_calculations'][0]['declared_ingredient_mass_g'])
        ingredient = self.frames['ingredients'].iloc[0].to_dict()
        for unit,basis,declared in [('% w/v','100 g product','w/v'),('g/L','100 g product','volume'),('%','unspecified','')]:
            ingredient.update(amount_unit=unit,quantity_basis=basis,declared_basis=declared)
            self.assertIsNone(assess.ingredient_load(ingredient,100.)[0])

    def test_missing_mass_stays_unknown_but_explicit_zero_is_preserved(self):
        ingredient=self.frames['ingredients'].iloc[0].to_dict()
        self.assertIsNone(assess.ingredient_load(ingredient,None)[0])
        self.assertEqual(assess.ingredient_load(ingredient,0.)[0],0.)
        for value in ['NaN','inf','-inf',float('nan'),-1]:
            with self.assertRaises(ValueError):assess.number(value,'actual_product_mass_g')

    def test_alternative_methods_are_not_assumed_together(self):
        result=self.run_case(requests=[dict(product_id='P_UNSPEC')])
        self.assertEqual(len(result['usage_scenarios']),2)
        self.assertTrue(all(r['selection_status']=='alternative_scenarios_method_unresolved' for r in result['usage_scenarios']))
        chosen=self.run_case(requests=[dict(product_id='P_UNSPEC',scenario_id='S_DIP')])
        self.assertEqual([r['scenario_id'] for r in chosen['usage_scenarios']],['S_DIP'])

    def test_known_product_without_scenario_returns_gap_not_fake_default(self):
        result=self.run_case(requests=[dict(product_id='P_NO_SCENARIO')])
        self.assertFalse(result['usage_scenarios'])
        self.assertTrue(any('No curated usage scenario' in x for x in result['gaps']))

    def test_unknown_identity_or_scenario_fails_clearly(self):
        for crop,requests in [('not-a-crop',[]),('orange',[dict(product_id='UNKNOWN')]),
                              ('orange',[dict(product_id='P_WW',scenario_id='S_DIP')])]:
            with self.assertRaises(ValueError):self.run_case(crop,requests)

    def test_pilot_consolidation_cannot_be_used_as_full_assessment(self):
        p=self.folder/'validation.json'
        p.write_text(json.dumps(dict(status='passed',generated_sample=True)),encoding='utf-8')
        with self.assertRaisesRegex(ValueError,'pilot/incomplete'):assess.load_inputs(self.folder,self.folder)

    def test_excel_input_and_json_workbook_output_preserve_missing_values(self):
        source=self.folder/'input.xlsx'
        pd.DataFrame([dict(crop='orange',product_id='P_WW',scenario_id='',actual_product_mass_g='')]).to_excel(source,sheet_name='Assessment',index=False)
        crop,requests=assess.parse_excel(source)
        self.assertEqual(crop,'orange');self.assertIsNone(requests[0]['actual_product_mass_g'])
        result=self.run_case(crop,requests)
        json_file,book=assess.write_outputs(result,self.folder/'outputs')
        decoded=json.loads(json_file.read_text(encoding='utf-8'))
        self.assertIsNone(decoded['application_mass_calculations'][0]['declared_ingredient_mass_g'])
        self.assertTrue(book.is_file())
        with self.assertRaisesRegex(ValueError,'already exists'):assess.write_outputs(result,self.folder/'outputs')

    def test_source_qualified_measurements_are_returned_without_factor_application(self):
        p=self.folder/'paired.csv'
        pd.DataFrame([dict(fruit_group='orange',chemical='metabolite-x',parent_chemical='imazalil',
            matrix_basis='peel',value_original='0.00',qualifier='reported_zero_detection_status_uncertain',
            concentration_mg_kg='',source_url='https://example.invalid/paper',limits='synthetic detection ambiguity'),
            dict(fruit_group='orange',chemical='metabolite-x',parent_chemical='imazalil',matrix_basis='pulp',
            value_original='<0.01',qualifier='<LOD',concentration_mg_kg='',source_url='https://example.invalid/paper',limits='synthetic detection bound')]).to_csv(p,index=False)
        result=assess.assess(self.frames,'orange',[dict(product_id='P_UNSPEC')],self.folder/'absent.csv',p)
        measurement=result['paired_treatment_measurements'][0]
        self.assertEqual(measurement['concentration_mg_kg'],'')
        self.assertEqual(measurement['value_original'],'0.00')
        self.assertEqual(measurement['matrix_basis'],'peel')
        below=result['paired_treatment_measurements'][1]
        self.assertEqual(below['value_original'],'<0.01')
        self.assertEqual(below['qualifier'],'<LOD')
        self.assertEqual(below['concentration_mg_kg'],'')
        self.assertEqual(result['measured_concentration_records'][0]['concentration_mg_kg'],2.)

    def test_label_reference_cas_conflict_remains_explicit(self):
        self.frames['ingredients']['casrn_as_labelled']=''
        self.frames['ingredients'].loc[self.frames['ingredients'].chemical.eq('imazalil'),'casrn_as_labelled']='label-form-cas'
        self.frames['chemicals']['validated_casrn']='research-form-cas'
        result=self.run_case(requests=[dict(product_id='P_UNSPEC')])
        self.assertTrue(any('label CAS label-form-cas' in gap for gap in result['gaps']))
        self.assertEqual(result['product_identity_links'][0]['match_status'],'label_reference_CAS_conflict_do_not_merge')
        self.assertEqual(result['measured_concentration_records'][0]['concentration_mg_kg'],2.)


if __name__=='__main__':
    unittest.main()
