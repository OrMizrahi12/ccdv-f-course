# Lesson 7.7: Integration resilience: streaming defects and Files API failures

Companion files for **CCDV-F v1.1 · Domain 2, Skill 4: Integration Resilience** (including Official Sample Question 1) and Domain 4.

## Files
- `lesson-notes.md` — concise exam study notes covering the 6-event Messages API SSE streaming lifecycle, Official Sample Question 1 option breakdown, HTTP error-class retry/fallback policies (`400`/`401`/`403`/`404`, `413`, `429`/`529`/`5xx`), and multi-format Files API batch isolation.
- `experiments/stream_lifecycle.py` — live reproduction of Official Sample Question 1 comparing a buggy `content_block_stop` handler against a fixed `message_stop` + `message_delta` handler on `claude-haiku-5-5` (`anthropic-version: 2026-10-21`).
- `experiments/error_retry_matrix.py` — error-class retry and fallback router plus live `HTTP 400` fail-fast proof on deprecated `temperature`.
- `experiments/files_resilience.py` — offline runnable 5-file Files API pre-flight validation, scanned PDF routing, and per-document isolation demo.

## Run locally
`files_resilience.py` runs offline. `stream_lifecycle.py` and `error_retry_matrix.py` require `ANTHROPIC_API_KEY` in `.env` and Python SDK `2.16.0+`:
```bash
python experiments/stream_lifecycle.py
python experiments/error_retry_matrix.py
python experiments/files_resilience.py
```
