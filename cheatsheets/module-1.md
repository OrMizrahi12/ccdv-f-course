# Module 1 on one page: Model & Technical Foundations

CCDV-F v1.1 · Model Selection and Optimization (Domain 5, 12%, ~7 of 60 scored items; 70 total items) and Messages API Mechanics (in Domain 2, 20%) · checked against the Claude docs and Exam Guide v1.1 on 2026-12-02

| Lesson | Keep this |
|---|---|
| 1.1 Tokens | Claude writes one token at a time. Input, output, and thinking share one context window. Count before you send (`messages.count_tokens`), and recount whenever the model changes: Claude 4.7 and later (including Haiku 5.5, Sonnet 5.5, Opus 5.5) count the same text as roughly 30% more tokens. |
| 1.2 Sampling | The same request can return different text. Test with several runs and a pass rate, never one golden string. Under `anthropic-version: 2026-10-21` and Python SDK 2.x, `temperature`, `top_p`, and `top_k` are removed and return HTTP 400 across models: steer outputs with prompts, Structured Outputs (`output_config.format`), and `output_config.effort`. |
| 1.3 The request | `POST /v1/messages` with your key (`x-api-key`, or `Authorization: Bearer`), `anthropic-version: 2026-10-21`, `content-type: application/json`, and a JSON body: `model`, `max_tokens`, `system` (top level), `messages`. Python SDK 2.x / TypeScript SDK 1.x add headers, typed errors, timeouts, and retries. A 4xx is your request: fix it. Transient 429 and 5xx/529 pass: retry with jittered backoff. |
| 1.4 The response | Read content blocks by `type` (never hardcode `content[0].text` when thinking is on), `stop_reason`, `usage`, and the `request-id` header. Check `stop_reason` before trusting text: `max_tokens` is truncated, `tool_use` expects a `tool_result`, `refusal` returns HTTP 200. The API is stateless: resend the full conversation history. |
| 1.5 Streaming and async | SSE lifecycle: `message_start` → block start / deltas / `content_block_stop` → `message_delta` (`stop_reason`, cumulative `usage`) → `message_stop` (terminal event), plus `ping` keep-alives to ignore. On a broken stream before `message_stop`: keep partial text and continue via a user turn on Claude 4.6+/5.5. Many concurrent calls: async client plus an `asyncio.Semaphore`. |
| 1.6 Choosing a model | Evaluate active Claude tiers (`claude-haiku-4-5`, `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`) on your own golden evals across quality, p95 latency, and cost per completed task; start with the smallest tier that passes and step up on evidence. Pin exact snapshots (dated IDs pre-4.6; dateless IDs are pinned snapshots from 4.6+). Monitor deprecations and plan model releases with regression evals and canary rollouts. |
| 1.7 Reasoning | Model tier and reasoning effort are two separate dials. On modern Claude models: `thinking: {"type": "adaptive"}` plus `output_config.effort`; `max_tokens` is the hard ceiling. Thinking tokens are billed as output and count toward `max_tokens`, whether displayed or `"omitted"`. Legacy `budget_tokens` is rejected on Claude 4.7+/5.5. |
| 1.8 Money | Cost = input × in-price + output × out-price (+ cache writes 1.25× for 5-min TTL or 2× for 1-hour TTL, cache reads 0.1×). Count first, log every call, and compare models on cost per completed task (retries and repairs included). Free wins: prompt caching, trimming dead tokens, Message Batches (50% off async work). Tradeoffs require evals: tier, effort, output length. |

## The four traps

| Trap | It sounds like | Why it's wrong |
|---|---|---|
| Retry it | "Add retries with backoff." | Retries fix transient errors (429 with `retry-after`, 5xx/529, timeouts), never a 400, 401, 413, spend-cap 429, or a reply truncated at `max_tokens`. |
| Make it bigger | "Use the most capable model." "Raise `max_tokens` to fix input limits." | Bigger costs more and slows latency without proving better quality; `max_tokens` caps output, never input size, rate limits, or retirement dates. |
| Yesterday's API | "Set temperature to 0." "Pass `budget_tokens`." "Pin a retired snapshot." | Under `anthropic-version: 2026-10-21`, sampling knobs return HTTP 400 across models and modern models use adaptive thinking + effort. |
| The wrong yardstick | "Pick the lowest price per token." "Stream it to save money." | Streaming improves perceived latency, not token price. Measure cost per completed task, pass rate across runs, and p95 latency. |

Sources: platform.claude.com/docs (Errors, Context windows, Streaming messages, Choosing the right model, Models API, Model deprecations, Building with thinking, Effort, Pricing, Prompt caching, Token counting, Batch processing, Optimizing for cost and intelligence) and the CCDV-F v1.1 Exam Guide (effective December 7, 2026). API details evolve: confirm them in the official docs.
