# Lesson 5.10: Module 5 Exam Traps and Recap

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · Domain 3: Claude Code (8%, 2.6× weight increase — ~5 of 60 scored items) + Agent SDK / Surfaces.

Companion one-page sheet: [module-5-cheatsheet.md](./module-5-cheatsheet.md)

## The Four Module 5 Exam Traps

1. **Trap 1 — "Put It in `CLAUDE.md`"**
   - **Distractor sound:** *"Add `NEVER TOUCH PROD` in all caps to an 800-line `CLAUDE.md`."*
   - **Exam fix:** `CLAUDE.md` is advisory context (keep under ~200 lines). Enforce deterministically with `permissions.deny` (beats all allows under `managed > CLI > local > project > user`) and `PreToolUse` hooks exiting code 2 on stderr. Remember `Edit|Write` matchers never see `Bash`, `Stop` hooks must check `stop_hook_active`, and checkpoints (`Esc` twice) rewind file edits rather than `Bash` side effects.

2. **Trap 2 — "Turn Off the Brakes"**
   - **Distractor sound:** *"Run `claude -p --dangerously-skip-permissions` in CI and grep stdout for `fail`."*
   - **Exam fix:** Use `--permission-mode dontAsk`, minimal `--allowedTools`, `--max-turns`, spend cap, `--output-format json` + `--json-schema` (`structured_output`), `--no-session-persistence`, and `--bare` on CI runners, verifying `result.subtype == "success"`. In the Claude Agent SDK, opt into project context explicitly via `setting_sources=["project"]` and remove forbidden tools with `disallowed_tools`.

3. **Trap 3 — "Mix Surfaces or Tenants"**
   - **Distractor sound:** *"Compact an Agent SDK session between Customer A and Customer B to reuse context."*
   - **Exam fix:** Compaction preserves prior user info and is NEVER a tenant boundary. All five Claude Code surfaces (CLI, Desktop, IDE, Web, Mobile) share repo `CLAUDE.md`, `.claude/rules/`, and `.claude/settings.json` with cloud session continuity; `claude.ai` adds consumer Project knowledge/Memory; Agent SDK starts minimal; Messages API is stateless. Keep one isolated session per tenant/task and `/clear` after two failed fixes.

4. **Trap 4 — "Copy-Paste Across Repos" (v1.1 6-Way Extension Matrix)**
   - **Distractor sound:** *"Copy-paste `.claude/` folders across 12 microservices."*
   - **Exam fix:** Match each job to its exact extension: `.claude/rules/*.md` (`paths` globs) for file-scoped guidelines; Skills (`SKILL.md`) for progressive workflows; Slash Commands (`disable-model-invocation: true`) for human-only commands; Hooks for deterministic gates; Subagents (`.claude/agents/*.md`) for isolated reviews/tests; and validated Plugins (`.claude-plugin/plugin.json`, `${CLAUDE_PLUGIN_ROOT}`, semver tags, `claude plugin validate`) via `extraKnownMarketplaces` and `enabledPlugins`.

## Next Step
Complete the Module 5 Quiz (`Q5`) and move into Module 6: MCP and Agentic Customization (Domain 8 — 10%).
