# Lesson 5.8 Notes: One app, many surfaces

- **Exam mapping:** CCDV-F v1.1 · Domain 3 — Claude Code (8%), Skill 1: Claude Code Operation; Domain 2 — Applications and Integration (20%), Skill 2: Application Boundary and Surface Behavior
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, Claude Code CLI `2.1.334`, `claude-haiku-5-5`

## 1. The five official v1.1 Claude Code surfaces

All five surfaces share the same core project configuration (`CLAUDE.md`, `.claude/settings.json`, `.claude/rules/`, skills, plugins, and MCP servers):

| Surface | Execution host | Key strengths & exam cues |
|---|---|---|
| **CLI** (Terminal) | Local shell | Full Unix composability: pipes, headless `-p` automation in GitHub Actions / GitLab CI, `--bare` isolation, third-party cloud providers |
| **IDE** (VS Code / JetBrains) | Local editor | Inline diffs, `@`-mentions for files, interactive plan review beside your code |
| **Desktop** | Standalone local app | Visual diff review, parallel side-by-side sessions with Git isolation, recurring scheduled tasks |
| **Web** (`claude.ai/code`) | Anthropic cloud sandbox | Zero local setup; launch long-running repository refactors or parallel cloud tasks and close your laptop |
| **Mobile** (iOS / Android) | Cloud / Remote Control | Monitor, dispatch, and steer cloud sessions from your phone, or connect back to a local workstation session with **Remote Control** and `claude --cloud` |

**Local vs cloud boundary:** Local tools, private-network databases, and local Git hooks work on local surfaces (CLI, IDE, Desktop) and Remote Control into your workstation, but behave differently inside cloud sandboxes (Web).

## 2. `CLAUDE.md` hierarchy & `settings.json` precedence

1. **Enterprise managed policies** (highest — org-wide guardrails that local settings cannot override)
2. **Project-level `CLAUDE.md` & `.claude/rules/`** (checked into Git; shared across all 5 surfaces)
3. **Personal user config** (`~/.claude/CLAUDE.md` and `~/.claude/settings.json`)
4. **Machine-local overrides** (`.claude/settings.local.json`, gitignored, overriding shared project settings on your own workstation)

## 3. Headless CLI (`claude -p`) vs `--bare` CI isolation

- **Default `claude -p`:** Automatically loads the repository's `CLAUDE.md`, hooks, plugins, and auto-memory before calling the model:
  ```bash
  claude -p "Where does quizforge write new items? One short sentence." --model claude-haiku-5-5
  ```
- **Isolated CI run (`--bare --tools "" --output-format json`):** Skips automatic `CLAUDE.md`, hooks, plugins, and auto-memory, removes local file tools, and emits structured JSON (`stop_reason`, `duration_api_ms`, `result`) for deterministic pipelines:
  ```bash
  claude -p "Where does quizforge write new items? One sentence." \
    --model claude-haiku-5-5 --bare --tools "" --output-format json \
    | jq '{stop_reason, duration_api_ms, result}'
  ```

## 4. The four-layer platform application boundary

| Layer | Scope | What enters model context |
|---|---|---|
| **`claude.ai`** | Consumer & team chat UI | Projects and web artifacts; never reads local repo `CLAUDE.md` or runs local shell tools |
| **Claude Code** | All 5 surfaces | Auto-loads `CLAUDE.md`, `.claude/settings.json`, permissions, hooks, skills, plugins, and MCP servers |
| **Claude Agent SDK** | Programmatic app harness | Clean by default; loads filesystem `CLAUDE.md` or settings **only** when you explicitly opt in via `setting_sources=[...]` |
| **Messages API** | Stateless HTTP JSON | Pure stateless request/response; reads **only** the `system`, `messages`, and `tools` you pass in JSON |

## 5. Session hygiene & exam anchors

- **Crossing boundaries:** Copying a prompt from Claude Code into `client.messages.create()` drops all `CLAUDE.md` rules unless your code explicitly loads and passes them in `system` (or opts in with `setting_sources` in the Agent SDK).
- **Session hygiene:** Keep separate tasks, items, or users in isolated sessions so rules and state never bleed across requests. Use `--resume`, `--cloud`, and Remote Control deliberately for continuity.
