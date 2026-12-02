# Lesson 4.8 Notes: Agent pattern diagnosis from execution traces

- **Exam mapping:** CCDV-F v1.1 · Domain 1 — Agents and Workflows (17%), Skill 3: Agent Pattern Diagnosis (reinforcing Domain 6 Context Management)
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, structured JSONL execution traces

## 1. Trace-to-pattern diagnostic map

| Broken trace | Observed symptom in JSONL | Diagnostic tags | Root-cause missing pattern & fix |
|---|---|---|---|
| `trace1_loop.jsonl` | 8 empty `search_docs` calls, repeated `"SSO SAML setup"` queries -> `aborted_timeout` at 15,200 tokens | `LOOP_CYCLE`, `LOOP_NO_STOP` | **Deterministic loop termination in harness code:** enforce `max_iterations`, `(tool, args)` cycle deduplication, and an empty-retry escalation cap (`escalated_not_found`) |
| `trace2_subagent.jsonl` | Supervisor dumps 62,400 parent tokens; reviewer granted `["Read", "Edit", "Bash"]` edits `shared/billing.py` and returns 18,500 raw tokens | `SUBAGENT_BLOAT`, `SUBAGENT_PRIVILEGE` | **Strict subagent isolation:** pass only a clean, scoped task brief, restrict reviewers to a read-only allowlist (`Read`, `Grep`), and enforce a compact structured return contract |
| `trace3_memory.jsonl` | `acme_corp` writes `/memories/notes.md` (42.1 KB); `globex_inc` reads the same path and appends to 91.8 KB | `MEMORY_CROSS_TENANT`, `MEMORY_UNBOUNDED` | **Per-tenant `/memories` scoping & bounds:** namespace every path per owner (`/memories/<tenant_id>/notes.md`), enforce per-entry/per-file byte caps (e.g. 32 KB), and prune stale entries on a schedule |
| `trace4_decay.jsonl` | 20 turns of ~16 KB unpruned `fetch_logs` output (`compacted: false`) -> 158,200 tokens & `instruction_followed: false` | `CONTEXT_DECAY` | **Context-window hygiene:** summarize or trim stale tool outputs after extracting signal, write structured compaction checkpoints, and store intermediate findings in a clean scratchpad |

## 2. Harness code vs prompt reminders

- **Always enforce loop limits deterministically in harness code** (`MAX_ITERATIONS`, `seen` `(tool, args)` set, `MAX_EMPTY_RETRIES`), not via polite prompt reminders asking the model to stop retrying.
- In `experiments/fix_loop_trace.py`, the guarded harness stops cleanly on turn 3 with `"status": "escalated_not_found"` and `"reason": "empty_retry_cap_reached"`, cutting token spend from **15,200** down to **3,900** and passing `trace_doctor.py` green (`[PASS]`).

## 3. Why pruning + compaction beats a bigger context window

When raw 16 KB tool outputs accumulate over 20 turns, upgrading to a larger context window still:
1. Increases per-turn latency,
2. Balloons per-turn input token costs, and
3. Dilutes attention over earlier system instructions (causing late-turn instruction drift).

Trimming stale tool payloads after extracting key facts and writing structured compaction checkpoints keeps the active window sharp, fast, and affordable.

## 4. Exam anchors (Domain 1, Skill 3)

Treat every misbehaving-agent exam scenario as a trace-reading problem:
- **Repeated identical or empty tool calls** -> missing `max_iterations`, cycle dedupe, and escalation cap.
- **Bloated child prompts or stray file edits** -> missing subagent isolation and least-privilege tool allowlists.
- **Cross-tenant or ballooning `/memories` files** -> missing owner path namespacing and size caps.
- **Late-turn instruction drift** -> missing tool-output pruning and structured compaction.
