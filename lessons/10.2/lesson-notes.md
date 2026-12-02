# Lesson 10.2: Review Sprint 1 — Applications & Integration (20%) + Model Selection (12%)

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · **32% of scored exam (~19 of 60 scored items; 70 total items).**

## Domain 2: Applications and Integration (20% · 4 Skills)
- **D2.1 Messages API Mechanics:** Stateless `POST /v1/messages` (resend full history), standing instructions in `system`, read content blocks by `type`, always inspect `stop_reason` (`refusal` and `max_tokens` arrive as HTTP 200). Under `anthropic-version: 2026-10-21` & Python SDK `2.x`, `temperature`/`top_p`/`top_k` return `400`; steer with prompts, `output_config.format`, and `output_config.effort`.
- **D2.2 Application Boundary & Surface Behavior:** All five Claude Code surfaces (CLI, Desktop, IDE, Web, Mobile) load repo `CLAUDE.md`, `.claude/rules/`, and `.claude/settings.json`; Agent SDK starts minimal (`setting_sources=["project"]` opt-in); Messages API is strictly stateless.
- **D2.3 Configuration & SDLC Integration:** Characterization tests, small PRs, protected `main`, pinned versions, one platform factory failing fast on unsupported cloud features.
- **D2.4 Integration Resilience (Official Sample 1):** Consume SSE streams through `message_stop` (never exit early on `content_block_stop`), read `stop_reason` and cumulative `usage` from `message_delta`, validate MIME/size before Files API upload, retry only transient `429` (with `retry-after`), `529`, `5xx`, and timeouts with jittered backoff and a semaphore.

## Domain 5: Model Selection and Optimization (12% · 3 Skills)
- **D5.1 Generation Mechanics:** Model tier and reasoning effort are separate dials; thinking tokens bill as output and count against `max_tokens`; use adaptive thinking + `output_config.effort` (legacy `budget_tokens` rejected on modern models).
- **D5.2 Model Tier Selection & Release Planning:** Start with the smallest active tier (`claude-haiku-4-5`, `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`) clearing golden evals; pin exact snapshots (never aliases or retired IDs like `claude-sonnet-4-5`), recount tokens (`messages.count_tokens`) for the ~30% tokenizer shift on 4.7+/5.5, gate on held-out evals, deploy via canary with fast rollback.
- **D5.3 Cost Diagnosis & Optimization (Official Sample 2):** Stack layered + rolling `cache_control` breakpoints (`tools -> system -> tenant docs -> latest turn` at 10% read cost; 1-hour TTL when pauses > 5 min), combine with 50%-off Message Batches (`custom_id`), and enforce per-feature budgets with atomic pre-request worst-case reservations.

## Next Step
Continue directly to **Lesson 10.3: Review Sprint 2** covering Domains 1, 6, and 8 (42% of the exam).
