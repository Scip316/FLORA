"""Synthetic catalogue reconciliation and composition identity regressions."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'EDA/scripts'))
sys.path.insert(0,str(ROOT/'downloads/sources'))
from notebook_support import load_module
import acquire_retail_collection as rc
m=load_module('retail_collection')


def page(number,ids,count=3,total=2):
    return dict(count=count,pagination=dict(page=number,total_pages=total,page_size=2),product=[{'clientItemId':str(i)} for i in ids])


def product(identifier='FP_1',barcode='8888288360106',packing='100 ml'):
    return m.pd.Series(dict(product_id=identifier,barcodes_json=json.dumps([barcode]),pack_original=packing))


def manufacturer(gtin='8888288360106',packing='Packing: 100mL bottle',asset='MF'):
    return m.pd.Series(dict(gtin=gtin,packing_original=packing,source_asset_id=asset))


class RetailCollectionTests(unittest.TestCase):
    def test_all_pages_and_unique_id_counts_reconcile(self):
        self.assertEqual(m.reconcile_pages([page(1,[1,2]),page(2,[3])]),['1','2','3'])

    def test_repeated_first_page_is_not_pagination(self):
        with self.assertRaisesRegex(ValueError,'repeated first page'):
            m.reconcile_pages([page(1,[1,2]),page(1,[1,2])])

    def test_duplicates_missing_pages_and_count_drift_fail(self):
        cases=[[page(1,[1,2])],[page(1,[1,2]),page(2,[2])],[page(1,[1,2]),page(2,[3],count=4)]]
        for pages in cases:
            with self.subTest(pages=pages),self.assertRaises(ValueError):m.reconcile_pages(pages)

    def test_api_shape_does_not_treat_empty_success_shell_as_catalogue(self):
        with self.assertRaises(ValueError):rc.collection({'code':200,'status':'SUCCESS'})
        expected=page(1,[1],1,1)
        self.assertEqual(rc.collection({'data':expected}),expected)

    def test_pack_normalisation_preserves_mass_and_volume(self):
        self.assertEqual(m.pack('1 kg'),m.pack('1000 GRAM'))
        self.assertEqual(m.pack('0.5 L'),m.pack('500mL'))
        self.assertNotEqual(m.pack('100 g'),m.pack('100 ml'))
        self.assertIsNone(m.pack('1 S'))

    def test_zero_padding_only_matches_valid_gtin_check_digits(self):
        self.assertEqual(m.canonical_gtin('769807377271'),m.canonical_gtin('0769807377271'))
        self.assertIsNone(m.canonical_gtin('769807377272'))
        self.assertIsNone(m.canonical_gtin('product1'))

    def test_barcode_match_with_pack_conflict_cannot_borrow_recipe(self):
        empty=m.pd.DataFrame(columns=['product_id','source_asset_id','review_status'])
        self.assertEqual(m.match_status(product(packing='130 G'),manufacturer(),empty),'blocked_pack_conflict')
        self.assertEqual(m.match_status(product(),manufacturer(packing='unknown'),empty),'barcode_only_pack_unresolved')
        self.assertEqual(m.match_status(product(),manufacturer(),empty),'exact_barcode_and_pack_source_link_only')

    def test_reviewed_name_or_formulation_conflict_overrides_barcode_and_pack(self):
        reviews=m.pd.DataFrame([dict(product_id='FP_1',source_asset_id='MF',review_status='blocked_formulation_conflict')])
        self.assertEqual(m.match_status(product(),manufacturer(),reviews),'blocked_formulation_conflict')
        self.assertEqual(m.match_status(product(barcode='other'),manufacturer(),reviews),'different_barcode')

    def test_missing_ingredient_field_does_not_become_zero_or_safe(self):
        entity=dict(clientItemId='1',name='Sample',barcodes=['123'],metaData={'DisplayUnit':'1 S'})
        projected=m.project_product(entity,'SOURCE','https://example.com','seed')
        self.assertEqual(projected['ingredient_field_status'],'not_provided_unknown')
        self.assertEqual(projected['seed_treatment_status'],'not_verified')
        self.assertFalse(projected['composition_complete'])
        self.assertIsNone(projected['human_risk_level'])

    def test_unknown_ingredient_schema_is_refused(self):
        entity=dict(clientItemId='1',name='Sample',metaData={'Ingredients':{'unsupported':'shape'}})
        with self.assertRaisesRegex(ValueError,'ingredient schema'):m.project_product(entity,'A','https://example.com','growing_input')

    def test_source_quote_validation_prevents_fabricated_declaration(self):
        products=m.pd.DataFrame([dict(product_id='FP_1',barcodes_json='["123"]',name='Sample',pack_original='100g')])
        manufacturers=m.pd.DataFrame([dict(source_asset_id='MF',gtin='123',description_original='actual text',packing_original='100g',product_title='Sample',source_url='https://example.com')])
        with tempfile.TemporaryDirectory() as folder:
            declaration=Path(folder)/'decl.csv';review=Path(folder)/'review.csv'
            m.pd.DataFrame([dict(declaration_id='D',source_asset_id='MF',source_quote='invented')]).to_csv(declaration,index=False)
            m.pd.DataFrame(columns=['product_id','source_asset_id','review_status']).to_csv(review,index=False)
            with patch.object(m,'DECLARATIONS',declaration),patch.object(m,'REVIEWS',review):
                with self.assertRaisesRegex(ValueError,'quote/asset mismatch'):m.associate(products,manufacturers)

    def test_search_is_literal_and_exact_selection_preserves_empty_composition(self):
        products=m.pd.DataFrame([dict(product_id='FP_1',name='Test Fertiliser',brand='Sample',barcodes_json='[]')])
        compounds=m.pd.DataFrame(columns=['product_id'])
        self.assertEqual(m.query('search',products,compounds,'[.*]')['status'],'unknown')
        result=m.query('compounds',products,compounds,product_id='FP_1')
        self.assertEqual(result['declarations'],[])
        self.assertFalse(result['composition_complete'])
        with self.assertRaises(ValueError):m.query('show',products,compounds,product_id='Test Fertiliser')

    def test_dry_plan_does_not_create_files(self):
        with tempfile.TemporaryDirectory() as folder:
            plan=Path(folder)/'plan.csv'
            with patch.object(rc,'PLAN',plan):
                row=rc.add_plan('https://example.com/products','discovery','fixture',persist=False)
            self.assertFalse(plan.exists())
            self.assertEqual(row['url'],'https://example.com/products')

    def test_visible_source_quotes_exclude_script_and_style_text(self):
        text='<html><script>fake ingredient</script><style>fake other</style><p>actual source declaration</p></html>'
        self.assertEqual(m.visible(text),'actual source declaration')

    def test_exact_name_and_cas_required_before_attaching_identity(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);targets=root/'targets.csv';snapshot=root/'identity.json'
            m.pd.DataFrame([dict(chemical_original='Dimethoate',casrn='60-51-5',pubchem_cid='3082',source_asset_id='PC')]).to_csv(targets,index=False)
            snapshot.write_text(json.dumps({'InformationList':{'Information':[{'CID':3082,'Synonym':['Dimethoate','60-51-5']}]}}),encoding='utf-8')
            sources={'PC':{'path':snapshot}}
            declarations=m.pd.DataFrame([dict(chemical_original='Dimethoate',casrn='',identity_status='declared_name_only'),
                dict(chemical_original='Extract of Dimethoate',casrn='',identity_status='unresolved_mixture')])
            with patch.object(m,'IDENTITIES',targets),patch.object(m.PILOT,'identity_aliases',return_value={'maldison'}):
                result=m.attach_chemical_identities(declarations,sources)
            self.assertEqual(list(result.casrn),['60-51-5',''])
            self.assertEqual(result.iloc[1].identity_status,'unresolved_mixture')

    def test_wrong_synonym_cid_is_refused(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);targets=root/'targets.csv';snapshot=root/'identity.json'
            m.pd.DataFrame([dict(chemical_original='Dimethoate',casrn='60-51-5',pubchem_cid='3082',source_asset_id='PC')]).to_csv(targets,index=False)
            snapshot.write_text(json.dumps({'InformationList':{'Information':[{'CID':999,'Synonym':['Dimethoate','60-51-5']}]}}),encoding='utf-8')
            with patch.object(m,'IDENTITIES',targets):
                with self.assertRaisesRegex(ValueError,'CID mismatch'):
                    m.attach_chemical_identities(m.pd.DataFrame(columns=['chemical_original','casrn']),{'PC':{'path':snapshot}})

    def test_external_product_name_and_pack_match_before_direct_association(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder);curated=root/'direct.csv';source=root/'page.html'
            source.write_text('<html><h1>EMIT TERMITE FOAM KILLER</h1><p>CONTENT: 450ml</p><p>Example active 0.03% w/w</p></html>',encoding='utf-8')
            m.pd.DataFrame([dict(declaration_id='D',product_id='FP_90170634',source_kind='reviewed_manufacturer_name_pack',source_asset_id='MF',source_quote='Example active 0.03% w/w')]).to_csv(curated,index=False)
            products=m.pd.DataFrame([dict(product_id='FP_90170634',name='Emit Termite Foam Killer',pack_original='450 ML')])
            with patch.object(m,'DIRECT',curated):
                result=m.direct_associations(products,{'MF':{'path':source,'url':'https://example.com/termite'}})
                self.assertEqual(result.iloc[0].association_basis,'reviewed_manufacturer_product_name_pack_no_gtin')
                products.loc[0,'pack_original']='100 ML'
                with self.assertRaisesRegex(ValueError,'identity changed'):m.direct_associations(products,{'MF':{'path':source,'url':'https://example.com/termite'}})


if __name__=='__main__':unittest.main()
