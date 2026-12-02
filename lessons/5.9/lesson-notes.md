# Lesson 5.9 Notes: Choosing and packaging the right Claude Code extension

- **Exam mapping:** CCDV-F v1.1 · Domain 3 — Claude Code (8%), Skill 2: Claude Code Customization and Extension (also reinforces Domain 8, Skill 3: Capability Mechanism Selection)
- **Baseline:** `anthropic-version: 2026-10-21`, Claude Code CLI `2.1.334`, Python SDK `2.16.0`

## 1. The six Claude Code extension mechanisms

| Mechanism | Trigger | Context | Distribution | Primary use case |
|---|---|---|---|---|
| **Rules file** (`.claude/rules/*.md`) | Always / `paths:` glob | Main | Repo `.claude/rules/` | Path-scoped conventions that load automatically when touching matching files |
| **Skill** (`SKILL.md`) | Model-invoked or `/skill` | Main (progressive disclosure) | User or Plugin | Reusable multi-step workflows + helper scripts (`${CLAUDE_SKILL_DIR}`) loaded on demand |
| **Slash Command** (`/cmd`) | Explicit human `/command` | Main | Repo or User | Predictable prompt template with arguments run strictly on developer intent |
| **Hook** (`hooks.json`) | Deterministic lifecycle event | External (outside model) | Settings or Plugin | Guaranteed enforcement (`PreToolUse`, `PostToolUse`, `Stop`; exit code 2 or `"onFailure": "block"`) |
| **Subagent** (`agents/*.md`) | Delegated task | **Isolated window** | Repo or Plugin | Large-file audits or specialized reviews needing isolated context + least-privilege `tools:` |
| **Plugin** (`.claude-plugin/plugin.json`) | Bundled package | Multi (all bundled parts) | Semver Marketplace | Versioned, namespaced team distribution across repositories with declared dependencies |

## 2. Three-question exam decision framework

Evaluate every Domain 3 customization question in this exact order:

1. **Must it happen deterministically every single time, even if the model forgets or is prompted otherwise?**
   -> Pick a **Hook** (`PreToolUse`, `PostToolUse`, `Stop`). Prompt instructions in `CLAUDE.md` are advisory; hooks run outside the model on every matching tool call.
2. **Does the work need an isolated context window or a restricted least-privilege toolset (e.g., read-only audit across 40 files)?**
   -> Pick a **Subagent** (`tools: Read, Glob, Grep`, `memory: project`, `skills: [...]`). Skills and Rules files inject text into the main session; a Subagent runs in its own window and returns a concise verdict.
3. **How should instructions load and scale across the team?**
   - Standing repo-wide rules -> `CLAUDE.md`; file-path-specific rules -> `.claude/rules/*.md` with `paths:` globs.
   - Multi-step workflow discovered progressively on demand -> **Skill** (`SKILL.md` with `description`, `argument-hint`, `allowed-tools`).
   - Explicit manual developer shortcut -> **Slash Command**.
   - Share & upgrade hooks, skills, subagents, and MCP servers across many repos/engineers -> **Plugin + Marketplace**.

## 3. Packaging & validating team extensions

- **Three distribution tiers:**
  1. **Personal (`~/.claude/`)**: Local to one workstation.
  2. **Repo-committed (`.claude/`)**: Shared inside one repo, but drifts if copy-pasted across many repos.
  3. **Plugin + Marketplace (`plugin.json` + `marketplace.json`)**: Semantic versioning, declared `"dependencies"`, clean component namespacing (e.g., `quiz-forge-tools:write-exam-item`, `quiz-forge-tools:item-reviewer`), and one-command installs via `.claude/settings.json` `extraKnownMarketplaces`.
- **Validate before publishing (and in CI):**
  ```bash
  claude plugin validate ./plugin/quiz-forge-tools
  claude plugin validate ./plugin
  ```
  Verifies manifest JSON, hook matchers, `Provides:` component inventory, and marketplace readiness (`Validation passed`).
