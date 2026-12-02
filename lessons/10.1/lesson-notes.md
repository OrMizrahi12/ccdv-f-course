# Lesson 10.1 Notes: Capstone tour: Quiz Forge across all 8 CCDV-F v1.1 domains

- **Exam mapping:** CCDV-F Exam Guide v1.1 (Effective December 7, 2026) — All 8 Domains & 24 Official Skills
- **Exam format:** 70 total items (60 scored + 10 unmarked unscored), 120 minutes, passing scaled score **720**
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, active `claude-haiku-5-5` & `claude-sonnet-5-5`

## 1. Quiz Forge mapped to CCDV-F v1.1 (descending exam weight)

Ordering the blueprint by descending scored weight highlights where your study time moves your exam score the most: the **top three domains (`D2`, `D1`, `D6`) represent 52% of all scored items**.

| Domain | Official Name | v1.1 Weight | Skills | Verified Quiz Forge Modules |
|---|---|---:|---:|---|
| **D2** | Applications and Integration | **20%** | 4 | `quizforge/client.py`, `quizforge/retry.py`, `experiments/stream_lifecycle.py` |
| **D1** | Agents and Workflows | **17%** | 3 | `quizforge/agent.py`, `quizforge/team.py`, `experiments/trace_doctor.py` |
| **D6** | Prompt and Context Engineering | **15%** | 4 | `quizforge/prompts.py`, `quizforge/schema.py`, `experiments/abstention_eval.py` |
| **D5** | Model Selection and Optimization | **12%** | 3 | `models.lock.toml`, `quizforge/meter.py`, `experiments/layered_cache_demo.py` |
| **D8** | Tools and MCP | **10%** | 3 | `quizforge/tools.py`, `mcp_server/server.py`, `experiments/response_shaping.py` |
| **D4** | Eval, Testing, and Debugging | **10%** | 2 | `evals/calibrate.py`, `evals/gate.py`, `experiments/failure_mode_triage.py` |
| **D3** | Claude Code | **8%** | 2 | `CLAUDE.md`, `plugin/quiz-forge-tools`, `experiments/extension_matrix.py` |
| **D7** | Security and Safety | **8%** | 3 | `quizforge/security/guard.py`, `quizforge/security/secret_scan.py`, `experiments/key_scope_audit.py` |
| **Total** | **8 Official Domains** | **100%** | **24** | **`Missing paths: 0`** |

> **Key v1.1 weight shifts:** Domain 4 (*Eval, Testing, and Debugging*) jumped nearly fourfold to **10%**, and Domain 3 (*Claude Code*) more than doubled to **8%**—together accounting for **18%** of the scored exam.

## 2. Three cornerstone production files

### A. Active model release pinning (`models.lock.toml` — Domain 5)
- Pins explicit active model IDs alongside each model's `retires_not_before` date from Anthropic's deprecation schedule:
  - `claude-haiku-4-5-20251001` (`status = "active"`, `retires_not_before = 2026-10-15`)
  - `claude-haiku-5-5` (`status = "active"`, `retires_not_before = 2027-10-07`)
  - `claude-sonnet-5-5` (`status = "active"`, `retires_not_before = 2027-09-28`)
- **Why `claude-sonnet-4-5` is absent:** `claude-sonnet-4-5` retired on **November 30, 2026**. Production systems pin active replacements and gate every model migration behind a regression eval suite so subtle behavior changes never reach users silently.

### B. Code-graders-first calibration (`evals/calibrate.py` — Domain 4)
- Runs **deterministic code graders first** to catch fast, objective schema or policy violations at zero LLM cost.
- Only outputs clearing code graders advance to the LLM judge, which is calibrated against human-labeled splits using `kappa()` (Cohen's kappa), raw agreement, false passes, and cost logged to `runs/calibration.jsonl`.
- Keeps `dev` and `heldout` splits strictly separate so release gates (`evals/gate.py`) stay trustworthy across multiple rounds of prompt iteration.

### C. Deterministic pre-action guardrails (`quizforge/security/guard.py` — Domain 7)
- Pure, table-tested policy layer returning `Decision(kind="allow" | "deny" | "ask", reason=...)` shared across Claude Code hooks and the Agent SDK.
- Screens untrusted inputs before privileged tool execution, constrains recursive deletions to `SCRATCH = "runs/scratch"`, requires confirmation on CI workflows and `.claude/settings*.json`, and never relies on polite system-prompt wording alone to stop destructive commands or secret leaks.

## 3. Fast 8-domain offline verification pyramid

Running one representative test module per CCDV-F v1.1 domain proves every contract in ~1 second without live API calls:
- **D2:** `tests/test_stream.py`
- **D1:** `tests/test_agent.py`
- **D6:** `tests/test_validate.py`
- **D5:** `tests/test_caching.py`
- **D8:** `tests/test_mcp.py`
- **D4:** `tests/test_evals.py`
- **D3:** `tests/test_plugin.py`
- **D7:** `tests/test_secret_scan.py`

Result: **`42 passed`** in ~1.0s locally and in CI, reserving live API spend for calibrated golden-set release gates.

## 4. Exam readiness anchors
1. **Top-3 dominance:** `D2 (20%) + D1 (17%) + D6 (15%) = 52%` of all scored items.
2. **Do not neglect expanded v1.1 domains:** `D4 (10%) + D3 (8%) = 18%` of all scored items.
3. **Probabilistic reasoning vs deterministic enforcement:** keep Claude focused on reasoning and generation, and enforce schemas, hooks, spend caps, eval gates, and security guards deterministically in code.
