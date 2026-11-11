# Verification corrections: revision v2
Status: exploratory research prototype; not publication-ready. The attached independent report was read completely and retained at docs/verification/INDEPENDENT_VERIFICATION_ORIGINAL.txt.

## Corrected endpoints
The former `enforcement_latency` / `latency_censored` fields were ambiguous and are removed from newly produced legacy-run records. Existing CSVs remain unchanged and must be interpreted as historical stable-through-horizon nonacceptance, not revocation learning.

|New endpoint|Event / meaning|Never observed|
|---|---|---|
|revocation_receipt_latency|First retrieval of the specified revocation|Null latency, censored=1|
|revocation_validation_latency|First signature/pinned-authority/exact-scope validation of it|Null latency, censored=1|
|revocation_caused_denial_latency|First explicit deny that changes under restoring the previous full grant record|Null latency, censored=1|
|first_nonacceptance_latency|First deny or indeterminate after revocation, any cause|Null latency, censored=1|
|stable_nonacceptance_latency|First point after final accept through observation horizon, any cause|Null if acceptance persists to last tick|
|post_revocation_nonacceptance_count/rate|All post-revocation decisions that are not accept|Descriptive count/rate|

Every row includes followup_seconds. Revocation-supported denial counts remain separate from strict but-for denial. If another denial or expiry independently causes deny, the strict causal endpoint is not observed even if revocation was learned. Counterfactual replacement restores the original grant's expiry too. Receipt and validation occur in the same honest retrieval tick; no validation processing delay is simulated. Test-only invalid/tampered responses demonstrate that receipt need not imply validation. Censoring here records finite observation, not a claim of statistically independent censoring.

Regression: v0.1 static on a complete chain never learns the root revocation, so validation and revocation-caused denial are censored even though stable nonacceptance begins 40 seconds later because of expiry. No original outcomes were recalculated or overwritten.

## Lineage and fair comparison
Observed graph, actual graph and publisher completeness claim are separate. The added model includes chain, two-root merge and shared-root diamond. Observation modes: complete, exposed partial ancestry, false completeness claim over partial ancestry, fully hidden root omission, false incomplete claim over hidden ancestry, and missing composite branch. Cycles, absent leaf and false-negative claim over full ancestry are tested. Structural checks ignore the claim and detect only exposed faults; a closed false graph remains a demonstrated failure.

All six cached-schedule policies fetch identical signed records at identical times, use the same keys, TTL and network worlds, and spend identical query/response-byte budgets. Their only changes are decision rules and an explicitly marked roster-information arm. `signal_guard` is a deliberately vulnerable negative comparator. `withhold_all` demonstrates why zero unauthorized accepts is insufficient. `registered_guard` has a separately assumed accurate preattack roster; it is an extra-information reference, not a deployable completeness detector or a fair same-information superiority claim. Static/online are cost references, not matched-budget winners.

The simulator's world builder knows all nodes to establish the oracle and registered fixture. Only the registered arm uses that fixture in its decision. Other arms query the leaf-reachable observed nodes and never the actual required set. The fixture is not itself an implemented signed registration protocol. Compromised/incomplete registration remains an unresolved trust assumption.

## Actual verification
54 unittest tests pass, including unit, security-boundary and small integration tests; no ResourceWarnings occurred with the warning category promoted to error. The suite contains the original 26 tests plus 28 new tests. The original two unclosed CSV handles and CLI config handle now use context managers.

Small exploratory sweep: 136 valid condition cells x 3 seeds (200..202) x 8 policies = 3,264 policy-runs, 78,336 decisions. No pixel experiment is invoked. Independent CSV consistency checks covered every row and 408 matched worlds, with 94,656 assertion checks and zero mismatches.

Selected descriptive means below use conflict=false only and equal weighting across the selected topology/outage/cache cells. They are diagnostic outcomes, not confirmation, calibrated real-world estimates, or statistical significance claims.

|Mode|Lease unauthorized / legitimate withheld|Signal guard|Structural guard|Registered guard|
|---|---|---|---|---|
|Complete|6.25% / 16.67%|6.25% / 16.67%|6.25% / 16.67%|6.25% / 16.67%|
|Partial, exposed root gap|45.83% / 16.67%|0% / 100%|0% / 100%|0% / 100%|
|Partial, false complete claim|45.83% / 16.67%|45.83% / 16.67%|0% / 100%|0% / 100%|
|Hidden root omission|45.83% / 16.67%|45.83% / 16.67%|45.83% / 16.67%|0% / 100%|
|Missing composite branch|6.25% / 16.67%|6.25% / 16.67%|6.25% / 16.67%|0% / 100%|

Under hidden omissions all 36 conflict-free structural-guard runs never validate the root revocation, despite eventual nonacceptance from expiry. Under complete evidence all 36 validate it. Full per-cell summaries and event fields are retained; aggregate means do not replace endpoint-specific censoring or trust-condition analysis. All-conflict rows have undefined legitimate-use rate, not an artificial zero.

## Literature and limits
FULL_TEXT_REVIEW.md documents substantive close-overlap examination, newly identified consent/content-revocation and sticky-policy work, section scopes and access limitations. The broad mechanism is not new. The possible benchmark contribution is still unestablished and requires specialist review; neither a complete systematic survey nor publication readiness is claimed.

No empirical calibration links pixel transforms to provenance loss. The revision runner uses explicit fault modes without severity or fingerprints. Original synthetic-image data remain a separate pilot. Privacy remains a query-exposure proxy. Windows, standards interoperability, authentic identity/rights assignment, remote deletion, malicious verifier control and production replay resistance remain unverified or unimplemented.

## Confirmation is blocked pending review
CONFIRMATORY_PROTOCOL_V2.md and its design config are frozen in protocol_freeze/v2.json together with package and test hashes. No revised confirmatory outcomes were collected; no full main sweep or historical holdout was rerun. Freeze means local hashes only, not external preregistration. Review and explicit authorization must precede any future confirmatory execution.
