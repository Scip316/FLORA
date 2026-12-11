"""Reviewed image provenance and source identity must survive label enrichment."""
import hashlib
from pathlib import Path
import tempfile
import unittest

from test_cases.test_retail_collection import m, product, manufacturer


class RetailLabelTests(unittest.TestCase):
    def setUp(self):
        self.folder=tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        root=Path(self.folder.name)
        parent=root/'parent.html';parent.write_text('<a href="https://example.com/label.jpg">label</a>',encoding='utf-8')
        image=root/'label.dat';image.write_bytes(b'\xff\xd8\xffsynthetic fixture')
        self.sources={key:dict(path=path,url=url,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
            for key,path,url in [('MF',parent,'https://example.com/product'),('IMG',image,'https://example.com/label.jpg')]}
        self.plan=m.pd.DataFrame([dict(asset_id='IMG',role='manufacturer_label_image',scope='MF')])
        self.makers=m.pd.DataFrame([dict(source_asset_id='MF',gtin='8888288360106',packing_original='100ml',product_title='Fixture')])
        self.reviews=m.pd.DataFrame([dict(source_asset_id='IMG',parent_asset_id='MF',image_sha256=self.sources['IMG']['sha256'],
            parent_sha256=self.sources['MF']['sha256'],observed_gtin='8888288360106',observed_pack_original='100ml',
            review_status='reviewed_composition_excerpt',transcription_original='Named constituent; amount unknown',
            review_method='manual_visual_review_of_original_image')])

    def test_reviewed_excerpt_keeps_image_source_and_parent_identity(self):
        result=m.label_records(self.plan,self.sources,self.makers,self.reviews)
        self.assertEqual(result.iloc[0].source_asset_id,'IMG')
        self.assertEqual(result.iloc[0].parent_asset_id,'MF')
        self.assertEqual(result.iloc[0].description_original,'Named constituent; amount unknown')

    def test_changed_reviewed_image_or_parent_hash_is_refused(self):
        for column in ['image_sha256','parent_sha256']:
            reviews=self.reviews.copy();reviews.loc[0,column]='wrong'
            with self.subTest(column=column),self.assertRaisesRegex(ValueError,'hash mismatch'):
                m.label_records(self.plan,self.sources,self.makers,reviews)

    def test_parent_gallery_and_plan_must_both_support_image(self):
        self.plan.loc[0,'scope']='wrong'
        with self.assertRaisesRegex(ValueError,'parent plan mismatch'):m.label_records(self.plan,self.sources,self.makers,self.reviews)
        self.plan.loc[0,'scope']='MF';self.sources['IMG']['url']='https://example.com/other.jpg'
        with self.assertRaisesRegex(ValueError,'gallery'):m.label_records(self.plan,self.sources,self.makers,self.reviews)

    def test_observed_pack_or_barcode_conflict_is_refused(self):
        for column,value in [('observed_gtin','8888288561046'),('observed_pack_original','100g')]:
            reviews=self.reviews.copy();reviews.loc[0,column]=value
            with self.subTest(column=column),self.assertRaisesRegex(ValueError,'conflicts with parent'):
                m.label_records(self.plan,self.sources,self.makers,reviews)

    def test_negative_or_blank_review_cannot_create_chemistry(self):
        self.reviews.loc[0,'transcription_original']=''
        with self.assertRaisesRegex(ValueError,'Empty reviewed'):m.label_records(self.plan,self.sources,self.makers,self.reviews)
        self.reviews.loc[0,'review_status']='reviewed_no_new_composition_excerpt'
        self.assertTrue(m.label_records(self.plan,self.sources,self.makers,self.reviews).empty)

    def test_image_cannot_bypass_parent_formulation_conflict(self):
        maker=manufacturer();maker['source_asset_id']='IMG';maker['parent_asset_id']='MF'
        reviews=m.pd.DataFrame([dict(product_id='FP_1',source_asset_id='MF',review_status='blocked_formulation_conflict')])
        self.assertEqual(m.match_status(product(),maker,reviews),'blocked_formulation_conflict')

    def test_label_gm_spelling_keeps_mass_distinct_from_volume(self):
        self.assertEqual(m.pack('500gm Nett'),m.pack('0.5kg'))
        self.assertNotEqual(m.pack('500gm'),m.pack('500ml'))


if __name__=='__main__':unittest.main()
