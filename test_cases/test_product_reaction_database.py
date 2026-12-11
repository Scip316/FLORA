"""Boundary checks for source-qualified reaction and impact exports."""
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'EDA/scripts'))
sys.path.insert(0, str(ROOT / 'downloads/sources'))
from notebook_support import load_module
import acquire_evidence_extension as acquisition

database = load_module('product_reaction_database')


class ProductReactionTests(unittest.TestCase):
    def test_metabolites_stay_distinct_and_missing_CAS_is_not_an_identity(self):
        rows = [{'casrn': '121-75-5'}, {'casrn': '1634-78-2'}, {'casrn': None}, {'casrn': ''}]
        references = database.impact_chemicals(rows, {'121-75-5': 'malathion'})
        self.assertEqual([r['casrn'] for r in references], ['121-75-5', '1634-78-2'])
        self.assertEqual(references[1]['declared_reference'], 'False')

    def test_censored_and_missing_half_life_does_not_become_zero(self):
        for value in ['', 'NA', '<10', 'nan', 'inf']:
            self.assertIsNone(database.number(value))
        self.assertEqual(database.number('0'), 0)

    def test_annotation_retains_source_citations_and_context(self):
        original = {'ReferenceNumber': 1, 'Reference': ['a primary citation'],
                    'Value': {'StringWithMarkup': [{'String': 'In rats at the reported dose.'}]}}
        data = {'Record': {'RecordNumber': 4004, 'Section': [
            {'TOCHeading': 'Metabolism/Metabolites', 'Information': [original]}],
            'Reference': [{'ReferenceNumber': 1, 'SourceName': 'original depositor'}]}}
        row = database.annotations(data, 'asset', '121-75-5')[0]
        self.assertEqual(json.loads(row['information_original_json']), original)
        self.assertEqual(json.loads(row['source_reference_json'])['SourceName'], 'original depositor')
        self.assertEqual(row['human_risk_level'], 'unknown')

    def test_external_transformation_table_pointer_is_not_a_reaction(self):
        data = {'Record': {'RecordNumber': 4004, 'Section': [
            {'TOCHeading': 'Transformations', 'Information': [
                {'Value': {'ExternalTableName': 'transformations'}}]}]}}
        row = database.annotations(data, 'asset', '121-75-5')[0]
        self.assertEqual(row['text_original'], '')
        self.assertEqual(row['evidence_scope'], 'transformation_table_pointer_not_reaction_data')

    def test_prediction_taxonomy_does_not_become_observed_human_effect(self):
        con = sqlite3.connect(':memory:')
        con.row_factory = sqlite3.Row
        con.execute('CREATE TABLE rhea_reactions(rhea_id TEXT)')
        con.execute('CREATE TABLE related_chemical_pair_evidence(category TEXT,equation_or_schematic TEXT)')
        aggregation = {'Parent.CID': '4004', 'Parent.Compound.Name': 'malathion', 'Query.SMILES': 'A',
                       'In.Silico.Transformation.Product': 'B', 'CID': 'NA', 'Human': 'Yes'}
        def rows(path, *args):
            return [aggregation] if path == 'aggregation' else []
        try:
            with patch.object(database, 'read_csv', side_effect=rows):
                reactions, _ = database.reaction_tables(con, {'EXT_EXPOSOME_AGGREGATION': 'aggregation',
                                                             'EXT_EXPOSOME_BIOTRANSFORMER': 'biotransformer'})
            row = reactions[0]
            self.assertEqual(row['evidence_status'], 'in_silico_not_observed')
            self.assertEqual(row['human_effect'], 'unknown')
            self.assertEqual(row['fruit_effect'], 'unknown')
            self.assertIsNone(row['successor_cid'])
            self.assertEqual(row['equation_original'], '')
        finally:
            con.close()

    def test_apvma_name_matches_stay_candidates_and_orphans_are_retained(self):
        sources = {
            'product': [{'pcode': 'P1', 'prodtype': 'A'}, {'pcode': 'V1', 'prodtype': 'V'}],
            'prodcon': [{'pcode': 'P1', 'ccode': 'A  '}, {'pcode': 'missing', 'ccode': 'A  '}],
            'constit': [{'ccode': 'A  ', 'cname': 'MALATHION', 'clevel1': 'ACTIVE'}],
            'host': [{'hostcode': 'F  ', 'hostdesc': 'FRUIT'}], 'formul_list': [{'fdesc': 'LIQUID'}],
            'prodtype_list': [{'hlevel1': 'INSECTICIDE'}],
        }
        with tempfile.TemporaryDirectory() as temp:
            use = Path(temp) / 'uses.csv'
            use.write_text('pcode,hostcode,pestcode\nP1,F  ,X\nV1,F  ,X\n', encoding='utf-8')
            paths = {'EXT_APVMA_' + k.upper(): k for k in sources}
            paths['EXT_APVMA_PRODUSE'] = use
            with patch.object(database, 'read_csv', side_effect=lambda p: sources[p]):
                tables, coverage = database.apvma_tables(paths, {'121-75-5': 'malathion'})
        self.assertEqual(coverage['source_component_rows'], 2)
        self.assertEqual(coverage['joined_components'], 1)
        self.assertEqual(coverage['unmatched_components'], 1)
        self.assertEqual(tables['apvma_component_candidates'][0]['mapping_status'], 'candidate_requires_form_identity_review')
        self.assertEqual(coverage['use_source_rows'], 2)
        self.assertEqual(coverage['use_excluded_rows'], 1)
        self.assertEqual(tables['apvma_uses'][0]['host_description'], 'FRUIT')

    def test_foreign_key_errors_are_detected(self):
        con = sqlite3.connect(':memory:')
        try:
            con.execute('PRAGMA foreign_keys=ON')
            database.add_table(con, 'parent', [{'id': 'known'}], primary='id')
            database.add_table(con, 'child', [{'id': 'child', 'parent': 'absent'}], primary='id',
                               foreign=[('parent', 'parent', 'id')])
            with self.assertRaisesRegex(ValueError, 'Foreign key violations'):
                database.validate_database(con)
        finally:
            con.close()

    def test_source_mismatch_does_not_replace_published_database(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'published.sqlite'
            path.write_bytes(b'previous valid publication')
            with patch.object(database, 'DATABASE', path), patch.object(database, 'checked_sources',
                                                                       side_effect=ValueError('Changed original')):
                with self.assertRaisesRegex(ValueError, 'Changed original'):
                    database.build()
            self.assertEqual(path.read_bytes(), b'previous valid publication')


class AcquisitionTests(unittest.TestCase):
    def test_owner_checksum_mismatch_is_not_acquired(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'data.csv'
            path.write_bytes(b'x\n1\n')
            row = {'asset_id': 'EXT_TEST', 'source_id': 'test', 'file_name': 'data.csv',
                   'url': 'https://example.org/data.csv', 'landing_url': '', 'dataset_version': '1',
                   'license': 'test', 'expected_bytes': '4', 'expected_md5': 'incorrect'}
            with patch.object(acquisition, 'target_for', return_value=path), patch.object(
                acquisition.shared, 'acquire', return_value={'status': 'acquired', 'error': ''}
            ):
                result = acquisition.acquire_one(row, {})
            self.assertEqual(result['status'], 'failed')
            self.assertIn('MD5 mismatch', result['error'])
            self.assertEqual(path.read_bytes(), b'x\n1\n')

    def test_destination_rejects_path_traversal(self):
        for name in ['../outside.json', '..\\outside.json']:
            with self.assertRaises(ValueError):
                acquisition.target_for({'asset_id': 'EXT_TEST', 'file_name': name})


if __name__ == '__main__':
    unittest.main()
