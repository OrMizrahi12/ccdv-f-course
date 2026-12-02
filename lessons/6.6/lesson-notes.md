# Lesson 6.6: Module 6 Exam Traps and Recap

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · Domain 8: Tools and MCP (10%, ~6 of 60 scored items; 70 total items) and Domain 7: Security and Enterprise Access Controls (8%).

Companion one-page sheet: [module-6-cheatsheet.md](./module-6-cheatsheet.md)

## The Four Module 6 Exam Traps

1. **Trap 1 — "Paste the Data In"**
   - **Distractor sound:** *"Dump nightly enterprise exports or runbooks into the `system` prompt on every call."*
   - **Why it fails:** Burns input tokens on every turn, goes stale within hours, and bypasses per-user access controls.
   - **Exam fix:** Choose the MCP primitive by who invokes it: **tools** (model-controlled live actions/queries), **resources** (application/user-controlled `@` attachments with no tool call), and **prompts** (user-controlled `/` templates). Use a **Skill** (`SKILL.md`) for reusable team workflows loaded progressively on demand.

2. **Trap 2 — "Trust Hints or Commit Secrets"**
   - **Distractor sound:** *"Set `readOnlyHint` and skip deny rules"* or *"Put the bearer token directly in `.mcp.json`."*
   - **Why it fails:** Tool annotations are advisory hints, never security enforcement, and committed tokens leak permanently in git history.
   - **Exam fix:** Block sensitive MCP tools deterministically with `permissions.deny` (`mcp__server__tool`), supply dynamic auth headers via `headersHelper` (and workload identity federation in CI), and raise `ToolError` for actionable `isError: true` recovery while keeping unexpected exceptions server-side.

3. **Trap 3 — "Open It Up to Make It Work"**
   - **Distractor sound:** *"Expose the internal database MCP server on a public IP"* or *"Forward the incoming user OAuth access token to downstream APIs."*
   - **Why it fails:** Public ports expose private systems and forwarding tokens breaks OAuth `audience` isolation.
   - **Exam fix:** Every HTTP MCP server is an OAuth resource server: validate signature, expiry, scopes, and **`audience`** on every request (returning `401` with resource metadata on failure), and never pass tokens through. Keep private servers inside your VPC or behind an outbound-only tunnel. Use `stdio` for a single local subprocess and **Streamable HTTP** (`2026-07-28`, replacing SSE, validating `Origin`, binding `127.0.0.1` locally) for shared or remote servers.

4. **Trap 4 — "Over- or Under-Build"**
   - **Distractor sound:** *"Build a remote MCP server for one app's local helper"* or *"Add `print()` debug statements to a `stdio` MCP server."*
   - **Exam fix (Four-Step Capability Mechanism Selection Ladder):**
     1. **Built-in server tool** (`web_search`, `web_fetch`, `code_execution`) when Anthropic ships it and platform execution fits.
     2. **Skill** (`SKILL.md`) for reusable procedural checklists and methodology.
     3. **MCP server** when multiple hosts need one shared live integration with centralized auth.
     4. **Custom client tool** when ONE app needs local in-process code or credentials inside its own loop.
   - Over `stdio`, `stdout` IS the JSON-RPC wire—route every server log strictly to `stderr`.

## Next Step
Complete the Module 6 Quiz (`Q6`) and move into Module 7: Production, Evaluation, and Cost Control.
