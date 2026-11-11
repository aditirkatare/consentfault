# Prospective internal holdout protocol v1
Frozen 2026-11-10 after pilot summary inspection. This is an internal precommitment, not public preregistration, independent replication, or untouched model development. No researcher blinding.

Use experiments/confirmatory.json: fresh seeds 1000..1029; outage {0,20}; refresh 10; severity {0,1}; depth 3; no independent conflicting denial; 80 seconds, revocation 30, TTL 8. This reduced grid tests whether the observed tradeoff holds on new random draws in the same simulator.

Primary contrasts: guarded minus lease unauthorized rate and legitimate withheld rate, averaged equally over four conditions per seed, 95% paired seed-cluster percentile bootstrap, 1000 draws. Directional expectations: unauthorized difference <=0 and legitimate-withholding difference >=0. No p-values or generalization claim. These inequalities are structural properties of withholding, so holdout replication checks execution and magnitudes rather than a surprising theory. Also report online error under missing references.

No post-freeze exclusions, threshold changes, seed selection or endpoint changes. Preserve failed attempts in execution log. The command below writes a SHA-256 precommitment to protocol, configuration and package source before execution. Any later source edit invalidates correspondence and requires disclosure. Commit timestamps here are local logs, not trusted external registration.

Run: `python -m consentfault.cli --config experiments/confirmatory.json --out results/confirmatory`. Retain all rows. The optional media pilot executes again but is outside this holdout analysis.
