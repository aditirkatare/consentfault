# Closest-overlap full-text examination, revision v2
Access date: 2026-11-10. This is a targeted technical review, not a systematic review, external peer review, replication of cited results or exhaustive reading of every standard. Full texts were retrieved and methods/security/evaluation passages examined instead of relying on abstracts. Coverage is explicit below. Source byte hashes are in literature_sources.json; third-party full texts are not redistributed.

## Decisive overlaps newly examined
### FT1 - Pöhls, ICICS 2008, pp.279-293
[Verifiable and Revocable Expression of Consent to Processing of Aggregated Personal Data](https://henrich.poehls.com/papers/2008_Poehls_RevocableExpressionOfConsent_ICICS2008.pdf), DOI [10.1007/978-3-540-88625-9_19](https://doi.org/10.1007/978-3-540-88625-9_19).
Coverage: all 15 PDF pages, including sections 3.2-3.3, 4.1-4.4, 5 and conclusion. Signed hash trees support selective omission/aggregation; a status provider, signed timestamped responses, expiry and PKI revocation track changing consent. Section 4.2 limits verifiable aggregation to compatible signed trees; 4.4 explicitly does not prevent nonconsensual processing. This substantially anticipates CONSENTFAULT's broad signed/temporal/derivative architecture. Our small simulator neither reproduces those proofs nor improves their cryptography. A benchmark comparison remains a possible project direction, not established novelty.

### FT2 - Pöhls, ConCert, Sicherheit 2008
[ConCert: Content Revocation Using Certificates](https://henrich.poehls.com/papers/2008_poehls_GI-Sicherheit_Concert-Content-revocation-using-certificates.pdf).
Coverage: all 14 PDF pages; focus sections 2-5 and implementation. Author-signed content certificates and policy-constrained hash trees permit verifiable excerpts. Section 5.3 discusses offline checks versus updated CRL/OCSP status and query privacy; 5.4 acknowledges removal or disregard of certificates. Revocation changes endorsement, not accessibility. Thus reused content, status freshness and inability to control copies were already explicitly connected. CONSENTFAULT must not present that relationship as a new discovery.

### FT3 - Pearson and Casassa Mont, Sticky Policies
[Sticky Policies: An Approach for Privacy Management across Multiple Parties](https://fpf.org/wp-content/uploads/2021/05/Sticky-Policies-An-Approach-for-Privacy-Management-across-Multiple-Parties.pdf), author manuscript (mirror upload date is not asserted as publication date).
Coverage: all 14 PDF pages, architecture, cryptographic alternatives, EnCoRe case study and limits. The registry and workflow components already propagate consent changes across service chains. The discussion identifies decrypted-copy and untrusted-recipient limits. A separate trusted roster is therefore an assumed infrastructure capability, not a novel way to infer hidden lineage.

### FT4 - Park and Sandhu, UCON ABC, TISSEC 2004
[Author-hosted full text](https://www.profsandhu.com/cs6393_s20/UCON-2004.pdf), DOI [10.1145/984334.984339](https://doi.org/10.1145/984334.984339).
Coverage: full text retrieved (47 PDF pages); close-overlap analysis of sections 1-4, ongoing-authorizations around PDF pp.19-21, and section 8. Ongoing decisions, mutable attributes, stopping rights and trusted reference-monitor requirements are established. UCON's technical definition of a derivative object can mean a usage-created log, so it must not be equated uncritically with our media DAG. We implement repeated request checks rather than the complete UCON model. Detailed verification of every core-model example remains outside this review.

### FT5 - Wagner, trusted distributed usage control, dissertation 2024
[KIT full text](https://publikationen.bibliothek.kit.edu/1000175307/155853583), DOI [10.5445/KSP/1000175307](https://doi.org/10.5445/KSP/1000175307).
Coverage: targeted full-text sections 3.2.5-3.2.6 and 3.4.1, PDF pp.87-92 and 109-114; not all 414 pages. It explicitly treats blocked policy revocations and the availability costs of heartbeat-based inhibition. Trusted execution, remote attestation and provenance tracking are integral to its larger framework; our cooperating-verifier simulator provides none of these protections. This is a major architectural overlap, requiring a narrower benchmark claim.

## Closest media and status components
### FT6 - Singhi et al., DinoHash / private provenance, arXiv:2503.11195v1
[Full-text HTML](https://arxiv.org/html/2503.11195v1).
Coverage: sections 2-6, appendix 10 private lookup; mathematical security proofs not independently verified. DINOv2/PCA hashing, transformation evaluation and MP-FHE matching address recovery and private lookup. Their proof-of-concept scaling limits are discussed explicitly. Our average hash is a cheap control and query counts are exposure proxies, so neither robustness nor private lookup can be claimed as our contribution. Their image metrics cannot calibrate our synthetic omission channel without an actual adapter and data.

### FT7 - Lai et al., image lineage, arXiv:2506.23707v1
[Full-text HTML](https://arxiv.org/html/2506.23707v1).
Coverage: problem statement, methods 4.1-4.4, experiments 5.1-5.7 and conclusion. Relationship tracing augments retrieval; local-feature relationship analysis and compression-artifact direction prediction form directed graphs. Vertex/edge overlap against reference graphs is different from permission-decision error. Their maintained database relationships are an information assumption, not evidence of globally complete media ancestry. We neither reimplement nor outperform this pipeline. Its reported recovery accuracy cannot be imported into our loss rates.

### FT8 - Gray and Cheriton, Leases, SOSP 1989
[Full-text PDF](https://www.cs.cmu.edu/afs/cs.cmu.edu/academic/class/15712-s12/www/papers/gray89.pdf).
Coverage: sections 2, 3, 5-7 in the nine-page paper. Classical leases coordinate writers with holders; they provide stronger cache-consistency semantics than our unilateral age cutoff. Calling our policy a bounded snapshot policy is more precise. Its revocation delay is not a novel lease mechanism.

### FT9 - Pang et al., Zanzibar, ATC 2019
[Publisher-author PDF via Google Research](https://storage.googleapis.com/gweb-research2023-media/pubtools/5068.pdf).
Coverage: full text retrieved (14 PDF pages), sections 2.2-2.4 and implementation/evaluation context examined. Causally ordered authorization and snapshot constraints protect known ACL relationships. Our online arm is not Zanzibar, and unknown media ancestors are outside that comparator's state model. No latency/performance comparison against their deployed system is meaningful here. Initial USENIX download failed with HTTP 403; the Google Research mirror succeeded.

### FT10 - Kancherla et al., revocation on the web, arXiv:2411.15414v1
[Full-text HTML](https://arxiv.org/html/2411.15414v1).
Coverage: sections IV, IV-C, VII-VIII and conclusion. The study separates storage, communication and downstream effects of consent changes using browser instrumentation. It reinforces our need to separate learning from nonacceptance. Our synthetic decisions are not measurements of web compliance or a reproduction of their legal analysis. This review does not endorse legal conclusions beyond their study.

## Policy composition and standards: full-text sections, not whole-specification conformance
- [XACML 3.0 OASIS Standard](https://docs.oasis-open.org/xacml/3.0/xacml-3.0-core-spec-os-en.html), glossary and Appendix C.2-C.8: deny-overrides and multiple indeterminate categories are existing policy-combination semantics. Our three-way decision is a restricted experimental convention, not XACML conformance or a newly invented conflict rule.
- [ODRL Information Model 2.2](https://www.w3.org/TR/odrl-model/), policy/rule/constraint/conflict passages: permission expression and policy conflict are separate from enforcing downstream observability. No ODRL parser or full duty model is implemented.
- [CAWG July 2026 consent draft](https://cawg.io/consent/1.0-draft%2Binitial-version/), complete normative assertion text and sections 3, 5-7: live references and authority scoping already exist. Its explicit exclusions do not prove a research gap across all prior work.
- [RFC 7662](https://www.rfc-editor.org/rfc/rfc7662.html), sections 2 and 4-5: cached status answers trade freshness for overhead and may reveal usage. Online introspection is established. No OAuth interoperability or privacy protocol is implemented.

## Revised novelty decision
The original broad mechanism substantially overlaps prior work. No new protocol or established scientific novelty is claimed. The remaining candidate is a carefully specified failure benchmark separating event learning, causal denial and observation incompleteness, under matched schedules and explicit trust regimes. Whether this benchmark itself advances the literature remains unproven; it needs independent specialist review and comparison to existing usage-control testbeds. The revised protocol targets magnitudes and failure profiles rather than structural “withholding reduces acceptance” inequalities.

## Remaining review scope
The original 20-row audit remains a historical search index. Full-text replication of watermark models, the formal C2PA security study, all of Wagner's thesis and every UCON example has not been performed. No exhaustive 2024-2026 survey or independent novelty clearance is claimed. The closest consent/content-revocation and sticky-policy overlaps above have now received substantive full-text examination; this does not convert the project to publication-ready status.
