"""Reaction/health evidence must retain identities, study scope and unknowns."""
import json
from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'EDA/scripts'))
from notebook_support import load_module
m=load_module('reaction_health')


def targets():return m.pd.DataFrame([dict(casrn='A',name='Alpha'),dict(casrn='B',name='Beta')])
def searches(exact=None,candidates=None):
    return m.pd.DataFrame([dict(cas_a='A',cas_b='B',reviewed_binary_source_ids_json=json.dumps(exact or []),
        identity_limited_candidate_sources_json=json.dumps(candidates or []),status='bounded_search')])
def claim(identifier='E',scope='binary',participants=None,category='mixture'):
    return dict(evidence_id=identifier,participants_json=json.dumps(participants or ['A','B']),participant_scope=scope,
        category=category,source_id='S',source_anchor='documented',equation_status='not_applicable',equation_or_schematic='',human_risk_level='unknown')


class ReactionHealthTests(unittest.TestCase):
    def test_pair_order_is_symmetric_and_same_chemical_is_refused(self):
        self.assertEqual(m.canonical_pair('B','A'),('A','B'))
        with self.assertRaises(ValueError):m.canonical_pair('A','A')

    def test_invalid_or_duplicate_participants_are_not_an_inventory(self):
        for value in ['{}','[]','["A","A"]','[null]']:
            with self.subTest(value=value),self.assertRaises(ValueError):m.decode_participants(value)

    def test_unstudied_pair_retains_unknowns(self):
        evidence=m.pd.DataFrame([claim('OTHER',participants=['C','D'])])
        pair=m.make_pair_matrix(targets(),evidence,searches()).iloc[0]
        self.assertEqual(pair.biological_evidence_status,'not_established_in_reviewed_sources')
        self.assertEqual(pair.chemical_reaction_status,'not_established_in_reviewed_sources')
        self.assertEqual(pair.human_risk_level,'unknown')

    def test_three_component_study_cannot_be_projected_into_binary_effect(self):
        e=m.pd.DataFrame([claim(scope='multi_component',participants=['A','B','C'],category='larger_mixture')])
        pair=m.make_pair_matrix(targets(),e,searches()).iloc[0]
        self.assertEqual(json.loads(pair.biological_evidence_ids_json),[])
        self.assertEqual(json.loads(pair.larger_mixture_context_ids_json),['E'])

    def test_identity_limited_candidate_does_not_become_exact_pair(self):
        e=m.pd.DataFrame([claim(scope='named_binary_identity_unconfirmed',category='identity_limited_mixture')])
        pair=m.make_pair_matrix(targets(),e,searches(candidates=['S'])).iloc[0]
        self.assertEqual(json.loads(pair.biological_evidence_ids_json),[])
        self.assertEqual(json.loads(pair.identity_limited_candidates_json),['E'])

    def test_measured_biological_effect_does_not_establish_chemical_reaction(self):
        pair=m.make_pair_matrix(targets(),m.pd.DataFrame([claim()]),searches(exact=['S'])).iloc[0]
        self.assertEqual(pair.biological_evidence_status,'source_specific_nonhuman_evidence')
        self.assertEqual(pair.reaction_product,'unknown')
        self.assertEqual(pair.direct_human_mixture_outcome,'not_established')
        self.assertEqual(pair.preharvest_food_pair_outcome,'not_established')

    def test_missing_pair_search_is_an_explicit_failure(self):
        e=m.pd.DataFrame([claim()])
        with self.assertRaisesRegex(ValueError,'search inventory'):m.make_pair_matrix(targets(),e,searches().iloc[:0])

    def validate(self,evidence,observations=None,depth='selected_primary_content',text='documented source'):
        sources=m.pd.DataFrame([dict(source_id='S',review_depth=depth)])
        if observations is None:observations=m.pd.DataFrame(columns=['observation_id'])
        return m.validate_evidence(m.pd.DataFrame(evidence),observations,sources,{'S':text})

    def test_source_anchor_and_review_depth_are_required(self):
        with self.assertRaisesRegex(ValueError,'anchor absent'):self.validate([claim()],text='unrelated')
        with self.assertRaisesRegex(ValueError,'Discovery metadata'):self.validate([claim()],depth='discovery_only')

    def test_equation_or_risk_score_cannot_be_inferred_from_mixture(self):
        e=claim();e.update(equation_or_schematic='A + B -> C',equation_status='schematic_not_balanced')
        with self.assertRaisesRegex(ValueError,'Equation cannot'):self.validate([e])
        e=claim();e['human_risk_level']='high'
        with self.assertRaisesRegex(ValueError,'risk levels'):self.validate([e])

    def test_numeric_observation_preserves_parent_source_and_participants(self):
        obs=m.pd.DataFrame([dict(observation_id='O',evidence_id='E',source_id='S',participants_json='["C"]',
            unit_original='percent',condition_original='test-specific',value_original='5')])
        with self.assertRaisesRegex(ValueError,'provenance/participant'):self.validate([claim()],obs)
        obs.loc[0,'participants_json']='["A"]';obs.loc[0,'unit_original']=''
        with self.assertRaisesRegex(ValueError,'unit/condition'):self.validate([claim()],obs)

    def test_nutrient_and_unresolved_names_never_gain_molecular_identities(self):
        compounds=m.pd.DataFrame([dict(casrn='',declaration_kind='nutrient_guarantee_as_printed',chemical_original='NITROGEN'),
            dict(casrn='',declaration_kind='named_chemical_form_unresolved',chemical_original='rooting acid')])
        coverage=m.ingredient_coverage(compounds,m.pd.DataFrame([claim()]),targets())
        self.assertTrue(coverage.casrn.eq('').all())
        self.assertTrue(coverage.review_evidence_ids_json.eq('[]').all())
        self.assertTrue(coverage.food_risk_level.eq('unknown').all())

    def reference(self,**changes):
        row=dict(reference_id='R',chemical_casrn='A',parent_context_casrn='',descriptor='NOAEL',
            unit_original='mg/kg bw/day',authority_context='source-specific',time_basis='one_year_dietary',
            population_type='animal_study',upper_bound='15.5',lower_bound='',numeric_token='15.5')
        row.update(changes)
        return m.pd.DataFrame([row])

    def test_animal_study_point_cannot_be_labelled_consumer_guidance(self):
        sources=m.pd.DataFrame([dict(source_id='S',review_depth='selected_primary_content')])
        ref=self.reference(source_id='S',population_type='consumer_guidance')
        with self.assertRaisesRegex(ValueError,'cannot become consumer guidance'):
            m.validate_references(ref,sources,{'S':'NOAEL 15.5 mg/kg bw/day'})

    def test_reference_number_and_original_unit_must_be_present(self):
        sources=m.pd.DataFrame([dict(source_id='S',review_depth='selected_primary_content')])
        with self.assertRaisesRegex(ValueError,'number absent'):
            m.validate_references(self.reference(source_id='S'),sources,{'S':'NOAEL 115.5 mg/kg bw/day'})
        with self.assertRaisesRegex(ValueError,'descriptor/unit/context'):
            m.validate_references(self.reference(source_id='S',unit_original=''),sources,{'S':'NOAEL 15.5'})

    def test_metabolite_reference_is_not_a_parent_guidance_value(self):
        target=m.pd.DataFrame([dict(casrn='60-51-5',name='dimethoate')])
        e=m.pd.DataFrame([dict(evidence_id='H',category='health',participants_json='["60-51-5"]',endpoint='AChE')])
        refs=m.pd.DataFrame([dict(reference_id='PARENT',chemical_casrn='60-51-5',parent_context_casrn=''),
            dict(reference_id='CHILD',chemical_casrn='1113-02-6',parent_context_casrn='60-51-5')])
        profile=m.make_profiles(target,e,refs).iloc[0]
        self.assertEqual(json.loads(profile.own_reference_record_ids_json),['PARENT'])
        self.assertEqual(json.loads(profile.related_metabolite_reference_ids_json),['CHILD'])


if __name__=='__main__':unittest.main()
