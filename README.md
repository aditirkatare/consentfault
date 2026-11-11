# CONSENTFAULT - verification revision v2

Existing v0.1 source snapshot corrected in place; no frontend or rebuild. **Exploratory, not publication-ready; novelty not cleared.**

Start with [PROGRESS.md](PROGRESS.md), [verification corrections](docs/REVISION_REPORT.md), [full-text overlap review](docs/FULL_TEXT_REVIEW.md), [matched baselines](docs/BASELINES_V2.md), and [environment/reproduction](docs/REPRODUCIBILITY.md).

Run tests: `python -W error::ResourceWarning -m unittest discover -s tests -v`. Run only diagnostic revision sweep: `python -m consentfault.verification --config experiments/verification_v2.json --out results/new_exploratory_check`. Output writers refuse nonempty directories.

Revised protocol: [CONFIRMATORY_PROTOCOL_V2.md](docs/CONFIRMATORY_PROTOCOL_V2.md). **Frozen awaiting investigator review. Do not collect confirmatory outcomes or rerun main/old holdout.** Source/test/config hashes are in protocol_freeze/v2.json. Local hashes are not external preregistration.

All original result files are unchanged; the full original ZIP is retained under archive/. The original report PDF and historical content below are retained with errata; they are not the corrected manuscript. No GitHub push, Windows test, actual C2PA integration or CI execution has occurred.

---

# CONSENTFAULT
Temporal consent decisions across media derivation chains under partial observability.

A research simulation and real synthetic-image transform pilot. **Exploratory v0.1, provisional novelty.** The implementation is not a C2PA/CAWG implementation, a deepfake prevention tool, legal adjudication, or remote erasure. It studies cooperating verifiers deciding whether to allow a new operation.

## Run on Windows 11 / Python 3.10+
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m unittest discover -s tests -v
python -m consentfault.cli --config experiments/main.json --out results/reproduced
```
Linux/macOS: activate with `source .venv/bin/activate`. Running from the repository root also works without installing the package if dependencies are installed. CLI entry point: `consentfault --config experiments/main.json --out results/reproduced`. No GPU, server, account or model downloads. Windows has not been executed in this environment; 16GB suitability is a workload design target. Dependency versions used are in `results/environment.json`; package lower bounds are not a lockfile.

## Research map
- `docs/NOVELTY_AUDIT.md`: twenty sourced entries, overlaps, evidence limits and narrowed gap.
- `docs/RESEARCH_PLAN.md`: oracle, hypotheses, exploratory protocol and metric denominators.
- `docs/THREAT_MODEL.md`, `docs/LIMITATIONS.md`: assumptions and nonclaims.
- `docs/ALGORITHMS.md`: implementation reasoning and tradeoffs.
- `docs/RESULTS.md`: executed results and interpretation.
- `docs/TECHNICAL_REPORT.md` and `output/pdf/CONSENTFAULT_Technical_Report.pdf`: four-page draft.
- `docs/FACULTY_BRIEF.md`, `docs/AI_GOVERNANCE_BRIEF.md`: separate research briefs.
- `results/main/`: configs, seeds in raw rows, decisions, run outcomes, cluster-bootstrap summaries, paired differences, actual pixel comparisons and plot.

Five policies share paired worlds: static, cached, online, lease and guarded. Guarded combines age-bound state with conservative handling of disclosed lineage gaps. This is a composition of established methods. The candidate contribution is joint-fault evaluation with explicit evidence assumptions; no priority claim is made.

The true DAG is used only by evaluation. Similarity never authorizes use. The pixel benchmark and synthetic missing-link model are separate; severity is not a calibrated predictor of provenance loss. Unobservable copies remain outside control.

## Extend responsibly
Review the protocol before changing parameters; preserve old results. Add purpose/context constraints, realistic licensed media, undetectable omissions, clock skew, merger graphs and batched status retrieval before making deployment claims. Freeze fresh-seed confirmatory experiments externally before execution. The optional API/UI is intentionally deferred because it adds no evidence to the current research question.
