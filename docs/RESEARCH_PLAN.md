# Revision v2 status / errata

The revised authoritative design is CONFIRMATORY_PROTOCOL_V2.md (frozen, awaiting review). The text below describes the exploratory v0.1 design and its old ambiguous latency endpoint; use REVISION_REPORT.md for corrected definitions.

---

# CONSENTFAULT research plan v0.1
Date: 2026-11-10. Internal protocol, NOT an external or time-stamped preregistration. The pilot implementation and tests existed before this document; the first sweep was launched before this text was frozen. All current results are exploratory. A confirmatory evaluation must commit a revised protocol and hash before using untouched seeds/media.

## Question and construct separation
Can a conservative decision rule combining bounded snapshot freshness and disclosed lineage gaps improve the safety/availability tradeoff over freshness alone?
Consent is a scoped declaration from a configured authority; provenance describes derivation; asset identity is a byte/pixel digest; similarity is an approximate retrieval cue; enforcement is a cooperating verifier withholding an operation. None implies any other. The experiment is not a legal decision procedure.

## Ground truth
The complete simulator DAG is the oracle. Every ancestor, including the requested node, requires an asset-domain publish grant, plus an independent subject-domain publish grant on the leaf. All grants must be active at decision time. Latest version within each authority/domain/purpose/asset wins. All required authorities must agree; a denial dominates. This intersection policy is an experimental convention, not a rule of copyright. No global ordering across authorities is used. Grants start at t=0, root revocation t=30, all original grants expire t=70, horizon [0,80). Same-time updates follow insertion order. Regrant and alternative purposes are supported and tested, but not swept.

## Policies
- static: initial signed records, expiry enforced, no refresh.
- cached: periodic refresh when connected; stale state remains usable through partition.
- online: refresh every connected decision; withhold when disconnected.
- lease: cached policy with snapshot age bound of 8 seconds.
- guarded (intervention): lease plus withhold acceptance if a lineage gap is disclosed.
Known denial/expiry is returned as deny before uncertainty checks. Unknown is a distinct indeterminate outcome. These are simplified policy baselines, not reproductions of OAuth, Zanzibar, or C2PA.

## Hypotheses, fixed before interpretation but not externally preregistered
H1: guarded lowers unauthorized acceptance relative to lease for detectable missing lineage, while increasing legitimate withholding. H2: online checking does not eliminate hidden-ancestor authorization errors. H3: shorter cache intervals reduce staleness exposure where lineage is complete, at a cost of more linkable authority queries. H4: pixel digest matching fails under ordinary encodings and average-hash recovery has nonzero error. H1 largely follows by construction; empirical results characterize magnitude under this workload, not proof of discovery.

## Sweep and analysis
108 conditions: outage durations {0,20,45}, refresh intervals {1,10,30}, severity {0,.5,1}, independent-subject denial probabilities {0,.5}, chain depths {1,3}. Thirty paired seeds 0..29 per cell; five policies per world. One decision per second. Outages start at t=27 and are contiguous, shared across policies. No loss/delay outside these windows. Link deletion probability per edge = .6*severity. This is an assumed channel, NOT measured image robustness. A disclosed gap removes the root reference. Every remaining visible node has a local grant. The guarded verifier receives the gap flag, never the oracle ancestor set. This optimistic detectable-gap model requires a hidden-gap sensitivity experiment before deployment claims.

Primary: unauthorized acceptance conditional on disallowed oracle state. Legitimate rejection counts deny only; legitimate withholding counts deny plus indeterminate conditional on allowed oracle state. Also indeterminate/all decisions; lineage coverage = observed required nodes / oracle required nodes; stable nonacceptance latency = one second after final post-revocation accept, right censored if acceptance persists to horizon. This includes withholding, not necessarily explicit revocation knowledge. Conflict runs may already deny at revocation; latency then zero, not a new detection event. Analyze latency separately by conflict status. Query events and signed-response bytes proxy overhead and linkability; no information-theoretic privacy claim. Decision nanoseconds measure local decision computation only, excluding signing, networking and verification.

Macro averages equally weight conditions; rates reduced within run first. 95% percentile bootstrap resamples thirty seed clusters (1000 draws, bootstrap seed 20261110), preserving dependence across conditions and pairing. Intervals describe simulator seed variability, not population validity. Paired intervention-minus-baseline differences reported; no significance testing or multiplicity claims. Zero measured events is not impossibility. Per-cell analysis is required before choosing operating parameters.

## Separate pixel experiment
50 original procedural 96x96 RGB images, three severities, chain depths 1..3, paired unrelated controls: 900 labeled comparisons. Crop, resize and JPEG operations actually run. 64-bit average hash threshold <=8 fixed in advance of reading results but not externally preregistered. No threshold fitting, learned fingerprinting, human photos, deepfake generators or inference of rights from similarity. Synthetic image statistics are not representative of photographs.

## Reproduction / exclusions
Run `python -m unittest discover -s tests -v`, then `python -m consentfault.cli --config experiments/main.json --out results/main`. No exclusions or retries conditioned on results. Failed runs must be reported. Timing may vary; decision fields must reproduce. Dependencies and environment recorded separately. Windows instructions in README; Windows execution has not been tested. A 16GB memory budget is a design target, not a measured Windows benchmark.

## Confirmatory extension
Freeze an immutable protocol before fresh seeds 1000..1099; introduce undetectable omissions, skew, malicious replay, mergers, calibrated retrieval errors and realistic licensed photos; evaluate the same policy with/without gap detection at matched coverage. Seek usable-security review of explanations, with ethics approval if human participants are later recruited. No human study has occurred.
