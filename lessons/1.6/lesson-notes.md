# Lesson 1.6 Notes: Choosing a Model

- **Exam mapping:** CCDV-F v1.1 · Domain 5 — Model Selection and Optimization (12%), Skill 2: Model Tier Selection and Release Planning
- **Baseline:** `anthropic-version: 2026-10-21`, Anthropic Python SDK `2.16.0`, active Claude 5.5 lineup (snapshot: December 2026)

## 1. Active Claude tiers & standard pricing (per 1M tokens)

| Tier | Pinned Snapshot ID | Input / Output (per 1M) | Best fit |
|---|---|---|---|
| **Haiku** | `claude-haiku-5-5` | `$0.10` / `$0.50` | High-volume, latency-sensitive classification, extraction, and structured drafting |
| **Sonnet** | `claude-sonnet-5-5` | `$2.00` / `$10.00` | Balanced speed and intelligence for everyday production workloads |
| **Opus** | `claude-opus-5-5` | `$4.00` / `$20.00` | Deep agentic coding and complex multi-step reasoning |

Always compare **cost per finished task**, not raw per-token rates alone: a cheaper model that fails formatting or needs multiple retry loops can cost more overall than a stronger model that succeeds on try one.

## 2. Two disciplined selection strategies

1. **Efficiency-first:** Start on `claude-haiku-5-5` when volume is high or latency budgets are tight, and step up to `claude-sonnet-5-5` or `claude-opus-5-5` only when golden-set evaluations prove the smaller tier misses your quality bar.
2. **Capability-first:** Start on `claude-opus-5-5` or `claude-sonnet-5-5` when task complexity is uncertain to prove the workflow clears your bar, then step down to a faster tier while verifying quality stays intact—never waste days prompt-engineering around a model ceiling.

## 3. Models API & version pinning

- Use `client.models.list()` as the live source of truth for active models, lifecycle status, and `max_input_tokens` / `max_tokens`.
- Older generations used dateless aliases like `claude-haiku-4-5` that resolve (via `client.models.retrieve()`) to dated snapshots such as `claude-haiku-4-5-20251001`.
- Starting from the 4.6 and 5.5 generations, IDs like `claude-haiku-5-5` and `claude-sonnet-5-5` are **themselves pinned snapshots** with frozen weights.
- **Production rule:** Always pin an exact snapshot ID in configuration; unpinned aliases can silently shift behavior beneath your application without a code change.

## 4. Model lifecycle & safe upgrade planning

Every Anthropic model moves through four stages:
1. **`active`** — current supported release.
2. **`legacy`** — older generation still serving traffic.
3. **`deprecated`** — requests still succeed, with a published retirement date (e.g. `claude-opus-4-5-20251101`).
4. **`retired`** — requests fail immediately with **`HTTP 404`** (e.g. `claude-sonnet-4-5`, retired `2026-11-30`).

### Safe upgrade checklist (Domain 5, Skill 2)
1. Check the **migration guide** for breaking API changes (`temperature` returns `400` on `2026-10-21`; assistant message prefill returns `400` on `claude-haiku-5-5`).
2. **Pin** the target snapshot ID in staging configuration.
3. Run your **golden-set regression evaluation** across candidate models to catch subtle shifts in tone, verbosity, tool-call frequency, or schema compliance before cutting over production traffic.
