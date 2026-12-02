# Lesson 7.7 Notes: Integration resilience: streaming defects and Files API failures

- **Exam mapping:** CCDV-F v1.1 · Domain 2 — Applications and Integration (20%), Skill 4: Integration Resilience (including **Official Sample Question 1**); Domain 4 (10%)
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, `claude-haiku-5-5`

## 1. The 6-event Messages API SSE streaming lifecycle

Every streamed Messages API turn emits events in a strict lifecycle:
1. `message_start` — opens the message and reports initial input usage.
2. `content_block_start` — opens a content block (`text`, `thinking`, or `tool_use`).
3. `content_block_delta` — streams incremental chunks (`text_delta`, `input_json_delta`, `thinking_delta`).
4. `content_block_stop` — closes **one** content block only (steps 2–4 repeat for every block in the response).
5. **`message_delta`** — carries `ev.delta.stop_reason` (`end_turn`, `max_tokens`, `tool_use`, `stop_sequence`, `refusal`) and cumulative `ev.usage.output_tokens`.
6. **`message_stop`** — the **only true terminal event** for the stream.

### Why exiting on `content_block_stop` fails in two ways (Official Sample Question 1)
- **Hidden `max_tokens` truncation:** exiting on `content_block_stop` skips `message_delta`, so the app never sees `stop_reason == "max_tokens"` and displays a cut-off half-sentence as `"assumed_complete"`.
- **Dropped multi-block outputs:** when Claude emits block 0 as text and block 1 as `tool_use` (or block 0 as `thinking` and block 1 as `text`), breaking on the first `content_block_stop` silently drops every subsequent block (`tools_captured=[]`).

### Official Sample Question 1 option breakdown
- **Option B (Correct):** treat `message_stop` as the terminal event and read `stop_reason` from `message_delta`.
- **Option A (Wrong):** raising `max_tokens` only delays/hides truncation without detecting it.
- **Option C (Wrong):** abandoning streaming hurts user experience without fixing `stop_reason` inspection.
- **Option D (Wrong):** retrying a short reply treats a deterministic output limit like a transient network blip.

## 2. Error-class retry and fallback policy

Never wrap `client.messages.create()` in a generic `except Exception:` retry loop. Route every HTTP status code into one of three buckets:

| Bucket | Status Codes | Policy | Why |
|---|---|---|---|
| **1. Permanent client / auth / schema** | `400`, `401`, `403`, `404` | **Fail fast** (`retry=False`) | Identical invalid payload or revoked key fails identically every time; retrying wastes quota and adds latency |
| **2. Oversized payload** | `413 request_too_large` | **Chunk / prune / offload first** (`retry=False`) | Serialized request deterministically exceeds payload limits; backoff + jitter fails every time until payload shrinks |
| **3. Transient availability** | `429`, `529`, `500`, `503`, timeouts | **Exponential backoff + full jitter** (`random.uniform(0, base)`) | Prevents synchronized thundering herds; honor `Retry-After` on `429` and optionally fall back across model tiers when `529` persists |

In `experiments/error_retry_matrix.py`, sending deprecated `temperature=0.7` via `extra_body` on `anthropic-version: 2026-10-21` immediately returns `HTTP 400: temperature: Extra inputs are not permitted`, and the router halts on Attempt 1 (`retry=False`), saving 2 wasted calls.

## 3. Multi-format Files API ingestion resilience

Harden batch document ingestion (`experiments/files_resilience.py`) with four defenses:
1. **Pre-flight MIME allowlist & size cap:** validate against explicit allowed MIME types (`application/pdf`, `text/plain`, `image/png`, `image/jpeg`) and the **32 MB** document cap locally before uploading.
2. **Magic-byte corruption check:** verify `%PDF-` header bytes on PDFs to reject masquerading HTML error pages or corrupt files immediately.
3. **Zero-text scanned PDF routing:** detect PDFs with `text_chars == 0` (`WARN_SCANNED`) and route them to a **vision or OCR fallback** instead of silently uploading blank text.
4. **Per-document error isolation:** wrap each file in a per-document `try/except` block so bad files are quarantined into `failed` with structured reason codes while every healthy file completes (`3 ingested/routed, 2 quarantined — batch did NOT abort`).

## 4. Exam anchors (Domain 2, Skill 4)
1. **Always terminate SSE loops at `message_stop`** and inspect `message_delta.delta.stop_reason` and `usage.output_tokens`.
2. **Match retry strategy to error class:** fail fast on `400`/`401`/`403`/`404`, shrink/chunk before retrying `413`, and use exponential backoff + full jitter + `Retry-After` on `429`/`529`/`5xx`.
3. **Never let one bad file abort an ingestion batch:** pre-flight check MIME, size, and PDF magic bytes, route scanned PDFs to vision/OCR, and quarantine individual failures cleanly.
