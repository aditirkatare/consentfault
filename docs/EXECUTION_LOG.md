# Execution log
Environment: Linux / Python 3.12.14; package versions in results/environment.json. Commands run from repository root on 2026-11-10.

1. Dependency import checks: cryptography, Pillow, NumPy, matplotlib and reportlab available. pytest unavailable; used Python unittest without adding a testing dependency.
2. `python -m unittest discover -s tests -v`: initial 24 tests passed. Added hidden-gap and pipeline regression tests: 26 passed (final log in results/tests.txt).
3. `python -m consentfault.cli --config experiments/main.json --out results/main`: initial run produced data, then failed plotting with negative yerr due floating-point roundoff. Corrected plotting to clamp only display error-bar distances to zero; statistical interval values remain unmodified. Full command rerun succeeded.
4. `python -m experiments.hidden_gap`: 300 policy-runs in sensitivity/hidden_gap.csv. Same worlds with and without disclosed gaps.
5. Internal prospective holdout protocol and package/config SHA-256 recorded in results/precommitment.json before executing `python -m consentfault.cli --config experiments/confirmatory.json --out results/confirmatory`. Successful holdout: 600 policy-runs / 48,000 decisions. This is not a public preregistration.
6. `python -m tools.analyze`: per-cell and pixel summaries plus hidden-gap descriptive statistics. `python tools/report.py`: report build initially raced the ongoing main plot write and failed loading its PNG; retried after sweep completion successfully. Four-page A4 PDF rendered with pdftoppm and visually checked.

No API service, React app, GPU model, Windows execution, human study, actual C2PA/CAWG integration, external registration or external approvals performed. No claim that this closes the novelty audit: full-text literature review and realistic media calibration remain blockers to publication-level claims.
