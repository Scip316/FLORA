"""Product/fruit/health evidence must not manufacture missing causal links."""
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'EDA/scripts'))
from notebook_support import load_module
m=load_module('product_chain')


def evidence_cases():
    return m.pd.DataFrame(columns=['product_id','chemical_selector','chain_evidence_id'])
def biological_pairs():
    return m.pd.DataFrame(columns=['cas_a','cas_b','biological_evidence_ids_json','identity_limited_candidates_json'])
def products():
    return m.pd.DataFrame([dict(product_id='P1',name='First'),dict(product_id='P2',name='Second'),dict(product_id='P3',name='Unknown')])
def declarations():
    return m.pd.DataFrame([dict(product_id='P1',casrn='C1',chemical_original='A'),dict(product_id='P2',casrn='C1',chemical_original='A')])


class ProductChainTests(unittest.TestCase):
    def test_pair_inventory_keeps_unknown_composition_and_all_combinations(self):
        pairs=m.make_pairs(products(),declarations(),{},dict(pair_matrix=biological_pairs()),evidence_cases())
        self.assertEqual(len(pairs),3)
        self.assertTrue(pairs.human_risk_level.eq('unknown').all())
        self.assertEqual(set(pairs[['product_a','product_b']].itertuples(index=False,name=None)),{('P1','P2'),('P1','P3'),('P2','P3')})

    def test_shared_substance_does_not_create_a_reaction(self):
        pairs=m.make_pairs(products(),declarations(),{},dict(pair_matrix=biological_pairs()),evidence_cases())
        row=pairs[pairs.product_a.eq('P1')&pairs.product_b.eq('P2')].iloc[0]
        self.assertEqual(json.loads(row.shared_resolved_substances_json),['C1'])
        self.assertFalse(row.exact_product_pair_tested)
        self.assertEqual(row.chemical_reaction_status,'not_established')

    def test_label_class_context_is_conditional_and_crop_specific(self):
        rules,basis=m.conditional_rules('PH_BONIDE_SULFUR_US','OIL',{'OIL':{'oil_spray_material'}})
        self.assertEqual(set(rules),{'RX_SULFUR_OIL','RX_SULFUR_OIL_CITRUS'})
        self.assertIn('confirmation',basis[0])
        self.assertEqual(m.conditional_rules('PH_BONIDE_SULFUR_US','SOLVENT',{'SOLVENT':{'unspecified_oils'}})[0],[])

    def test_reporting_terms_do_not_become_alkaline_or_phosphate_reactions(self):
        rules,basis=m.conditional_rules('PH_YARA_CALCINIT_US','NPK',{'NPK':{'phosphorus_reporting_candidate'}})
        self.assertEqual(rules,['RX_CALCIUM_PHOSPHATE'])
        self.assertIn('confirm actual phosphate',basis[0])
        self.assertEqual(m.conditional_rules('AMMONIUM','CaO_GUARANTEE',{'AMMONIUM':{'ammoniacal_nutrient_context'},'CaO_GUARANTEE':{'calcium_reporting_or_material'}})[0],[])

    def test_related_biology_does_not_become_exact_product_or_food_outcome(self):
        ds=declarations();ds.loc[1,'casrn']='C2'
        bio=m.pd.DataFrame([dict(cas_a='C1',cas_b='C2',biological_evidence_ids_json='["E"]',identity_limited_candidates_json='[]')])
        pairs=m.make_pairs(products(),ds,{},dict(pair_matrix=bio),evidence_cases())
        row=pairs[pairs.product_b.eq('P2')].iloc[0]
        self.assertEqual(json.loads(row.related_chemical_biological_evidence_ids_json),['E'])
        self.assertEqual(row.direct_pair_fruit_effect,'not_established')
        self.assertEqual(row.direct_pair_human_effect,'not_established')

    def fruit_data(self):
        context=m.pd.DataFrame([dict(context_id='T',source_id='WEB')])
        web=m.pd.DataFrame([dict(source_id='WEB')])
        rows=m.pd.DataFrame([dict(observation_id='O',context_id='T',source_id='WEB',qualifier_original='<',value_original='0.01',unit_original='mg/kg',fruit_part='pulp',days_after_last_application='11')])
        return context,rows,web

    def test_nondetection_is_an_upper_bound_not_zero(self):
        frame=m.validate_fruit_records(*self.fruit_data())
        self.assertEqual(frame.iloc[0].exact_measurement_value,'')
        self.assertEqual(frame.iloc[0].upper_bound_value,'0.01')
        self.assertEqual(frame.iloc[0].source_validation,'manual_primary_web_text_review_no_local_original')

    def test_fruit_measurement_cannot_lose_part_or_mix_formulation_units(self):
        context,rows,web=self.fruit_data();rows.loc[0,'fruit_part']=''
        with self.assertRaisesRegex(ValueError,'part/time'):m.validate_fruit_records(context,rows,web)
        rows.loc[0,'fruit_part']='pulp';rows.loc[0,'unit_original']='g/L'
        with self.assertRaisesRegex(ValueError,'qualifier/unit'):m.validate_fruit_records(context,rows,web)

    def test_fruit_reference_requires_explicit_source_provenance(self):
        context,rows,web=self.fruit_data();rows.loc[0,'source_id']='OTHER'
        with self.assertRaisesRegex(ValueError,'provenance'):m.validate_fruit_records(context,rows,web)

    def test_pair_order_is_symmetric_and_same_product_refused(self):
        self.assertEqual(m.pair_key('P2','P1'),('P1','P2'))
        with self.assertRaises(ValueError):m.pair_key('P1','P1')

    def test_material_case_and_cas_reference_scope_remain_distinct(self):
        cases=m.pd.DataFrame([dict(product_id='P1',chemical_selector='chitosan',chain_evidence_id='M'),dict(product_id='',chemical_selector='C1',chain_evidence_id='C')])
        self.assertEqual(set(m.cases_for_product('P1',{'C1'},cases).chain_evidence_id),{'M','C'})
        self.assertEqual(list(m.cases_for_product('P2',{'C1'},cases).chain_evidence_id),['C'])

    def test_unknown_substance_roles_fail_instead_of_silent_omission(self):
        reviews=m.pd.DataFrame([dict(chemical_original='B',role_tags_json='[]')])
        with self.assertRaisesRegex(ValueError,'Unreviewed declared'):m.role_sets(declarations(),reviews)

    def test_health_reference_survives_missing_endpoint_document(self):
        tables=dict(products=products(),product_substances=declarations(),
            product_profiles=m.pd.DataFrame([dict(product_id='P1',human_risk_level='unknown')]),
            product_health_links=m.pd.DataFrame(columns=['product_id','document_uuid','casrn']),
            health_study_documents=m.pd.DataFrame(columns=['document_uuid','casrn']),
            product_fruit_health_links=m.pd.DataFrame(columns=['product_id']),
            health_reference_values=m.pd.DataFrame([dict(casrn='C1',value='0.1',unit='original')]))
        result=m.query(tables,'health','P1')
        self.assertEqual(result['health_document_count'],0)
        self.assertEqual(result['substance_reference_values'][0]['value'],'0.1')
        self.assertIsNone(result['human_risk_level'])

    def test_unknown_product_is_refused_before_trace(self):
        with self.assertRaisesRegex(ValueError,'exact product-chain product ID'):
            m.query(dict(products=products()),'trace','MISSING',fruit_id='FRUIT')


if __name__=='__main__':unittest.main()
