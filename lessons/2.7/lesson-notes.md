# Lesson 2.7 Notes: Grounding, source citations, and saying "not found"

- **Exam mapping:** CCDV-F v1.1 · Domain 6 — Prompt and Context Engineering (15%), Skill 4: Grounding and Source Citation
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, `claude-haiku-5-5`

## 1. Enabling the Citations API on `document` and `search_result` blocks

Attach `"citations": {"enabled": True}` to input content blocks so the Messages API returns platform-verified spans alongside the model's answer:

- **Plain-text `document` block** -> emits `char_location` citations (`document_index`, `start_char_index`, `end_char_index` — 0-based; slicing the source string `[start:end]` matches `cited_text` byte for byte).
- **PDF `document` block** -> emits `page_location` citations (`document_index`, `start_page_number`, `end_page_number` — 1-based).
- **Retrieved `search_result` block** -> emits `search_result_location` citations (`search_result_index`, `start_block_index`, `end_block_index`).

Both `document` and `search_result` blocks can sit inside the same `messages` user turn to ground mixed sources in one request.

## 2. The `citations` + `output_config.format` HTTP 400 constraint

The Messages API **rejects** enabling `citations` and `output_config.format` (`json_schema`) on the same request with:

```text
HTTP 400 invalid_request_error:
Citations cannot be enabled when output format is set. Please disable citations on uploaded document blocks.
```

**Production pattern:** Keep `"citations": {"enabled": True}` on the API call so every claim retains verifiable spans, then assemble your outer JSON envelope (`{"answer": ..., "citations": [...]}`) in application code.

## 3. Strict `"not found"` abstention & negative test cases

A rigid required non-null field (`"value": {"type": "integer"}`) gives constrained decoding zero escape hatch when a fact is absent from the source document — forcing silent fabrication (e.g. `{'value': 0}` for an unmentioned discount).

**Fix both schema and prompt, then verify with negative eval cases:**
- Use an explicit status enum: `"status": {"type": "string", "enum": ["answered", "not found"]}`
- Make the extracted field nullable: `"value": {"type": ["integer", "null"]}`
- Instruct the model to answer only from supplied documents and return `status="not found"`, `value=null` on gaps.
- Always include unanswerable negative test cases (like `academic_pct`) in your evaluation suite.

## 4. Full-corpus prompt caching vs Retrieval (RAG)

Evaluate **all three dimensions** together before choosing full-corpus context over RAG:

| Scenario | Corpus size | Queries/hr | Updates/day | Full + cache (/1k) | RAG (/1k) | Decision |
|---|---:|---:|---:|---:|---:|---|
| Handbook (stable) | 85,000 tok | 500 | 1 | **$8.93** | $12.00 | **Full + cache** |
| Inventory (volatile) | 160,000 tok | 30 | 720 (every 2m) | $416.00 | **$12.00** | **RAG (volatile)** |
| Archive (2.4M tok) | 2,400,000 tok | 500 | 1 | $252.00 | **$12.00** | **RAG (>200k)** |

*Modelled at Sonnet 5.5 reference tier (`$2.00/M` input, `1.25x` cache write, `0.05x` cache read, `200,000`-token full-context threshold, `6,000`-token top-k RAG payload).*

**Key exam takeaway:** Fitting below the ~200,000-token threshold is **not sufficient** on its own — if the corpus mutates faster than queries can reuse cached prefixes, cache writes explode cost and retrieval (RAG) still wins.
