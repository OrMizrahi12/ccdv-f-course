# Lesson 7.10: Module 7 Exam Traps and Recap

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · Domain 4: Eval, Testing, and Debugging (10%, 3.8× weight increase) + Domain 2 (20%) + Domain 5 (12%).

Companion one-page sheet: [module-7-cheatsheet.md](./module-7-cheatsheet.md)

## The Four Module 7 Exam Traps

1. **Trap 1 — "Retry Everything & Misread Stream Stops" (Official Sample 1)**
   - **Distractor sound:** *"Stop consuming SSE events on `content_block_stop`"* or *"Retry every HTTP error including `400`, `413`, and spend-cap `429`."*
   - **Exam fix:** `content_block_stop` closes only ONE content block. Consume all events through `message_stop`, read `stop_reason` and cumulative `usage` from `message_delta`, and treat premature EOF as an interrupted stream recoverable via continuation. Retry only transient `429` (with `retry-after`), `529`, and `5xx` using jittered backoff and a concurrency semaphore; fail fast on `400`, `401`, `413`, corrupt files, and spend-cap `429` without `retry-after`.

2. **Trap 2 — "Uncalibrated or Text-Only Evals"**
   - **Distractor sound:** *"96% raw agreement proves the LLM judge works"* or *"Grade agent replies solely on polite final prose."*
   - **Exam fix:** Class imbalance hides missed violations under raw agreement, and prose-only graders miss `under-acting`. Run deterministic code graders and behavioral checks on tool calls and final state first; calibrate LLM judges against human-labeled golden sets (dev vs held-out) measuring Cohen's kappa and false-pass rate, neutralizing position, verbosity, and self-preference bias with order swapping and anchored rubrics.

3. **Trap 3 — "Blame the Model First" (All 6 Named Failure Modes)**
   - **Distractor sound:** *"Rewrite the prompt when an OTel span shows a red HTTP error or blank input tag."*
   - **Exam fix:** Inspect OTel traces first to separate integration bugs from model output, then cure the exact named failure mode: `hallucination` (grounding/citations/code checks), `refusal` (`stop_reason: refusal` at HTTP 200), `under-acting` (sharper tool descriptions + behavioral evals), `context loss` (pruning/compaction/handoffs), `format drift` (Structured Outputs + defensive parsing), and `inconsistent output` (crisp criteria, boundary examples, multi-run pass-rate gates).

4. **Trap 4 — "Broken Cache Placement" (Official Sample 2)**
   - **Distractor sound:** *"Place one `cache_control` breakpoint after each user's unique question"* or *"Put a timestamp at the top of `system`."*
   - **Exam fix:** Follow exact `tools -> system -> messages` prefix order above minimum token thresholds: Layer 1 on static `tools` + `system`, Layer 2 on the per-tenant handbook, and Layer 3 as a **rolling breakpoint** on the latest completed turn (10% read cost; upgrade to 1-hour TTL when human pauses exceed 5 minutes).

## Next Step
Complete the Module 7 Quiz (`Q7`) and move into Module 8: Security and Safety (Domain 7 — 8%).
