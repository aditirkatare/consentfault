# Revision v2 status / errata

Historical v0.1 results below are preserved. enforcement_latency measures stable total nonacceptance, NOT revocation receipt/validation. Use REVISION_REPORT.md and results/revision_v2 for corrected diagnostic outcomes. No revised confirmatory outcomes have been collected.

---

# Executed results

Exploratory main sweep, 2026-11-10. 108 conditions x 30 paired seeds x 5 policies = 16,200 policy-runs, 1,296,000 decisions. All values below derive from retained CSV files.

|Policy|Unauthorized acceptance (95% interval)|Legitimate withholding (95% interval)|
|---|---|---|
|static|60.67% [55.33, 65.33]|0.00% [0.00, 0.00]|
|cached|40.95% [36.90, 45.60]|0.00% [0.00, 0.00]|
|online|12.13% [9.10, 14.93]|6.67% [6.67, 6.67]|
|lease|10.21% [7.96, 12.45]|31.11% [31.11, 31.11]|
|guarded|0.83% [0.69, 0.98]|57.65% [51.90, 63.51]|

Intervals: 1000 percentile bootstrap draws of thirty seed clusters. Equal weighting across conditions, conditional denominators specified in RESEARCH_PLAN.md. Indeterminate is distinct from deny; known legitimate rejection is zero throughout this chosen workload. That zero is a property of the synthetic setup, not demonstrated general usability.

## Interpretation
Guarded minus lease: unauthorized acceptance -9.37 percentage points (95% interval -11.72 to -6.76), legitimate withholding +26.53 points (20.92 to 32.03). A withholding rule trades availability for safety, and the direction is partly structural. Unexpired snapshots still allow some revoked use. Online checks alone cannot repair missing ancestor references.

## Silent-omission counterexample
With outage=0, cache=1, severity=1, depth=3, no conflict: online and lease have 69.33% macro unauthorized acceptance over thirty seeds. Guarded has 0% when gaps are disclosed and 69.33% when they are hidden. Its legitimate withholding is 86.67% with disclosed gaps and 0% with hidden gaps. This explicitly refutes an unconditional claim that this intervention enforces consent on unobservable ancestry.

## Internally precommitted fresh-seed holdout
Four fixed conditions, fresh seeds 1000..1029, 600 policy-runs and 48,000 decisions. Guarded minus lease unauthorized acceptance -24.65 percentage points (95% -25.50 to -22.95); legitimate withholding +38.67 points (36.00 to 40.00). This reduced grid differs from the main grid; magnitudes are not directly comparable. Protocol/config/package hashes match the frozen record. This is an internal post-pilot precommitment, not public preregistration or independent replication.

## Actual pixel transformations
900 labeled comparisons, 50 procedural images, three severities x three depths, positive/negative pairs. Pixel SHA-256 exact-match recall is zero after JPEG encoding even at nominal severity zero (JPEG quality 95). Severity zero is thus a mild-transcode control, not an identity/no-operation control. Average-hash recall is 100% there, 2% for medium severity at depth one, and zero for the other medium/severe chains. Observed false-positive rate is zero in all 50-negative cells, too small and artificial a sample for a useful assurance claim. These are weak-baseline results on synthetic shapes; no photograph or learned-fingerprint claim follows.

## Latency, coverage, privacy and overhead
Raw runs include stable nonacceptance latency and censoring flags; results/main/cells.csv stratifies these by condition. Horizon and expiry cap this benchmark; timing is not arbitrary-duration enforcement. Latency zero can reflect an already-present independent denial. Average observed lineage coverage is 80.42% in this configured workload. Authority queries, signed-response byte counts and linkable query events are retained per run. The privacy metric is a count of asset-scoped query exposure, not inference accuracy or information leakage in bits. Decision timings are machine-specific and exclude verification/network costs.

## Reproduction integrity
The initial sweep failed only while rendering error bars; after correcting numerical display rounding, a complete rerun succeeded. The package has 26 passing tests including a full small pipeline run. Linux execution only. See EXECUTION_LOG.md, environment.json, precommitment.json and the raw result manifests.