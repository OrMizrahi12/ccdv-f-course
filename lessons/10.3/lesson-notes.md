# Lesson 10.3: Review Sprint 2 — Agents (17%) + Prompts & Context (15%) + Tools & MCP (10%)

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · **42% of scored exam (~25 of 60 scored items; 70 total items).**

## Domain 1: Agents and Workflows (17% · 3 Skills)
- **Ladder:** Single call -> deterministic workflows (chaining, routing, sectioning/voting, orchestrator-workers, evaluator-optimizer) -> open agent only when evals justify ~4× (single) or ~15× (multi-agent) token spend.
- **Harnesses:** Claude Agent SDK or custom loop inside your VPC for ZDR/HIPAA; Managed Agents (Cloud, Amazon Bedrock, self-hosted sandboxes) for long-running async jobs when ZDR/HIPAA is not required.
- **4 Trace Diagnosis Patterns:** (1) Hard `MAX_ITERATIONS` + `(tool, args)` dedupe + escalation cap; (2) Isolated subagent contexts + read-only tools + 1–2k return schema; (3) Canonical owner-scoped `/memories` with size caps/TTL; (4) Tool-output pruning, focused compaction, or fresh phase handoffs.

## Domain 6: Prompt and Context Engineering (15% · 4 Skills)
- Long inputs near top in XML, standing rules once in `system`, escape delimiters in untrusted input, isolate **one variable per immutable prompt revision** on a fixed eval set.
- Enforce JSON with `output_config.format` / `messages.parse()`, inspect `stop_reason` first, validate invariants in code, bounded repair retries.
- **Grounding & Citations:** Allow nullable fields + explicit `'not found'` abstention + unanswerable negative evals; enable `citations` on `document`/`search_result` blocks (cannot combine with `output_config.format` in 1 call); choose cached full-context vs hybrid BM25 + vector RAG by corpus size (~200k), query volume, and volatility.

## Domain 8: Tools and MCP (10% · 3 Skills)
- **Tool Design & Official Sample 3:** Shape minimal paginated payloads (`next_cursor`, `total_count`), state what parameters ARE and ARE NOT with concrete format examples, validate and return `is_error: true` with an actionable recovery hint, keep 3–5 core tools loaded + `defer_loading` for rare tools, send ALL parallel `tool_result` blocks in ONE `user` message.
- **4-Step Capability Ladder:** 1. Built-in server tool -> 2. Skill (`SKILL.md`) -> 3. MCP server (multi-host shared integration) -> 4. Custom client tool (single-app local logic).
- **MCP Protocol & Security:** `stdio` logs strictly to `stderr`; **Streamable HTTP** (`2026-07-28`) validates `Origin`, verifies OAuth signature/expiry/scopes/`audience` with zero token passthrough, raises `ToolError`, enforces `permissions.deny` (never trust `readOnlyHint`), and uses `headersHelper`.

## Next Step
Continue directly to **Lesson 10.4: Review Sprint 3** covering Domains 4, 3, and 7 (26% of the exam).
