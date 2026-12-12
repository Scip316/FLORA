"""Evidence handling for additional source-qualified toxicology references."""
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'EDA/scripts'))
from notebook_support import load_module

linked = load_module('linked_databases')


def source_row(cas='69-72-7', **changes):
    row = dict(CASRN=cas, NAME='salicylic acid', DTXSID='source-id',
               SPECIES_COMMON='Rat', SPECIES_SUPERCATEGORY='Mammals',
               EXPERIMENTAL_RECORD='experimental', TOXVAL_NUMERIC='0.0100',
               TOXVAL_TYPE='NOAEL', TOXVAL_UNITS='mg/kg-day', SOURCE_HASH='shared',
               QUALIFIER='<', EXPOSURE_ROUTE='oral', STUDY_DURATION_VALUE='28', STUDY_DURATION_UNITS='days')
    row.update(changes)
    return row


class ToxicologyExtensionTests(unittest.TestCase):
    def extract(self, rows):
        with patch.object(linked, 'excel', return_value=rows):
            return linked.toxval_tables({'LNK_TVAL_ECHA': 'fixture'}, ('LNK_TVAL_ECHA',))

    def test_source_precision_qualifiers_protocol_and_row_grain_survive(self):
        rows = [source_row(), source_row()]
        records, identities, coverage = self.extract(rows)
        self.assertEqual(len(records), 2)  # Same hash is not a licence to merge source rows.
        self.assertEqual([r['source_excel_row'] for r in records], ['2', '3'])
        self.assertEqual(len({r['record_id'] for r in records}), 2)
        self.assertEqual(records[0]['TOXVAL_NUMERIC'], '0.0100')
        self.assertEqual(records[0]['QUALIFIER'], '<')
        self.assertEqual(records[0]['STUDY_DURATION_VALUE'], '28')
        self.assertEqual(records[0]['STUDY_DURATION_UNITS'], 'days')
        self.assertEqual(records[0]['TOXVAL_UNITS'], 'mg/kg-day')
        self.assertEqual(records[0]['human_harm'], 'unknown')
        self.assertEqual(records[0]['evidence_scope'], 'nonhuman_mammals')
        self.assertEqual(identities[0]['source_locator'], 'toxval!2')
        self.assertEqual(coverage[0]['source_rows'], '2')

    def test_identity_selection_uses_exact_cas_and_keeps_excluded_denominator(self):
        records, _, coverage = self.extract([
            source_row(cas=''), source_row(cas='69-72-8'), source_row()])
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]['casrn'], '69-72-7')
        self.assertEqual(records[0]['source_excel_row'], '4')
        self.assertEqual(coverage[0]['source_rows'], '3')
        self.assertEqual(coverage[0]['selected_rows'], '1')

    def test_guidance_and_missing_values_do_not_become_observed_harm_or_zero(self):
        records, _, _ = self.extract([source_row(
            SPECIES_COMMON='Human', EXPERIMENTAL_RECORD='not experimental', TOXVAL_NUMERIC='')])
        self.assertEqual(records[0]['evidence_scope'], 'human_target_guidance_not_clinical')
        self.assertIsNone(records[0]['value_numeric'])
        self.assertEqual(records[0]['TOXVAL_NUMERIC'], '')
        self.assertEqual(records[0]['human_harm'], 'unknown')

    def test_undetermined_human_record_is_not_relabelled_as_guidance(self):
        records, _, _ = self.extract([source_row(
            SPECIES_COMMON='Human', EXPERIMENTAL_RECORD='undetermined')])
        self.assertEqual(records[0]['evidence_scope'], 'human_source_record_requires_review')
        self.assertEqual(records[0]['EXPERIMENTAL_RECORD'], 'undetermined')

    def test_no_target_records_still_reports_source_coverage(self):
        records, identities, coverage = self.extract([source_row(cas='')])
        self.assertEqual(records, [])
        self.assertEqual(identities, [])
        self.assertEqual(coverage[0]['source_rows'], '1')
        self.assertEqual(coverage[0]['selected_rows'], '0')

    def test_missing_planned_source_is_rejected(self):
        with self.assertRaisesRegex(ValueError, 'Required toxicology sources missing'):
            linked.toxval_tables({}, ('LNK_TVAL_ECHA',))


if __name__ == '__main__':
    unittest.main()
