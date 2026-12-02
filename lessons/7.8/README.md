# Lesson 7.8: Failure-mode diagnosis and behavioral evals

Companion files for **CCDV-F v1.1 · Domain 4 (10% — 3.8x v1.0 weight), Skill 1 (Evaluation Design) & Skill 2 (Failure-Mode Diagnosis)**.

## Files
- `lesson-notes.md` — exam study notes covering OpenTelemetry integration-layer isolation, all six official v1.1 named failure modes and root-cause repairs, behavioral tool-call + system-state grading, and LLM-as-judge calibration (dev vs held-out golden split, Cohen's kappa, false-pass rate, and position/verbosity/self-preference bias guards).
- `experiments/failure_mode_triage.py` — runnable 7-incident triage table isolating an upstream `span_in_chars == 0` integration outage first and classifying all six official v1.1 failure modes.
- `experiments/behavioral_eval.py` — side-by-side proof showing a prose-only grader false-passing an `under-acting` refund agent while a behavioral grader catches `MISSING_TOOL:issue_refund, STATE_MISMATCH:paid`.
- `experiments/judge_bias_check.py` — imbalanced held-out golden calibration (`90%` accuracy / `0.00` kappa / `100%` false-pass rubber-stamp judge vs `0.77` kappa / `0.0%` false-pass calibrated judge) plus `(A,B)` vs `(B,A)` position-bias order-swap audit.

## Run locally
No API key is required for these three deterministic evaluation scripts (Python 3.10+):
```bash
python experiments/failure_mode_triage.py
python experiments/behavioral_eval.py
python experiments/judge_bias_check.py
```
