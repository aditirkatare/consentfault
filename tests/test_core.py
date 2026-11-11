import unittest
from dataclasses import replace
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from consentfault.core import *
from consentfault.experiment import Config,trial
from consentfault.media import *

class CoreTests(unittest.TestCase):
    def setUp(self):
        self.a=Authority('a'); self.s=self.a.update('x',0,expires=20)
    def test_signature(self): self.assertTrue(verify(self.s,self.a.key.public_key()))
    def test_tamper(self): self.assertFalse(verify(replace(self.s,record=replace(self.s.record,allowed=False)),self.a.key.public_key()))
    def test_wrong_key(self): self.assertFalse(verify(self.s,Ed25519PrivateKey.generate().public_key()))
    def test_revoke_boundary(self):
        self.a.revoke('x',10); self.assertTrue(self.a.current('x',9).record.allowed); self.assertFalse(self.a.current('x',10).record.allowed)
    def test_regrant(self):
        self.a.revoke('x',10); self.a.update('x',11); self.assertEqual(self.a.current('x',11).record.version,3)
    def test_purpose_domain(self):
        self.assertIsNone(self.a.current('x',0,'identity')); self.assertIsNone(self.a.current('x',0,purpose='train'))
    def test_expiry(self): self.assertEqual(decide('cached',[self.s.record],20,0,True,True,8),'deny')
    def test_lease_boundary(self):
        self.assertEqual(decide('lease',[self.s.record],7,0,False,True,8),'accept'); self.assertEqual(decide('lease',[self.s.record],8,0,False,True,8),'indeterminate')
    def test_partial(self): self.assertEqual(decide('guarded',[self.s.record],1,0,True,False,8),'indeterminate')
    def test_online_partition(self): self.assertEqual(decide('online',[self.s.record],1,0,False,True,8),'indeterminate')
    def test_no_evidence(self): self.assertEqual(decide('static',[],1,0,True,True,8),'indeterminate')
    def test_conflict(self): self.assertEqual(decide('guarded',[self.s.record,replace(self.s.record,allowed=False)],1,0,True,True,8),'deny')
    def test_future(self): self.assertEqual(decide('cached',[self.s.record],1,2,True,True,8),'indeterminate')
    def test_monotonic(self):
        self.a.revoke('x',10)
        with self.assertRaises(ValueError): self.a.update('x',9)
    def test_graph(self):
        g=Graph(); g.add('a'); g.add('b'); g.add('c',['a','b']); self.assertEqual(g.ancestors('c'),{'a','b','c'})
        with self.assertRaises(ValueError): g.add('a',['c'])
    def test_unknown_parent(self):
        with self.assertRaises(ValueError): Graph().add('x',['y'])
    def test_determinism(self):
        x,e=trial(Config(),3,20,10,.5,0,3); y,f=trial(Config(),3,20,10,.5,0,3)
        self.assertEqual(e,f)
        self.assertEqual([{k:v for k,v in r.items() if k!='decision_ns'} for r in x],[{k:v for k,v in r.items() if k!='decision_ns'} for r in y])
    def test_no_fault_online(self):
        rows,_=trial(Config(),1,0,1,0,0,3)
        self.assertEqual(next(r for r in rows if r['policy']=='online')['unauthorized_accepts'],0)
    def test_guard_reduces_to_lease(self):
        rows,_=trial(Config(),1,20,10,0,0,3)
        a,b=[r for r in rows if r['policy'] in ('lease','guarded')]
        for k in ('unauthorized_rate','legitimate_withheld_rate','indeterminate_rate'): self.assertEqual(a[k],b[k])
    def test_hidden_link_online_failure(self):
        rows,_=trial(Config(),1,0,1,1,0,3)
        self.assertGreater(next(r for r in rows if r['policy']=='online')['unauthorized_accepts'],0)
        self.assertEqual(next(r for r in rows if r['policy']=='guarded')['unauthorized_accepts'],0)
    def test_synthetic(self): self.assertEqual(digest(synthetic(1)),digest(synthetic(1)))
    def test_transform(self): self.assertNotEqual(digest(synthetic(1)),digest(transform(synthetic(1),1)))
    def test_hash(self): self.assertEqual(distance(synthetic(1),synthetic(1)),0)
    def test_undisclosed_gap(self):
        rows,_=trial(Config(),1,0,1,1,0,3,reveal_gaps=False)
        self.assertGreater(next(r for r in rows if r['policy']=='guarded')['unauthorized_accepts'],0)
    def test_invalid_config(self):
        with self.assertRaises(ValueError): Config(ttl=0).validate()
if __name__=='__main__': unittest.main()
