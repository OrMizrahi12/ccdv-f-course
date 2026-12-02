# Lesson 10.4: Review Sprint 3 — Eval & Debugging (10%) + Claude Code (8%) + Security (8%)

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · **Final 26% of scored exam (~16 of 60 scored items; completes 100% of all 8 domains & 24 official skills).**

## Domain 4: Eval, Testing, and Debugging (10% · 3.8× Growth)
- **Pyramid:** Unit/contract (offline) -> integration (scripted fake model) -> evals (real models on dev vs held-out human golden sets) -> load tests (p95 & 429 pre-launch).
- **Behavioral + Bias-Controlled Grading:** Run deterministic code + behavioral checks on actual tool calls and state changes first (catches `under-acting`); measure Cohen's kappa and false-pass rate; neutralize position, verbosity, and self-preference bias via order swapping and anchored rubrics.
- **Root-Cause & 6 Official Failure Modes:** Check OTel spans first to separate integration bugs from model output, then map cleanly to: `hallucination`, `refusal`, `under-acting`, `context loss`, `format drift`, `inconsistent output`.

## Domain 3: Claude Code (8% · 2.6× Growth)
- **Precedence:** `managed > CLI > local > project > user`; list keys merge; `permissions.deny` always wins in every mode; keep `CLAUDE.md` <= 200 lines; `Esc` twice rewinds file edits only (not `Bash`).
- **Hardened CI:** `claude -p --permission-mode dontAsk --allowedTools ... --max-turns ... --json-schema ... --no-session-persistence --bare`, verifying `result.subtype == "success"`.
- **6-Way Extension Matrix:** `.claude/rules/*.md` (`paths` globs), Skills (`SKILL.md`), Slash Commands (`disable-model-invocation: true`), Hooks (`PreToolUse` exit 2), Subagents (`.claude/agents/*.md`), and validated Plugins (`${CLAUDE_PLUGIN_ROOT}`, `claude plugin validate`, `extraKnownMarketplaces`).

## Domain 7: Security and Safety (8% · 3 Skills)
- **Injection & 5-Layer Guardrails:** Keep untrusted text in `tool_result`/user blocks, derive identity strictly from server sessions, layer input screening, prompt/data isolation, least-privilege tools, deterministic output checks, and pre-action human gates; **fail closed** on auth failures; share ONE unit-tested `PreToolUse` policy across Code hooks and Agent SDK callbacks + OS sandbox + read-only DB creds.
- **Credentials & API Keys:** NEVER embed API keys in browser SPAs or mobile binaries — always route through an authenticated **server-side backend proxy**. Separate `dev`/`staging`/`prod` workspaces with **workspace-scoped service keys** & spend caps; isolate **Admin keys (`sk-ant-admin-...`)** strictly for admin/billing automation; use GitHub Actions OIDC (`id-token: write`); revoke leaked keys immediately.

## Next Step
Continue to **Lesson 10.5: Exam Strategy** (70 items, 120-minute pacing, checkpoints 23/47/70, and all 3 Official Sample walkthroughs).
