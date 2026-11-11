# Revision v2 status / errata

Revision v2 no longer treats publisher completeness claims as trustworthy. See BASELINES_V2.md and REVISION_REPORT.md for hidden omissions, false claims and the separately trusted ingestion-roster arm. The legacy text below applies to the historical v0.1 sweep.

---

# Threat model
Assets move through a cooperating publishing or AI-media ingestion pipeline. Authorities sign scoped temporal records; verifiers cache records and may be disconnected. An attacker can exploit stale grants, omit derivation references or present content after revocation. Independent legitimate authorities can disagree. The simulator explicitly instantiates these channels; it does not implement a full adversarial network.

Trusted: authority keys and identity assignment; authority event history; simulator oracle; local verifier clock; correctness of disclosed gap flags. Ed25519 verifies origin/integrity of records, not whether the signer has legal authority. No C2PA trust-list or certificate implementation. Signature tampering and wrong-key rejection are tested. The decision function consumes already-verified records; callers must validate them before invocation.

Attacker cannot forge signatures under an uncompromised key. Compromised authorities, equivocation, rollback-resistant storage, malicious verifier bypass, clock skew, denial-of-service, credential rotation and privacy attacks against hashes are not modeled quantitatively. Newer versions are fetched by an honest authority; the cache is not a general replay-resistant protocol.

Visible gaps are an optimistic signal. A dishonest editor that removes a branch and also its evidence of existence defeats completeness checking. The oracle DAG is evaluation-only. Multi-parent graphs exist in the graph API and tests, but the sweep uses chains. There is no control over copied or unobservable media, remote deletion, model unlearning or already completed downstream operations.
