import unittest,tempfile,json,csv
from pathlib import Path
from dataclasses import replace
from consentfault.metrics import revocation_metrics
from consentfault.lineage import View,assess,world_graph,observe
from consentfault.verification import trial,run,validated,decision,MATCHED
from consentfault.experiment import Config,trial as old_trial,run as old_run
from consentfault.core import Authority

class MetricsTests(unittest.TestCase):
    def test_expiry_is_not_learning(self):
        rows,_=old_trial(Config(),1,0,1,0,0,3)
        r=next(r for r in rows if r['policy']=='static')
        self.assertEqual(r['revocation_validation_censored'],1)
        self.assertIsNone(r['revocation_validation_latency'])
        self.assertEqual(r['stable_nonacceptance_latency'],40)
        self.assertEqual(r['revocation_caused_denial_censored'],1)
    def test_independent_denial_not_but_for(self):
        rows,_=trial(1,'merge','complete',0,1,True)
        r=next(r for r in rows if r['policy']=='online')
        self.assertEqual(r['revocation_validation_latency'],0)
        self.assertIsNone(r['revocation_caused_denial_latency'])
        self.assertEqual(r['first_nonacceptance_latency'],0)
        self.assertGreater(r['revocation_supported_denial_count'],0)
    def test_receipt_validation_separate(self):
        e=[{'t':8,'decision':'accept','revocation_received':1}, {'t':9,'decision':'accept'}]
        m=revocation_metrics(e,8,10)
        self.assertEqual(m['revocation_receipt_latency'],0)
        self.assertEqual(m['revocation_validation_censored'],1)
        self.assertIsNone(m['revocation_validation_latency'])
    def test_first_and_stable_nonacceptance(self):
        e=[dict(t=t,decision=d) for t,d in enumerate(['deny','accept','deny','deny'],8)]
        m=revocation_metrics(e,8,12)
        self.assertEqual(m['first_nonacceptance_latency'],0)
        self.assertEqual(m['stable_nonacceptance_latency'],2)
    def test_all_accept_censoring(self):
        m=revocation_metrics([dict(t=t,decision='accept') for t in range(8,12)],8,12)
        self.assertEqual(m['stable_nonacceptance_censored'],1)
        self.assertEqual(m['revocation_validation_censored'],1)
        self.assertEqual(m['followup_seconds'],4)
    def test_first_revocation_at_zero_latency(self):
        rows,_=trial(2,'chain','complete',0,1,False)
        r=next(r for r in rows if r['policy']=='online')
        self.assertEqual(r['revocation_caused_denial_latency'],0)
        self.assertEqual(r['revocation_validation_latency'],0)
    def test_disconnection_learning_delayed(self):
        rows,_=trial(2,'chain','complete',10,1,False)
        r=next(r for r in rows if r['policy']=='online')
        self.assertGreater(r['revocation_validation_latency'],0)
    def test_never_fetched_after_expiry_not_caused(self):
        rows,_=trial(1,'chain','complete',0,1,False,expiry=8)
        r=next(r for r in rows if r['policy']=='online')
        self.assertEqual(r['revocation_validation_latency'],0)
        self.assertIsNone(r['revocation_caused_denial_latency'])
    def test_missing_root_never_learned(self):
        rows,_=trial(2,'chain','hidden',0,1,False)
        self.assertTrue(all(r['revocation_validation_censored']==1 for r in rows))

