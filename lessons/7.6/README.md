# Lesson 7.6: Staying within budget

Companion files for **CCDV-F v1.1 · Domain 5, Skill 3: Cost Diagnosis and Optimization** (with Domain 4 & Domain 2 guardrails).

## Files
- `lesson-notes.md` — exam study notes covering late-2026 Claude 5.5 tier pricing (including the Haiku 5.5 100K-token step-up), worst-case `max_tokens` reservation, stacked prompt caching + Batch API savings, and Claude Managed Agents session billing & guardrails.
- `experiments/budget_guard.py` — runnable live `BudgetGuard` metering `claude-haiku-5-5` usage on `anthropic-version: 2026-10-21`, 10,000 req/day Raw/Cache/Batch/Both projection table, and Managed Agents bounded vs runaway cost comparison.

## Run locally
Requires `ANTHROPIC_API_KEY` in `.env` (or your environment) and Python SDK `2.16.0+`:
```bash
python experiments/budget_guard.py
```
