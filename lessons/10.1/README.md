# Lesson 10.1: Capstone tour: Quiz Forge across all 8 CCDV-F v1.1 domains

- **Course:** Pass the CCDV-F Exam 2026: Claude Certified Developer Course (v1.1 Update)
- **Domain / Skill:** Section 10 · All 8 Official CCDV-F v1.1 Domains & All 24 Official Skills (70 items: 60 scored + 10 unscored, 120 min, pass 720)
- **API Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, active `claude-haiku-5-5` & `claude-sonnet-5-5`

## Included Files

| File | Description |
|---|---|
| `lesson-notes.md` | Complete 8-domain v1.1 blueprint map, weight breakdown, cornerstone file walkthrough (`models.lock.toml`, `evals/calibrate.py`, `quizforge/security/guard.py`), and offline verification checklist |
| `experiments/capstone_blueprint_map.py` | Verifies every mapped Quiz Forge module against all 8 CCDV-F v1.1 domains and 24 official skills (`Total: 100% weight | 24 official skills | Missing paths: 0`) |

## Running the Capstone Verification

From your `quiz-forge` repository root (zero live API cost; runs offline in ~1 second):

```bash
python experiments/capstone_blueprint_map.py

pytest -q tests/test_stream.py tests/test_agent.py tests/test_validate.py \
  tests/test_caching.py tests/test_mcp.py tests/test_evals.py \
  tests/test_plugin.py tests/test_secret_scan.py
```

Expected highlights:
- `capstone_blueprint_map.py` prints all 8 domains in descending exam-weight order and ends with `Total: 100% weight | 24 official skills | Missing paths: 0` on `anthropic-version: 2026-10-21`.
- The 8-domain offline `pytest` command passes `42 passed` in roughly 1 second with zero network calls.
