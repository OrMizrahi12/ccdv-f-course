# Lesson 1.3 Notes: REST, JSON and the Messages API

- **Exam mapping:** CCDV-F v1.1 · Domain 2 — Applications and Integration (20%), Skill 1: Messages API Mechanics
- **Baseline:** `POST https://api.anthropic.com/v1/messages`, `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, TypeScript SDK `@anthropic-ai/sdk` `1.16.0`

## 1. Anatomy of a Messages API request

Every Claude SDK call compiles down to one HTTPS `POST` request to `https://api.anthropic.com/v1/messages`:

### Three HTTP headers
| Header | Value | Purpose |
|---|---|---|
| `content-type` | `application/json` | Declares a UTF-8 JSON request body |
| `authorization` | `Bearer $ANTHROPIC_API_KEY` | Modern SDK default authentication (`x-api-key` remains supported as legacy fallback) |
| `anthropic-version` | `2026-10-21` | Pins the API contract so platform changes never break production silently |

### Four core JSON body fields
1. **`model`** — exact pinned model ID (for example `claude-haiku-5-5`).
2. **`max_tokens`** — hard output token ceiling, **strictly required** on every request.
3. **`system`** — instructions for the model, placed at the **top level** of the JSON object (never inside `messages[]` as `"role": "system"`).
4. **`messages`** — array of turn objects accepting `"user"` and `"assistant"` roles.

## 2. Safe credential loading (never echo secrets)

- In Bash: `set -a; source .env; set +a` exports `ANTHROPIC_API_KEY` into the subshell with zero terminal output.
- In Python: `load_dotenv()` loads `.env` silently before `anthropic.Anthropic()`.
- In Node.js / TypeScript: `npx tsx --env-file=.env generate.ts` injects `.env` directly into Node without touching shell history.

## 3. Reading the response & `request-id`

A successful call returns **`HTTP 200`** with:
- `id`, `type: "message"`, `role: "assistant"`, `model`
- `content`: array of content blocks (e.g. `{"type": "text", "text": "..."}`)
- `stop_reason`: e.g. `"end_turn"`
- `usage`: exact `input_tokens` and `output_tokens`
- Response header `request-id` (`message._request_id` in SDKs) — always log this ID for support and debugging.

## 4. HTTP status codes & retry discipline

| Status | Error type | Cause | Retry? |
|---|---|---|---|
| `400` | `invalid_request_error` | Missing `max_tokens`, invalid field, or `"role": "system"` inside `messages[]` | **No** — fix payload |
| `401` | `authentication_error` | Missing, empty, or invalid Bearer token / API key | **No** — fix credentials |
| `404` | `not_found_error` | Unknown or retired model ID (e.g. `claude-haiku-4-6`) | **No** — fix model ID |
| `429` | `rate_limit_error` | Quota or rate-limit pressure | **Yes** — exponential backoff |
| `5xx` | Server / overloaded error | Transient upstream fault | **Yes** — exponential backoff |

## 5. What official SDKs add over raw `curl`

- Configure `https://api.anthropic.com`, `Authorization: Bearer`, and `anthropic-version: 2026-10-21` automatically.
- Parse JSON into typed objects (`message.content`, `message.usage`, `message._request_id`).
- Raise typed exception classes (`anthropic.NotFoundError`, `BadRequestError`, `AuthenticationError`, `RateLimitError`).
- Enable automatic retries (`max_retries=2` by default) for transient 429/5xx failures.
- In TypeScript (`@anthropic-ai/sdk`), narrow content blocks with `if (block.type === "text")` before reading `block.text` so compile-time type safety holds alongside tool-use or thinking blocks.
