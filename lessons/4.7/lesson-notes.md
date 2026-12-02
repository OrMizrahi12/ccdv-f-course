# Lesson 4.7 Notes: Four ways to build an agent

- **Exam mapping:** CCDV-F v1.1 · Domain 1 — Agents and Workflows (17%), Skill 1: Architecture and Runtime Selection
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, `claude-agent-sdk`, Managed Agents (`managed-agents-2026-04-01`), Claude Code headless (`claude -p`)

## 1. The four official Claude agent runtimes

| Runtime | Control | Hosting boundary | Sandbox isolation | ZDR / HIPAA boundary | Ops burden |
|---|---|---|---|---|---|
| **Raw Messages API tool loop** | Full (custom `while stop_reason == "tool_use"` loop) | Your app / VPC | You build & run it | **Eligible (stateless)** | High |
| **Claude Agent SDK** (`claude-agent-sdk`) | High (Claude Code loop + `PreToolUse` hooks + tools) | Your process / VPC | Your container / VM | **Eligible via API / VPC** | Medium |
| **Claude Managed Agents** | Configurable harness (built-in caching, compaction, files) | Cloud / Amazon Bedrock / Self-hosted | Managed or Self-hosted | **Cloud: NO ZDR (stateful)**; Self-hosted: Legacy ZDR | Lowest |
| **Claude Code headless** (`claude -p`) | CLI flags (`--output-format json`, `--allowedTools`, `--max-turns`) + hooks + MCP | CI runner / CLI host | CI runner container | Follows API / Bedrock config | Low (CI-native) |

## 2. Claude Managed Agents: four primitives & three hosting modes

Every Managed Agents deployment uses four core primitives (`managed-agents-2026-04-01` beta header):
1. **`Agent`** — holds the model, system prompt, built-in tools, and MCP servers.
2. **`Environment`** — defines where sessions execute and their networking/sandbox rules.
3. **`Session`** — stateful execution context persisted until you explicitly delete it.
4. **`Events`** — structured stream of turns, tool calls, and results.

### Three hosting modes
- **Anthropic-hosted cloud sandboxes:** Fast path for long-running asynchronous tasks; transcripts persist until deleted, so **not eligible for Zero Data Retention (ZDR)**.
- **Amazon Bedrock:** AWS operates and bills Managed Agents; requests are signed with **AWS IAM credentials**, built-in tools run inside your AWS account on **Amazon Bedrock AgentCore Runtime** containers, and MCP tools connect through **AgentCore Gateway** governed by your IAM roles.
- **Self-hosted sandboxes:** Keep the Managed Agents harness and session orchestration while running tool execution, local files, and network egress inside your own private infrastructure. Supports **Legacy ZDR**.

## 3. Workload-to-runtime decision table

| Enterprise workload | Recommended runtime | Why |
|---|---|---|
| HIPAA custom claims router (strict ZDR, custom turn-by-turn state) | **Raw Messages API loop** | Stateless calls preserve strict ZDR & HIPAA eligibility with full turn auditability |
| App-embedded coding copilot with deterministic hooks | **Claude Agent SDK** | Runs Claude Code's loop and deterministic `PreToolUse` hooks inside your own process/VPC |
| Long-running async research in AWS VPC (IAM + containers) | **Managed Agents (Amazon Bedrock)** | Keeps billing, IAM auth, and AgentCore Runtime containers inside your AWS security perimeter |
| Enterprise async agent keeping files and egress on-prem | **Managed Agents (Self-hosted sandboxes)** | Delegates harness boilerplate while keeping code, files, and egress inside your private network |
| Nightly PR security audit inside GitHub Actions | **Claude Code headless (`claude -p`)** | CI runners already isolate repos; CLI flags deliver an auditable step with zero custom harness code |

## 4. Exam anchors (Domain 1, Skill 1)

1. **Start with hosting and compliance:** If strict ZDR or custom turn-by-turn state governs the workload, keep the harness in your own process with the Messages API or Agent SDK.
2. **Distinguish all three Managed Agents modes:** Know when to choose Anthropic cloud vs Amazon Bedrock AgentCore Runtime vs self-hosted sandboxes.
3. **Use `claude -p` for repository-scoped CI automation:** Don't build a custom loop when GitHub Actions or GitLab CI can invoke Claude Code directly with `--output-format json`, `--allowedTools`, and `--max-turns`.
