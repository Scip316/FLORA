"""Keep acquired originals and manual web-only fruit evidence distinct."""
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'EDA/scripts'))
from notebook_support import load_module
m=load_module('product_chain')


class FollowupFruitEvidenceTests(unittest.TestCase):
    def frames(self):
        contexts=m.pd.DataFrame([dict(context_id='T',source_id='ACQUIRED')])
        observations=m.pd.DataFrame([dict(observation_id='O',context_id='T',source_id='ACQUIRED',
            value_original='0.75',qualifier_original='=',unit_original='mg/kg',
            fruit_part='whole_fruit_measured',days_after_last_application='0',
            observation_type='measured_field_residue')])
        return contexts,observations,m.pd.DataFrame(columns=['source_id'])

    def test_acquired_source_keeps_hash_and_manual_transcription_status(self):
        result=m.validate_fruit_records(*self.frames(),{'ACQUIRED':{'sha256':'verified-original'}})
        self.assertEqual(result.iloc[0].source_sha256,'verified-original')
        self.assertEqual(result.iloc[0].source_validation,'manual_transcription_acquired_original_hash_verified')
        self.assertEqual(result.iloc[0].exact_measurement_value,'0.75')

    def test_acquired_record_cannot_be_accepted_without_source(self):
        with self.assertRaisesRegex(ValueError,'provenance'):m.validate_fruit_records(*self.frames())

    def test_source_must_not_be_both_web_only_and_acquired(self):
        c,o,w=self.frames();w=m.pd.DataFrame([dict(source_id='ACQUIRED')])
        with self.assertRaisesRegex(ValueError,'Ambiguous'):m.validate_fruit_records(c,o,w,{'ACQUIRED':{'sha256':'x'}})

    def test_acquired_source_requires_verified_hash(self):
        with self.assertRaisesRegex(ValueError,'hash'):m.validate_fruit_records(*self.frames(),{'ACQUIRED':{}})

    def test_measured_fruit_cannot_hide_calculated_or_modelled_value(self):
        c,o,w=self.frames();o.loc[0,'observation_type']='modelled_curve'
        with self.assertRaisesRegex(ValueError,'Measured fruit'):m.validate_fruit_records(c,o,w,{'ACQUIRED':{'sha256':'x'}})

    def test_nonfinite_residue_is_refused(self):
        for value in ['NaN','inf','-1']:
            with self.subTest(value=value):
                c,o,w=self.frames();o.loc[0,'value_original']=value
                with self.assertRaisesRegex(ValueError,'qualifier/unit/value'):m.validate_fruit_records(c,o,w,{'ACQUIRED':{'sha256':'x'}})


if __name__=='__main__':unittest.main()