class LineageTests(unittest.TestCase):
    def test_merge_two_roots(self):
        self.assertEqual(world_graph('merge').ancestors('leaf'),{'root','other','left','right','leaf'})
    def test_diamond_shared_root_once(self):
        self.assertEqual(len(world_graph('diamond').ancestors('leaf')),4)
    def test_partial_dangling(self):
        e=assess(observe(world_graph('merge'),'partial'),'leaf')
        self.assertEqual(e.dangling,{'root'})
    def test_hidden_graph_closed_but_incomplete(self):
        v=observe(world_graph('merge'),'hidden');e=assess(v,'leaf')
        self.assertFalse(e.dangling);self.assertTrue(v.claimed_complete)
        self.assertIsNone(e.registered_coverage)
    def test_false_complete_not_trusted_structurally(self):
        rows,_=trial(1,'merge','false_complete',0,1,False)
        by={r['policy']:r for r in rows}
        self.assertGreater(by['signal_guard']['unauthorized_accepts'],0)
        self.assertEqual(by['structural_guard']['unauthorized_accepts'],0)
    def test_hidden_omission_defeats_structural_guard(self):
        rows,_=trial(1,'merge','hidden',0,1,False)
        by={r['policy']:r for r in rows}
        self.assertGreater(by['structural_guard']['unauthorized_accepts'],0)
        self.assertEqual(by['registered_guard']['unauthorized_accepts'],0)
    def test_false_negative_signal(self):
        g=world_graph('chain');v=View(g.parents,False);e=assess(v,'leaf')
        a=Authority('x');r=a.update('leaf',0).record
        self.assertEqual(decision('signal_guard',[r],1,0,True,e,v,4),'indeterminate')
        self.assertEqual(decision('structural_guard',[r],1,0,True,e,v,4),'accept')
    def test_missing_branch_preserves_other_ancestry(self):
        v=observe(world_graph('merge'),'missing_branch',True);e=assess(v,'leaf')
        self.assertIn('root',e.reachable);self.assertNotIn('other',e.reachable)
        self.assertFalse(e.registered_coverage)
    def test_cycle_detected(self):
        self.assertTrue(assess(View({'leaf':('a',),'a':('leaf',)},True),'leaf').cyclic)
    def test_unknown_leaf(self):
        self.assertIn('leaf',assess(View({},True),'leaf').dangling)
    def test_signal_does_not_change_structure(self):
        v=observe(world_graph('chain'),'hidden');w=replace(v,claimed_complete=False)
        self.assertEqual(assess(v,'leaf'),assess(w,'leaf'))
    def test_scoped_signature(self):
        a=Authority('owner');s=a.update('root',0)
        self.assertTrue(validated(s,a,'root',0))
        self.assertFalse(validated(s,a,'leaf',0))
        self.assertFalse(validated(s,a,'root',0,purpose='train'))
        self.assertFalse(validated(s,Authority('owner'),'root',0))
    def test_tampered_record(self):
        a=Authority('owner');s=a.update('root',0)
        self.assertFalse(validated(replace(s,record=replace(s.record,allowed=False)),a,'root',0))
    def test_future_record(self):
        a=Authority('owner');s=a.update('root',5)
        self.assertFalse(validated(s,a,'root',4))

class IntegrationTests(unittest.TestCase):
    def test_matched_query_budgets(self):
        rows,events=trial(2,'merge','hidden',10,6,False)
        matched=[r for r in rows if r['policy'] in MATCHED]
        self.assertEqual(len({r['queries'] for r in matched}),1)
        self.assertEqual(len({r['response_bytes'] for r in matched}),1)
        self.assertEqual(len(events),24*8)
    def test_revision_pipeline_and_overwrite_protection(self):
        config=dict(study_type='exploratory_verification',seeds=[200,201],topologies=['merge'],modes=['hidden'],outages=[0],cache_intervals=[1],conflicts=[False])
        with tempfile.TemporaryDirectory() as d:
            m=run(config,d);self.assertEqual(m['policy_runs'],16);self.assertFalse(m['media_evaluated'])
            with (Path(d)/'decisions.csv').open() as f: self.assertEqual(len(list(csv.DictReader(f))),384)
            with self.assertRaises(FileExistsError):run(config,d)
    def test_confirmatory_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):run({'study_type':'confirmatory'},d)
    def test_legacy_writer_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/'sentinel').write_text('preserve')
            with self.assertRaises(FileExistsError):old_run(Config(),d)
    def test_deterministic_revision_trace(self):
        r,e=trial(211,'diamond','false_complete',10,6,False)
        s,f=trial(211,'diamond','false_complete',10,6,False)
        self.assertEqual(e,f);self.assertEqual(r,s)
