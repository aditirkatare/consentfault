# Environment and reproducibility, revision v2
Verified here: Linux x86_64, Python 3.12.14. Exact Python/platform/direct dependency versions are in results/revision_v2/environment.json; all installed packages in environment-freeze.txt. requirements-revision.txt pins the scientific and PDF direct dependencies used. These are installed-version snapshots, not a dependency-resolved, wheel-hash-locked portable environment. No clean reinstallation or cross-platform wheel validation occurred. The earlier requirements-reproduce.txt remains a historical v0.1 snapshot.

## Windows 11 target (not yet executed)
From the extracted CONSENTFAULT directory:
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-revision.txt
python -m pip install --no-deps -e .
python -W error::ResourceWarning -m unittest discover -s tests -v
python -m consentfault.verification --config experiments/verification_v2.json --out results/my_exploratory_check
```
Linux: `python3.12 -m venv .venv`, then `source .venv/bin/activate`, followed by the same Python commands. Core package declares Python >=3.10 with dependency lower bounds; the pinned revision environment targets 3.12 and some pinned dependencies do not support every declared lower Python version. Unpinned installations are convenience installs, not exact reproduction claims.

The added CI workflow schedules Linux/Python 3.11 and 3.12 plus Windows/Python 3.12 tests. It has not run on GitHub; no Windows verification is claimed. Tests include small local integration experiments only. CI does not run the main sweep or confirmation. No GPU/network is required after dependency installation.

## Reproduce only the correction verification
`python -m consentfault.verification --config experiments/verification_v2.json --out results/new_exploratory_check` runs 3,264 policy-runs / 78,336 decisions. It does not evaluate pixels or use old confirmatory seeds. New output directories are required: both experiment writers refuse to overwrite nonempty directories. `verification.py` rejects confirmatory study types and reserves seeds >=10000. The original runner remains for historical reproducibility and is NOT authorization to rerun main or old holdout data now.

The revised trace and run endpoints are deterministic for identical seeds/config; ephemeral signing keys are generated per world and not saved. No wall-clock performance claim follows from the new verification sweep. Receipt and validation are distinct event fields but occur in the same simulated tick under honest responses. A regression simulates receipt without successful validation.

## Preservation and distribution
All 30 original results files were SHA-256 compared to the restored ZIP; see preservation.json for the authoritative count. The complete original ZIP and its file hashes are retained under archive/. The latest package intentionally includes original raw traces so it is a downloadable research snapshot; a future GitHub release should host large traces as release assets with checksums, keeping a small tracked source tree. No git repository, GitHub push or CI run is created by this correction task.

No open-source license has been selected on the author's behalf. Public redistribution/license choice remains an author decision. Retrieved third-party papers are not included; only citation notes, source URLs and hashes are distributed. The historical PDF renderer requires ReportLab and a Linux font path; core experiments do not require regenerating that PDF.
