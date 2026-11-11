# Revision v2 status / errata

Revision v2 adds metrics.py (event-specific endpoints), lineage.py (untrusted observed ancestry), and verification.py (matched exploratory policies). Existing decide() remains a legacy low-level API for already validated records; its complete argument is untrusted in general. The new retrieval boundary pins key/authority and exact scope. See REVISION_REPORT.md for attribution and limits.

---

# Algorithms and defense guide
`core.py`: immutable records serialize to sorted compact JSON and are signed using Ed25519. Scope includes asset, authority, domain, purpose, version, issue time, expiry and Boolean grant. An authority's current record is its last event issued no later than simulation time. History lookup is linear in history length; real deployments need indexed authenticated storage. Determinism concerns decisions, not random production signing keys. No signing private keys are persisted.

`Graph.add` accepts only previously inserted parents, so cycles cannot be introduced. Iterative DFS returns each ancestor once in O(V+E). Actual sweep graphs are chains; multi-parent capability is tested separately.

`decide` first rejects known prohibitions/expired grants, then handles absent evidence, disconnected online checks, freshness and disclosed gaps. The snapshot-age check uses a half-open lease interval: age < TTL. It does not guarantee immediate revocation during an unexpired snapshot. Negative knowledge can safely withhold use even when other evidence is incomplete. It cannot establish legal prohibition beyond configured declarations.

`experiment.trial`: generate a fixed world per seed/condition, hide references through an assumed channel, then replay it across policies with independent caches. Ground truth reads full ancestry and current authority history; policies read only visible scoped records. The completeness flag is an explicit experimental assumption, not an algorithm for detecting omissions. A verifier that receives a falsely complete flag may accept unauthorized use.

Interpretation: fresh state answers “what do known authorities currently say?”; completeness answers “which authorities must be asked?”. One cannot substitute for the other. This distinction is the strongest defendable experimental insight, rather than any new signature, graph, hash or lease.

`media.py`: procedural shape images, real crop/resize/JPEG transforms; exact SHA-256 pixel digest and a 64-bit average hash. The latter thresholds small-image grayscale pixels around their mean and compares Hamming distance. Threshold eight retrieves candidates; it never creates permission. O(64) comparison is inexpensive but weak and vulnerable to structured collisions.

Bootstrap: first reduce decisions to trial rates, then average all conditions within each seed. Resample seed clusters to preserve common randomness across the full condition grid; paired differences subtract seed-specific policy means. The interval depends on the simulated workload and cannot quantify model misspecification.
