"""Synthetic mapping contracts; fixtures are not chemical experiments."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'EDA/scripts'))
from notebook_support import load_module,source_sha256

m=load_module('product_chemistry')


def products():
    return m.pd.DataFrame([{'product_id':p,'name':p} for p in ['PH_YARA_CALCINIT_US','P_NUTRIENT','P_SULFUR','P_SOLVENT','P_UNKNOWN']])


def compounds():
    return m.pd.DataFrame([
        {'product_id':'P_NUTRIENT','chemical_original':'Phosohorus','casrn':'','amount_original':'2','quantity_basis':'unspecified'},
        {'product_id':'P_SULFUR','chemical_original':'sulfur','casrn':'7704-34-9','amount_original':'90','quantity_basis':'label percentage'},
        {'product_id':'P_SOLVENT','chemical_original':'LIQUID HYDROCARBON','casrn':'','amount_original':'487','quantity_basis':'g/L commercial product'}])


class ProductChemistryTests(unittest.TestCase):
    def test_nutrient_and_undisclosed_material_are_not_resolved_molecules(self):
        self.assertEqual(m.classify_declaration('nitrate nitrogen','',''),'nutrient_not_molecular_recipe')
        self.assertEqual(m.classify_declaration('Phosohorus','','nutrient declaration'),'nutrient_not_molecular_recipe')
        self.assertEqual(m.classify_declaration('other ingredients (undisclosed aggregate)','',''),'undisclosed_aggregate')
        self.assertEqual(m.classify_declaration('LIQUID HYDROCARBON','',''),'material_or_mixture_unresolved')

    def test_unstudied_pair_is_unknown_and_order_independent(self):
        a=m.assess_pair(products(),compounds(),'P_UNKNOWN','P_SOLVENT')
        b=m.assess_pair(products(),compounds(),'P_SOLVENT','P_UNKNOWN')
        self.assertEqual(a,b)
        self.assertEqual(a['compatibility'],'unknown')
        self.assertFalse(a['exact_pair_restriction_established'])
        self.assertIsNone(a['human_risk_level'])

    def test_declared_nutrient_p_only_creates_unresolved_partner_form(self):
        result=m.assess_pair(products(),compounds(),'PH_YARA_CALCINIT_US','P_NUTRIENT')
        self.assertEqual(result['status'],'partner_chemical_form_unresolved')
        self.assertEqual(result['conditional_class_rule_ids'],'RX_CALCIUM_PHOSPHATE')
        self.assertEqual(result['compatibility'],'unknown')

    def test_elemental_sulfur_is_not_a_sulfate_stock_partner(self):
        result=m.assess_pair(products(),compounds(),'PH_YARA_CALCINIT_US','P_SULFUR')
        self.assertEqual(result['conditional_class_rule_ids'],'')
        self.assertEqual(result['status'],'unknown_not_assessed')

    def test_hydrocarbon_solvent_is_not_a_horticultural_oil_match(self):
        result=m.assess_pair(products(),compounds(),'P_SULFUR','P_SOLVENT')
        self.assertFalse(result['exact_pair_restriction_established'])
        self.assertEqual(result['conditional_class_rule_ids'],'')

    def test_duplicate_missing_and_ambiguous_product_ids_fail(self):
        for left,right in [('P_UNKNOWN','P_UNKNOWN'),('P_UNKNOWN','missing')]:
            with self.assertRaises(ValueError):m.assess_pair(products(),compounds(),left,right)
        duplicate=m.pd.concat([products(),products().iloc[[0]]])
        with self.assertRaises(ValueError):m.assess_pair(duplicate,compounds(),'PH_YARA_CALCINIT_US','P_UNKNOWN')

    def test_citrus_interval_override_and_grape_restriction_keep_crop_scope(self):
        rules=m.pd.DataFrame([
            {'interaction_id':'RX_SULFUR_OIL','product_id':'S','threshold_value':'14'},
            {'interaction_id':'RX_SULFUR_OIL_CITRUS','product_id':'S','threshold_value':'21'},
            {'interaction_id':'RX_COPPER_LIME_GRAPES','product_id':'C','threshold_value':''}])
        orange=m.resolve_class_rules(rules,['S','C'],'orange')
        self.assertEqual(list(orange.threshold_value),['21'])
        banana=m.resolve_class_rules(rules,['S','C'],'banana')
        self.assertEqual(list(banana.threshold_value),['14'])
        self.assertEqual(len(m.resolve_class_rules(rules,['S','C'])),3)
        with self.assertRaises(ValueError):m.resolve_class_rules(rules,['S'],'invented')

    def test_postharvest_effects_are_refused_even_after_preharvest_application(self):
        effects=m.pd.DataFrame([{'effect_id':'E','product_id':'P_UNKNOWN','stage':'postharvest'}])
        with patch.object(m,'inventory',return_value=(products(),None,None,None)):
            with self.assertRaisesRegex(ValueError,'outside active scope'):
                m.validate_effects(effects,products(),{})

    def test_source_quote_and_exact_formulation_claim_are_validated(self):
        frame=m.pd.DataFrame([dict(effect_id='E',product_id='P_UNKNOWN',stage='preharvest',
            evidence_type='primary_field_study',applicability='related_chemical_not_exact_formulation',
            source_quote='observed response',source_group='fixture',asset_id='A')])
        sources={('fixture','A'):{'url':'https://example.com/study'}}
        with patch.object(m,'inventory',return_value=(products(),None,None,None)),patch.object(m,'source_excerpt',return_value='different response'):
            with self.assertRaisesRegex(ValueError,'quote not found'):m.validate_effects(frame,products(),sources)
        frame['applicability']='exact_product_proven'
        with patch.object(m,'inventory',return_value=(products(),None,None,None)),patch.object(m,'source_excerpt',return_value='observed response'):
            with self.assertRaisesRegex(ValueError,'exact commercial formulation'):m.validate_effects(frame,products(),sources)

    def test_related_study_matches_crop_context_without_transferring_outcomes(self):
        fruit=m.pd.DataFrame([{'product_id':'F1','name':'Orange one','crop_group':'orange'},
            {'product_id':'F2','name':'Orange two','crop_group':'orange'},
            {'product_id':'F3','name':'Banana','crop_group':'banana'}])
        effects=m.pd.DataFrame([{'effect_id':'E','product_id':'P_UNKNOWN','crop_group':'orange','evidence_type':'primary_field_study'}])
        mapped=m.food_map(products().query("product_id == 'P_UNKNOWN'"),fruit,effects)
        self.assertEqual(list(mapped.related_field_study_rows),[1,1,0])
        self.assertTrue(mapped.measured_exact_product_food_outcome.eq('unknown').all())
        self.assertTrue(mapped.harvest_residue.eq('unknown').all())
        self.assertTrue(mapped.human_risk_level.isna().all())

    def test_missing_declarations_and_invalid_fruit_selection_remain_explicit(self):
        tables={'products':products(),'compounds':compounds(),
            'product_food_map':m.pd.DataFrame([dict(product_id='P_UNKNOWN',fruit_id='F',effect_ids='')]),
            'crop_effects':m.pd.DataFrame(columns=['effect_id'])}
        result=m.query_exports(tables,'compounds','P_UNKNOWN')
        self.assertEqual(result['composition_status'],'not_available_unknown')
        self.assertFalse(result['composition_complete'])
        with self.assertRaisesRegex(ValueError,'fruit ID'):m.query_exports(tables,'food-effects','P_UNKNOWN','other')
        with self.assertRaisesRegex(ValueError,'growing-product ID'):m.query_exports(tables,'compounds','other')

    def test_changed_input_fingerprint_refuses_exports(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);out=root/'exports';out.mkdir()
            source=root/'input.csv';source.write_text('original',encoding='utf-8')
            (out/'validation.json').write_text(json.dumps({'status':'passed','source_code_sha256':source_sha256(Path(m.__file__))}),encoding='utf-8')
            m.pd.DataFrame([{'path':'input.csv','sha256':m.fingerprint(source)}]).to_csv(out/'input_manifest.csv',index=False)
            for name in ['products','compounds','interaction_rules','product_pairs','crop_effects','product_food_map']:
                m.pd.DataFrame(columns=['product_id']).to_csv(out/(name+'.csv'),index=False)
            with patch.object(m,'ROOT',root),patch.object(m,'OUTPUT',out):
                self.assertIn('products',m.load_exports())
                source.write_text('changed',encoding='utf-8')
                with self.assertRaisesRegex(ValueError,'input changed'):m.load_exports()


if __name__=='__main__':unittest.main()
