# Revision v2 status / errata

Historical v0.1 draft below. Its PDF is retained unchanged for provenance, not a current corrected manuscript. The latency interpretation and novelty positioning require the errata in REVISION_REPORT.md and FULL_TEXT_REVIEW.md. Do not submit it as a validated paper.

---

# Temporal Consent Enforcement Across AI Media Derivation Chains Under Partial Observability

CONSENTFAULT | Technical report draft | 10 November 2026 | Exploratory simulation

## Abstract

Changing permission state and incomplete media lineage are separate evidence failures. We implement a small signed-record simulator and compare five cooperating-verifier policies across 108 conditions with 30 paired seeds each. A conservative intervention combines bounded snapshot age with withholding for disclosed lineage gaps. Its apparent safety benefit comes with substantial legitimate-use withholding and depends on gap observability. A separate pixel experiment uses synthetic images and actual transformations. These are exploratory model results, not a deployed consent system.

## 1. Problem and prior work

The CAWG July 2026 draft already represents changing consent through references to authoritative records and separates asset and identity domains [1]. C2PA describes provenance ingredients and content bindings [2]; validating such evidence is distinct from establishing a current scoped grant. ODRL and PROV provide established policy and derivation concepts [3,4]. Distributed consistency and token introspection precede this project [5,6]. No new pointer, signature, lease or fingerprint primitive is claimed.

The candidate contribution is a reproducible joint-fault benchmark: what happens when a verifier refreshes permissions for an incomplete set of ancestors? Current lineage reconstruction [7] and robust fingerprints [8] motivate evaluating observation error, but this pilot does not reproduce those systems. A targeted twenty-entry audit remains provisional because several papers were assessed at abstract level.

## 2. Evidence boundaries

Consent is a scoped declaration; provenance is a history; exact asset identity is a digest; similarity is a retrieval cue; enforcement is a cooperating service withholding a new operation. A valid signature establishes record integrity under a configured key, not ownership, subject identity or lawful authority. Copies outside cooperating services remain uncontrolled.


<!-- page break -->

## 3. Model and implementation

The oracle is the complete derivation DAG plus authoritative event histories. A publish request requires active asset grants for all ancestors including the leaf and a separate identity-domain grant on the leaf. Latest event within each authority/domain/purpose wins; required grants are intersected and known denial dominates. This deliberately limited convention is not legal adjudication.

Records bind asset, authority, domain, purpose, version, issue time, expiry and grant status using canonical JSON and Ed25519 signatures. A topologically inserted graph prevents cycles; iterative traversal returns required ancestry. Grant, expiry, revocation and regrant operations are implemented. The sweep uses chains; graph tests also exercise multiple parents. No real C2PA manifest encoding or certificate trust infrastructure exists.

Static caches the initial records; cached refreshes periodically when connected; online refreshes every connected decision and otherwise returns indeterminate; lease adds a snapshot-age cutoff; guarded adds indeterminate handling for disclosed lineage gaps. All check known expiry and denial. Similarity never supplies authorization. The decision API expects previously verified records.

## 4. Protocol

Horizon is 80 simulation seconds, root revocation at 30, initial expiry at 70. Outages begin at 27 and last 0, 20 or 45 seconds. Refresh intervals are 1, 10 or 30; severity 0, 0.5 or 1; subject-denial probability 0 or 0.5; chain depth 1 or 3. Thirty seeds 0-29 are shared across five policies: 16,200 policy-runs and 1,296,000 decisions.

Assumed per-edge omission probability is 0.6 times severity. A disclosed omission removes the root reference; the intervention receives a gap flag but no oracle ancestors. This is an optimistic observation model. A separate sensitivity condition hides that flag. Actual crop, resize and JPEG transformations are measured independently on 50 procedural images, with paired unrelated controls and average-hash threshold eight. The image experiment does not calibrate omission probabilities.

The main sweep is exploratory: its protocol was written after launch. A separate reduced fresh-seed holdout was internally precommitted after pilot inspection; it is not a public preregistration or independent replication.


<!-- page break -->

## 5. Exploratory results

