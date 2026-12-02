# Lesson 10.5 — Exam Strategy: 70-Item Pacing, Official Samples, and Pearson VUE Rules

Companion files for Lesson 10.5 of *Pass the CCDV-F Exam 2026: Claude Certified Developer Course* (updated for Anthropic's **CCDV-F Exam Guide Version 1.1**, effective December 7, 2026, and API `2026-10-21`).

## Files Included
- `lesson-notes.md` — Complete v1.1 exam-day reference: 70-item pacing checkpoints (`Q23`, `Q47`, `Q70`), Section 8 scoring rules, Pearson VUE cancellation/rescheduling & retake policies, distractor elimination keys for all 3 Official v1.1 Sample Questions, and headless `claude -p` study-plan workflow.
- `experiments/exam_pacing_blueprint.py` — Standalone Python script printing the complete CCDV-F v1.1 Exam-Day Dashboard, pacing checkpoints, and elimination keys for Official Samples 1–3.
- `experiments/study_plan_prompt.txt` — Editable 8-domain v1.1 Practice Exam score prompt template for generating a prioritized 7-day `exam-plan.md` ranked by `weight x gap`.

## Quick Start
```bash
# 1. Print the complete v1.1 Exam-Day Dashboard & 3 Official Samples elimination key
python experiments/exam_pacing_blueprint.py

# 2. Edit experiments/study_plan_prompt.txt with your Practice Exam 1 domain scores, then run:
claude -p --model claude-haiku-5-5 "$(cat experiments/study_plan_prompt.txt)" > exam-plan.md
cat exam-plan.md
```
