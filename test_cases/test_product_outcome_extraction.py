"""Synthetic checks for outcome grain, original units and source structure."""
import csv
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'EDA/scripts'))
from notebook_support import load_module
m=load_module('product_chain')


def table(html):
    p=m.OutcomeHTML();p.feed(html);return next(m.outcome_nodes(p.root,'table'))


class OutcomeExtractionTests(unittest.TestCase):
    def test_spans_retain_physical_cell_origin_without_duplicate_values(self):
        t=table('<table><tr><th rowspan="2">Crop</th><th colspan="2">Results</th></tr><tr><th>Mo</th><th>RA</th></tr></table>')
        grid,cells=m.outcome_matrix(t)
        self.assertEqual((len(grid),len(grid[0]),len(cells)),(2,3,4))
        self.assertIs(grid[0][0],grid[1][0])
        self.assertIs(grid[0][1],grid[0][2])

    def test_structural_gap_is_refused(self):
        with self.assertRaisesRegex(ValueError,'gap'):
            m.outcome_matrix(table('<table><tr><td>A</td><td>B</td></tr><tr><td>C</td></tr></table>'))

    def test_overlapping_span_is_refused(self):
        with self.assertRaisesRegex(ValueError,'Overlapping'):
            m.outcome_matrix(table('<table><tr><td>A</td><td rowspan="2">B</td></tr><tr><td colspan="2">C</td></tr></table>'))

    def test_span_cannot_extend_beyond_source_table(self):
        with self.assertRaisesRegex(ValueError,'span'):
            m.outcome_matrix(table('<table><tr><td rowspan="3">A</td></tr></table>'))

    def test_below_limit_is_an_upper_bound_and_not_an_exact_zero(self):
        r=m.outcome_value('< 0.01')
        self.assertEqual(r['upper_bound'],'0.01')
        self.assertEqual(r['numeric_value'],'')
        self.assertEqual(r['qualifier'],'<')

    def test_original_multiplicity_is_not_expanded_into_trial_ids(self):
        r=m.outcome_value('15 \u00d7 < 0.05')
        self.assertEqual(r['represented_count'],'15')
        self.assertEqual(r['upper_bound'],'0.05')
        self.assertEqual(r['numeric_value'],'')

    def test_reported_zero_and_missing_values_remain_different(self):
        self.assertEqual(m.outcome_value('0')['numeric_value'],'0')
        for value in ['', '-', '\u2013', 'n/a']:
            with self.subTest(value=value):
                r=m.outcome_value(value)
                self.assertEqual(r['parse_status'],'source_missing')
                self.assertEqual(r['numeric_value'],'')

    def test_unrecognised_expression_is_quarantined_without_a_numeric_guess(self):
        for value in ['0.02-0.09','trace','0.1 possibly','NaN']:
            r=m.outcome_value(value)
            self.assertEqual(r['expression_original'],value)
            self.assertEqual(r['parse_status'],'unparsed')
            self.assertEqual(r['numeric_value'],'')

    def human(self,value='0',unit='persons',expression='no deaths',text='no deaths',denominator='56'):
        row=dict(record_id='TEST',source_id='H',context_selector='Results',original_expression=expression,
            value_original=value,qualifier='=',unit_original=unit,denominator_original=denominator,
            cohort_id='SHARED',overlap_family='FAMILY')
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'review.csv'
            with p.open('w',encoding='utf-8',newline='') as f:
                w=csv.DictWriter(f,fieldnames=list(row));w.writeheader();w.writerow(row)
            parser=m.OutcomeHTML();parser.feed('<article><sec><title>Results</title><p>'+text+'</p></sec></article>')
            plan=m.pd.DataFrame([dict(source_id='H',output_kind='human_reviewed_narrative')])
            with patch.object(m,'HUMAN_OUTCOMES',p):
                return m.outcome_human_records(plan,{'H':{'sha256':'fixture','url':'synthetic'}},{'H':parser.root})

    def test_clinical_reported_zero_is_retained_with_population_and_overlap(self):
        r=self.human().iloc[0]
        self.assertEqual(r.value_original,'0')
        self.assertEqual(r.denominator_original,'56')
        self.assertEqual(r.cohort_id,'SHARED')
        self.assertTrue(r.cohort_overlap_not_pooled)
        self.assertFalse(r.food_exposure_observed)

    def test_clinical_percent_is_not_inverted_into_patient_count(self):
        r=self.human('1.9','%','1.9%','1.9%').iloc[0]
        self.assertEqual((r.value_original,r.unit_original),('1.9','%'))
        self.assertTrue(r.percentages_not_inverted_to_counts)

    def test_clinical_source_anchor_is_required(self):
        with self.assertRaisesRegex(ValueError,'anchor missing'):self.human(text='different paragraph')

    def test_impossible_clinical_counts_and_percentages_are_refused(self):
        for value,unit in [('57','persons'),('1.5','persons'),('101','%'),('NaN','%')]:
            with self.subTest(value=value,unit=unit):
                with self.assertRaises(ValueError):self.human(value,unit)

    def test_unknown_source_cannot_supply_crop_or_clinical_records(self):
        with self.assertRaisesRegex(ValueError,'not acquired'):m.extract_outcomes({})

    def test_preview_retains_metabolite_association_and_its_reviewed_link(self):
        tables=dict(product_outcome_links=m.pd.DataFrame([dict(product_id='P',outcome_table='animal_toxicology',
            outcome_id='A',association='related_metabolite_reference_not_declared',evidence_link='RH011')]),
            animal_toxicology=m.pd.DataFrame([dict(record_id='A',casrn='1113-02-6')]))
        result=m.outcome_preview(tables,'P',['animal_toxicology'])['animal_toxicology']
        self.assertEqual(result['record_count'],1)
        self.assertEqual(result['preview'][0]['association'],'related_metabolite_reference_not_declared')
        self.assertEqual(result['preview'][0]['evidence_link'],'RH011')

    def test_metabolite_link_cannot_be_created_without_reviewed_relationship(self):
        missing=m.pd.DataFrame(columns=['evidence_id','participants_json'])
        with self.assertRaisesRegex(ValueError,'reviewed dimethoate/omethoate'):
            m.link_outcomes({},m.pd.DataFrame(),missing)


if __name__=='__main__':unittest.main()