Table: macro means and 95% seed-cluster bootstrap intervals. Unauthorized acceptance is conditional on oracle-disallowed decisions; legitimate withholding is conditional on oracle-allowed decisions. Intervals reflect simulated seed variability only.

Policy | Unauthorized acceptance | Legitimate withholding
static | 60.67% [55.33, 65.33] | 0.00% [0.00, 0.00]
cached | 40.95% [36.90, 45.60] | 0.00% [0.00, 0.00]
online | 12.13% [9.10, 14.93] | 6.67% [6.67, 6.67]
lease | 10.21% [7.96, 12.45] | 31.11% [31.11, 31.11]
guarded | 0.83% [0.69, 0.98] | 57.65% [51.90, 63.51]
Run-level rates are averaged equally across configured conditions within each seed. One thousand bootstrap draws resample seed clusters. Known legitimate rejection is zero in this workload; that does not imply uninterrupted legitimate access because indeterminate outcomes also withhold use.

The paired guarded-minus-lease unauthorized difference is about -9.37 percentage points, while legitimate withholding rises about 26.53 points. These differences quantify the chosen workload, not an optimal operating point. Guarded still permits some stale post-revocation requests while a snapshot remains within its age bound.

![Exploratory tradeoff](../results/main/tradeoff.png)
The initial full run wrote raw outcomes but failed during error-bar rendering due to floating-point roundoff; plotting was corrected and the full sweep rerun. Failures and commands are documented. In the severe-omission sensitivity cell, guarded unauthorized acceptance rises from 0% with disclosed gaps to 69.33% when gaps are hidden. The fresh-seed holdout gives guarded-minus-lease differences of -24.65 points unauthorized acceptance and +38.67 points legitimate withholding; this is a different, reduced grid.


<!-- page break -->

## 6. Limits and next experiments

The intervention composes established conservative decision rules. Its safety improvements under disclosed gaps are partly true by construction. Hidden omissions, compromised authorities, malicious verifier bypass, legal exceptions, clock skew, real AI derivation, watermark attacks and deployed network performance are outside the principal sweep. Signatures do not make these assumptions true.

Latency means stable post-revocation nonacceptance, including indeterminate withholding; it is not necessarily explicit revocation knowledge. Independent conflicting denials can make latency zero before revocation matters. Query counts and response bytes are linkability/overhead proxies, not measured privacy loss. Local decision timings exclude cryptography and network latency. Windows 11 has not been executed.

Next: externally freeze a protocol before new data; calibrate incomplete lineage using licensed photographs and composites; distinguish detectable from undetectable omissions; add authority equivocation and clock skew; evaluate batched status retrieval [9]; and study whether users understand uncertainty explanations. No interviews or external approvals are claimed. The investigator must review all scholarly interpretations.

## References

[1] CAWG. Consent Assertion, draft, 12 July 2026. https://cawg.io/consent/1.0-draft%2Binitial-version/

[2] C2PA. Technical Specification 2.3, Dec. 2025. https://spec.c2pa.org/specifications/specifications/2.3/specs/C2PA_Specification.html (2.5 also located; no conformance claim).

[3] W3C. ODRL Information Model 2.2, 2018. https://www.w3.org/TR/odrl-model/

[4] W3C. PROV-DM, 2013. https://www.w3.org/TR/prov-dm/

[5] Pang et al. Zanzibar, USENIX ATC 2019. https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/

[6] Richer. OAuth 2.0 Token Introspection, RFC 7662, 2015. https://www.rfc-editor.org/rfc/rfc7662.html

[7] Lai et al. Efficient and Accurate Image Provenance Analysis, 2025 preprint. https://arxiv.org/abs/2506.23707

[8] Singhi et al. Provenance Detection for AI-Generated Images, 2025 preprint. https://arxiv.org/abs/2503.11195

[9] W3C. Bitstring Status List v1.0, 2025. https://www.w3.org/TR/vc-bitstring-status-list/

All sources accessed 10 November 2026. Additional prior work and assessment limits are in NOVELTY_AUDIT.md.


<!-- page break -->
