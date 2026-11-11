# Revision v2 status / errata

Revision v2 status: exploratory prototype only. The broad architecture substantially overlaps prior consent/content-revocation and usage-control work. No distinct contribution is established; see FULL_TEXT_REVIEW.md. Revised diagnostic checks are in REVISION_REPORT.md. The historical brief below requires investigator review before external use.

---

# CONSENTFAULT: research brief for faculty discussion
Working title: Temporal Consent Enforcement Across AI Media Derivation Chains Under Partial Observability.

## Research problem
A verifier can obtain perfectly fresh permission records for the wrong or incomplete set of ancestors. Conversely, an intact lineage can lead to unsafe acceptance if its permission state is stale. We study their joint effect in cooperating media workflows, using a full derivation oracle solely for evaluation.

## What exists
An executable Python package implements signed scoped records, grants, revocation, expiry, versioned authority history, derivation graphs and five policies. A controlled paired sweep evaluates static records, periodic caching, online checks, bounded snapshot freshness, and freshness plus disclosed-gap withholding. A separate synthetic-image experiment measures exact and average-hash matching after actual transformations. A hidden-gap counterexample tests the intervention's central assumption. Tests, raw decision traces, configurations and uncertainty estimates are included.

## Candidate contribution and fit
The candidate contribution is experimental methodology and a joint-fault benchmark, not a new consent pointer, signature scheme, fingerprint or lease. Relevant research themes include distributed authorization, privacy-preserving provenance lookup, trustworthy evidence, and usable-security explanations. No faculty affiliation, endorsement or acceptance is implied. Full-text novelty validation remains necessary.

## Research next step
Replace optimistic gap disclosure with controlled detectable/undetectable omissions, calibrate lineage recovery on licensed photographs and composites, compare batched status dissemination, and preregister a fresh-seed confirmatory study. A useful negative result would show that apparently safe policies owe their benefit entirely to withholding under an unrealistic completeness signal.

## Constraints and integrity
No real people or personal media are involved; no GPU or paid service is needed. Windows 11/16GB is the intended local target but has not been verified on that OS. The present results are exploratory. The investigator must review the methodology and scholarly claims before use in an application or manuscript.

See NOVELTY_AUDIT.md for twenty linked prior-work entries, RESEARCH_PLAN.md for metric definitions, and RESULTS.md for actual measurements.
