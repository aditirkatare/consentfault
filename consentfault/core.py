"""Signed temporal records and policy decisions. All time is integer simulation seconds."""
from dataclasses import dataclass, asdict
import json
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature

@dataclass(frozen=True)
class Record:
    asset: str
    authority: str
    domain: str
    purpose: str
    version: int
    issued: int
    expires: int
    allowed: bool
    def payload(self):
        return json.dumps(asdict(self), sort_keys=True, separators=(',', ':')).encode()

@dataclass(frozen=True)
class Signed:
    record: Record
    signature: bytes

class Authority:
    def __init__(self, name, key=None):
        self.name = name
        self.key = key or Ed25519PrivateKey.generate()
        self.history = {}
    def update(self, asset, now, allowed=True, expires=10000, purpose='publish', domain='asset'):
        k = (asset, domain, purpose)
        h = self.history.setdefault(k, [])
        if h and now < h[-1].record.issued:
            raise ValueError('nonmonotonic authority event')
        if expires <= now:
            raise ValueError('expiry must follow issuance')
        r = Record(asset,self.name,domain,purpose,len(h)+1,now,expires,allowed)
        s = Signed(r,self.key.sign(r.payload()))
        h.append(s)
        return s
    def current(self, asset, now, domain='asset', purpose='publish'):
        h = self.history.get((asset,domain,purpose), [])
        return next((s for s in reversed(h) if s.record.issued <= now),None)
    def revoke(self, asset, now, **kwargs):
        return self.update(asset,now,False,**kwargs)

def verify(s, public_key):
    try:
        public_key.verify(s.signature,s.record.payload())
        return True
    except (InvalidSignature, ValueError):
        return False

class Graph:
    def __init__(self):
        self.parents = {}
    def add(self, node, parents=()):
        if node in self.parents or any(p not in self.parents for p in parents):
            raise ValueError('duplicate node or unknown parent')
        self.parents[node] = tuple(parents)
    def ancestors(self, node):
        seen, stack = set(), [node]
        while stack:
            n = stack.pop()
            if n not in seen:
                seen.add(n)
                stack.extend(self.parents[n])
        return seen

POLICIES = ('static','cached','online','lease','guarded')

def decide(policy, records, now, observed_at, online, complete, ttl):
    """Known denials dominate. Missing evidence is indeterminate, never implicit permission.
    complete is a disclosed evidence-completeness signal, not access to the oracle graph.
    """
    if policy not in POLICIES or ttl <= 0:
        raise ValueError('invalid policy or ttl')
    if observed_at > now or any(r.issued > now for r in records):
        return 'indeterminate'
    if any(not r.allowed or now >= r.expires for r in records):
        return 'deny'
    if not records:
        return 'indeterminate'
    if policy == 'online' and not online:
        return 'indeterminate'
    if policy in ('lease','guarded') and now-observed_at >= ttl:
        return 'indeterminate'
    if policy == 'guarded' and not complete:
        return 'indeterminate'
    return 'accept'
