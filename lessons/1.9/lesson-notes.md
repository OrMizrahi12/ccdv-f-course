# Lesson 1.9: Module 1 Exam Traps and Recap

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · Domain 5: Model Selection and Optimization (12%, ~7 of 60 scored items; 70 total items) and Messages API Mechanics (Domain 2, 20%).

Companion one-page sheet: [module-1-cheatsheet.md](./module-1-cheatsheet.md)

## What This Recap Covers
This lesson compresses Lessons 1.1 through 1.8 into four recurring exam distractors and a single decision checklist you can apply under timed conditions.

## The Four Module 1 Exam Traps

1. **Trap 1 — "Just Retry It"**
   - **Distractor sound:** *"Add retries with exponential backoff."*
   - **Rule:** Retries only recover transient failures (`429` rate limits with `retry-after`, `5xx`/`529` server overload, network timeouts). Retrying a `400` bad request, `401`/`403` auth failure, `413` oversized payload, spend-cap `429`, or a truncated `stop_reason: "max_tokens"` response wastes quota and never fixes the root cause.
   - **Fix:** Inspect the HTTP status code and `stop_reason` first. Fix client bugs; trim context or raise `max_tokens` for truncation; reserve jittered backoff for transient server/rate errors.

2. **Trap 2 — "Make It Bigger"**
   - **Distractor sound:** *"Switch to the most capable model"* or *"Increase `max_tokens` to fit more input."*
   - **Rule:** Upgrading tiers blindly increases latency and cost without proving higher task accuracy. `max_tokens` only caps output (including thinking tokens); it never expands the context window, increases rate limits, or keeps a retired snapshot alive.
   - **Fix:** Start with the smallest active tier (`claude-haiku-4-5`, `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`) that passes your golden evals on quality, p95 latency, and cost per completed task. Step up only on eval evidence.

3. **Trap 3 — "Yesterday's API"**
   - **Distractor sound:** *"Set `temperature: 0` for determinism"*, *"Pass `budget_tokens`"*, or *"Pin a retired dated snapshot."*
   - **Rule:** Under `anthropic-version: 2026-10-21` and Python SDK 2.x / TypeScript SDK 1.x, `temperature`, `top_p`, and `top_k` are removed and return `HTTP 400` across models. Legacy `budget_tokens` is rejected on modern Claude 4.7+/5.5 models.
   - **Fix:** Steer outputs with clear prompts, Structured Outputs (`output_config.format`), and `thinking: {"type": "adaptive"}` plus `output_config.effort`. Pin active snapshots (dated IDs pre-4.6; dateless snapshots from 4.6+ onward) and verify with `messages.count_tokens` after any model change (~30% higher token counts on Claude 4.7+/5.5).

4. **Trap 4 — "The Wrong Yardstick"**
   - **Distractor sound:** *"Choose the lowest price per token"* or *"Enable streaming to cut API costs."*
   - **Rule:** Streaming improves perceived time-to-first-token, not token billing. Per-token price ignores retries, repair calls, and failure rates.
   - **Fix:** Measure **cost per completed task**, **pass rate across multiple runs**, and **p95 latency**. Take free cost wins first (prompt caching at 0.1× read, trimming dead input tokens, Message Batches at 50% off for async jobs) before trading off quality with tier or effort dials.

## Quick Decision Sequence Under Exam Pressure
1. Check `anthropic-version: 2026-10-21` compatibility (no sampling knobs, adaptive thinking + effort, current snapshot).
2. Classify the failure: client bug (`4xx`) vs transient (`429`/`5xx`/`529`) vs response condition (`stop_reason` + block `type`).
3. Pick free optimization levers (caching, batching, trimming) before changing model tier or effort.
4. Require multi-run eval evidence (pass rate, p95 latency, cost per completed task) before upgrading models.

## Next Step
Complete the Module 1 Quiz (`Q1`) and move into Module 2: Prompting, Structured Outputs, and Grounding.
