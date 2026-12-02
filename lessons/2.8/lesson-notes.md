# Lesson 2.8: Module 2 Exam Traps and Recap

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · Domain 6: Prompt and Context Engineering (15%, ~9 of 60 scored items; 70 total items).

Companion one-page sheet: [module-2-cheatsheet.md](./module-2-cheatsheet.md)

## The Four Module 2 Exam Traps

1. **Trap 1 — "Say It Louder"**
   - **Distractor sound:** *"Add `IMPORTANT: YOU MUST REPLY WITH ONLY JSON` to the system prompt."*
   - **Exam fix:** Prose is purely advisory. Enforce JSON shape via Structured Outputs (`output_config.format` / `messages.parse()`) or `strict: true` tools, place standing rules once in `system`, escape delimiter tags inside untrusted `user` / `tool_result` inputs, place long documents near the top in XML tags, and add 3–5 diverse `<example>` blocks when boundary decisions drift.

2. **Trap 2 — "Make It Bigger"**
   - **Distractor sound:** *"Upgrade from Sonnet to Opus without fixing missing inputs or changing prompts cleanly."*
   - **Exam fix:** A larger model still cannot read omitted documents or unstated business rules. Isolate **one variable per immutable versioned prompt file** and re-measure on the exact same fixed evaluation suite before deciding to keep, revert, or escalate model tier.

3. **Trap 3 — "Force an Answer" (v1.1 Grounding & Source Citation)**
   - **Distractor sound:** *"Make every field required and non-null, and forbid saying I don't know."*
   - **Exam fix:** Allow nullable schema slots (`string | null`), instruct explicit `'not found'` abstention when evidence is missing, and include dedicated unanswerable negative eval cases in CI. Choose full-corpus context + caching vs retrieval by corpus size (~200k token mark), per-query token cost at scale, and document freshness cadence.

4. **Trap 4 — "Take Its Word"**
   - **Distractor sound:** *"Valid JSON means the answer is accurate"* or *"Combine Citations with `output_config.format` on one call."*
   - **Exam fix:** Enable `citations: {"enabled": true}` on `document` or `search_result` blocks for platform-verified `cited_text` and exact PDF page / char locations — and assemble your outer JSON wrapper in code (Citations cannot combine with `output_config.format` in a single request). Always inspect `stop_reason` first (`refusal` and `max_tokens` arrive as HTTP 200), read blocks by `type`, check business invariants in code, run a bounded repair loop returning exact error reasons, and fail loudly to human review.

## Next Step
Complete the Module 2 Quiz (`Q2`) and move into Module 3: Tool Use and Function Calling.
