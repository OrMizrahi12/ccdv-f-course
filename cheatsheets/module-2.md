# Module 2 on one page: Prompt Engineering, Output Handling & Grounding

CCDV-F v1.1 · Prompt and Context Engineering (Domain 6, 15%, ~9 of 60 scored items; 70 total items) · checked against the Claude docs and Exam Guide v1.1 on 2026-12-02

| Lesson | Keep this |
|---|---|
| 2.1 Production prompts | Put long input near the top in its own XML tag, then context (who reads the output and why), explicit success criteria, and clear output constraints. Say what to do and why—avoid aggressive shouted rules. Measure with code checks over multiple runs. |
| 2.2 Where instructions live | Standing operator rules belong in the top-level `system` prompt, once. Per-request tasks and untrusted data belong in `user` or `tool_result` blocks—never concatenated into `system`. Tool-specific rules belong in each tool's description. Mid-session rule changes can use mid-conversation system messages without breaking the earlier cache. |
| 2.3 Examples | Start zero-shot and measure. When format, tone, or boundary decisions drift, add 3–5 diverse examples in `<example>` tags using content distinct from test inputs. Claude mirrors patterns shared across examples, and example tokens are billed on every request. |
| 2.4 Structured output | Asking for JSON in prose is a request; Structured Outputs (`output_config.format`, `messages.parse()`) or `strict: true` tools enforce the schema via constrained decoding. Eliminate ambiguity with required fields, enums, and nullable abstention slots (`string \| null`). Schemas enforce shape, never factual truth or immunity from `max_tokens`/`refusal`. |
| 2.5 Trust but verify | Check `stop_reason` first (`refusal` and `max_tokens` both arrive with HTTP 200). Read blocks by `type`, parse defensively (unwrapping documented free-text fallbacks safely—never `eval()`), and validate cross-field business invariants and source facts in code. Run a bounded repair loop returning exact error reasons, then fail loudly to review. |
| 2.6 Iterating | Measure a baseline on fixed eval inputs, tally failures by kind, inspect the biggest cluster, change ONE variable in a new immutable versioned prompt file, re-measure on the same inputs, and keep or revert. Sanitize/escape delimiter tags inside untrusted user input before placing it in XML tags. |
| 2.7 Grounding and citations | Pass source files in `document` blocks or retrieved chunks in `search_result` blocks with `citations: {"enabled": true}` to get verified `cited_text` and PDF page / plain-text char locations (note: Citations cannot combine with `output_config.format` on the same call—assemble JSON wrappers in code). Instruct explicit `'not found'` abstention when evidence is absent and verify with unanswerable negative eval cases. Choose full-corpus + caching vs retrieval by corpus size (~200k threshold), per-query cost at volume, and freshness cadence. |

## The four traps

| Trap | It sounds like | Why it's wrong |
|---|---|---|
| Say it louder | "Add IMPORTANT: YOU MUST…" "Reply with ONLY JSON." | Shouting adds no criteria and enforces nothing. State the reader and criteria clearly, and enforce shape with Structured Outputs and code checks. |
| Make it bigger | "Upgrade to Opus to fix JSON drift or hallucinations." | A larger tier doesn't know your private documents, schema invariants, or abstention policy. Fix grounding, citations, schema, and code checks first. |
| Force an answer | "Make every extracted field required and non-null." "Never say I don't know." | Forcing values when a document lacks the fact drives hallucination. Allow `null` / `'not found'` abstention and test unanswerable cases. |
| Take its word | "It parsed as JSON, so it's right." "Ask Claude to quote page numbers in plain text." | Valid JSON can hold fabricated figures or impossible values, and unverified quotes can hallucinate page numbers. Use the Citations API, validate invariants in code, and fail loudly after bounded retries. |

Sources: platform.claude.com/docs (Prompt engineering overview, Prompting best practices, Structured outputs, Strict tool use, Citations, Search results, Reduce hallucinations, Handling stop reasons, Refusals, Define success criteria and build evaluations) and the CCDV-F v1.1 Exam Guide (effective December 7, 2026). API details evolve: confirm them in the official docs.
