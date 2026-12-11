"""Regression checks for evidence joins and missing-value semantics."""
import gzip
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'EDA/scripts'))
from notebook_support import load_module
linked=load_module('linked_databases')


class LinkedEvidenceTests(unittest.TestCase):
    def test_cas_checksum_rejects_typo_and_class_name(self):
        self.assertTrue(linked.valid_cas('138261-41-3'))
        self.assertFalse(linked.valid_cas('138261-41-4'))
        self.assertFalse(linked.valid_cas('NPK'))

    def test_toxicology_missing_is_not_zero(self):
        for value in ('','NA','-999','-999.0','nan','inf'):
            self.assertIsNone(linked.numeric(value))
        self.assertEqual(linked.numeric('0'),0.0)
        self.assertEqual(linked.numeric('0.001'),0.001)

    def test_human_guidance_is_not_clinical(self):
        row={'SPECIES_COMMON':'Human','SPECIES_SUPERCATEGORY':'Mammals','EXPERIMENTAL_RECORD':'not experimental'}
        self.assertEqual(linked.toxval_scope(row),'human_target_guidance_not_clinical')
        row['SPECIES_COMMON']='Rat'
        self.assertEqual(linked.toxval_scope(row),'nonhuman_mammals')

    def test_nondetect_and_bql_preserve_reported_values(self):
        row={'MEAN':'ND','ANNOTATE':'','CONCEN':'0','LOD':'0.005','QUANTITATE':''}
        r=linked.pdp_measurement(row)
        self.assertIsNone(r['concentration_numeric'])
        self.assertEqual(r['reported_concentration_numeric'],0)
        self.assertEqual(r['result_state'],'non_detect')
        self.assertEqual(row['CONCEN'],'0')
        row.update(MEAN='O',ANNOTATE='Q',CONCEN='0.003')
        r=linked.pdp_measurement(row)
        self.assertIsNone(r['concentration_numeric'])
        self.assertEqual(r['reported_concentration_numeric'],0.003)
        self.assertEqual(r['result_state'],'below_quantification')

    def test_unrecognised_result_code_does_not_become_detection(self):
        r=linked.pdp_measurement({'MEAN':'NEW','ANNOTATE':'','CONCEN':'1','LOD':'0.01','QUANTITATE':''})
        self.assertEqual(r['result_state'],'unknown_result_code')
        self.assertIsNone(r['concentration_numeric'])

    def test_exact_pesticide_crosswalk_excludes_metabolites(self):
        self.assertEqual(linked.PDP_NAMES['imidacloprid'],'138261-41-3')
        self.assertNotIn('imidacloprid urea',linked.PDP_NAMES)
        self.assertNotIn('malathion oxygen analog',linked.PDP_NAMES)

    def test_cpdat_document_product_key_does_not_merge_names(self):
        row={'Data Source':'owner','Data Document ID':'1','Product Name':'A'}
        first=linked.cpdat_key(row)
        row['Product Name']='B'
        self.assertNotEqual(first,linked.cpdat_key(row))
        row['Data Document ID']=''
        self.assertIsNone(linked.cpdat_key(row))

    def test_bad_foreign_key_does_not_replace_published_database(self):
        tables={'chemicals':[{'casrn':'60-51-5'}], 'products':[{'product_id':'known'}],
                'product_ingredients':[{'declaration_id':'d1','product_id':'unknown','casrn':None}]}
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'published.sqlite';path.write_bytes(b'previous published bytes')
            with self.assertRaisesRegex(ValueError,'Foreign key violations'):
                linked.write_database(tables,path)
            self.assertEqual(path.read_bytes(),b'previous published bytes')

    def test_chebi_forms_remain_separate_and_xrefs_do_not_multiply(self):
        xml='''<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns:o="http://www.geneontology.org/formats/oboInOwl#">
        <rdf:Description rdf:about="http://purl.obolibrary.org/obo/CHEBI_1"><o:hasDbXref>chemidplus:7704-34-9</o:hasDbXref><o:hasDbXref>nist:7704-34-9</o:hasDbXref></rdf:Description>
        <rdf:Description rdf:about="http://purl.obolibrary.org/obo/CHEBI_2"><o:hasDbXref>chemidplus:7704-34-9</o:hasDbXref></rdf:Description></rdf:RDF>'''
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'test.gz';p.write_bytes(gzip.compress(xml.encode()))
            rows=linked.chebi_links(p)
        self.assertEqual(len(rows),2)
        self.assertEqual(len(json.loads(rows[0]['xrefs_original_json'])),2)
        self.assertTrue(all(r['mapping_status']=='multiple_ChEBI_forms_requires_review' for r in rows))

    def test_rhea_graph_uses_master_ids_and_explicit_participants(self):
        xml='''<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns:rh="http://rdf.rhea-db.org/">
        <rdf:Description rdf:about="http://rdf.rhea-db.org/1"><rh:equation>A = B</rh:equation><rh:status rdf:resource="http://rdf.rhea-db.org/Approved"/></rdf:Description>
        <rdf:Description rdf:about="http://rdf.rhea-db.org/2"><rh:equation>A =&gt; B</rh:equation><rh:status rdf:resource="http://rdf.rhea-db.org/Approved"/></rdf:Description>
        <rdf:Description rdf:about="http://rdf.rhea-db.org/Compound_1"><rh:accession>CHEBI:1</rh:accession><rh:name>A</rh:name><rh:formula>C</rh:formula></rdf:Description>
        <rdf:Description rdf:about="http://rdf.rhea-db.org/Participant_1"><rh:compound rdf:resource="http://rdf.rhea-db.org/Compound_1"/></rdf:Description>
        <rdf:Description rdf:about="http://rdf.rhea-db.org/1_L"><rh:contains rdf:resource="http://rdf.rhea-db.org/Participant_1"/><rh:contains2 rdf:resource="http://rdf.rhea-db.org/Participant_1"/></rdf:Description></rdf:RDF>'''
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'test.gz';p.write_bytes(gzip.compress(xml.encode()))
            d=Path(tmp)/'directions.tsv';d.write_text('RHEA_ID_MASTER\tRHEA_ID_LR\n1\t2\n')
            reactions,compounds,participants=linked.rhea_tables({'LNK_RHEA':p,'LNK_RHEA_DIR':d})
        self.assertEqual([r['rhea_id'] for r in reactions],['1'])
        self.assertEqual(participants[0]['compound_id'],'Compound_1')
        self.assertEqual(participants[0]['coefficient_original'],'2')
        self.assertEqual(reactions[0]['human_effect'],'unknown')


if __name__=='__main__':unittest.main()
