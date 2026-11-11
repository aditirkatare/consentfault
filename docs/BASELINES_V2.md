# Baseline matching and interpretation
Eight policies use the same world and seed, true grants, observed nodes, conflict, expiry and partition schedule. Except static and online, every arm performs the same refresh operations regardless of decision; per-world query counts and response sizes are checked for exact equality.

|Arm|Snapshot rule|Additional evidence|Comparison role|
|---|---|---|---|
|static|Never refresh|Observed graph|Historical weak cost reference|
|online|Every connected tick; unknown while offline|Observed graph|Higher-query cost reference|
|cached|Configured refresh interval|Observed graph|Stale cache baseline|
|lease|Same refresh, age < TTL|Observed graph|Bounded snapshot baseline|
|signal_guard|Same as lease|Untrusted completeness claim|Negative trust-assumption comparator|
|structural_guard|Same as lease|Visible graph structure|Same-information intervention|
|registered_guard|Same as structural|Independently supplied accurate ingestion roster|Extra-information reference|
|withhold_all|Same retrieval schedule|None; never accepts|Availability-floor comparator|

Known denial and expiry dominate uncertainty in all arms; `withhold_all` may return explicit deny but never accept. No comparison equates this all-required-grants convention with XACML or lawful rights adjudication. Structural closure is a necessary check for represented dependencies, not proof of complete true ancestry. An honestly signed but false completeness declaration would have the same epistemic limitation.

No parameter search or significance testing used these diagnostic outcomes. Apparent benefit of a withholding rule is structural; any research contribution must rely on explanatory magnitudes, failure classes, evidence assumptions and independent evaluation, not that tautology. The frozen protocol separates conflict-free availability denominators and competing-denial stress cases.
