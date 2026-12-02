# Lesson 7.6 Notes: Staying within budget

- **Exam mapping:** CCDV-F v1.1 · Domain 5 — Model Selection and Optimization (12%), Skill 3: Cost Diagnosis and Optimization; Domain 4 (10%) & Domain 2 (20%)
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, `claude-haiku-5-5` / `claude-sonnet-5-5` / `claude-opus-5-5`

## 1. Late-2026 Claude 5.5 tier pricing (per 1M tokens)

| Model | Input | Output | Cache Read Multiplier | Notes |
|---|---|---|---|---|
| **`claude-haiku-5-5`** | **$0.10** (≤100K) · **$0.50** (>100K) | **$0.50** (≤100K) · **$2.50** (>100K) | `0.10x` | 40x cheaper than Opus 5.5 at base rate; compact threads below 100K tokens to avoid the 5x jump |
| **`claude-sonnet-5-5`** | **$2.00** | **$10.00** | `0.05x` | Balanced production default |
| **`claude-opus-5-5`** | **$4.00** | **$20.00** | `0.05x` | 40x pricier per token than Haiku 5.5; reserve for highest-complexity reasoning |

Routing simple classification or short extraction to `claude-haiku-5-5` eliminates up to **97%** of raw spend before caching or batching.

## 2. Worst-case `max_tokens` reservation (`BudgetGuard`)

Never rely solely on post-hoc spend checks (`spent_usd < cap_usd`) after responses return: concurrent workers or one verbose completion can blow past a hard cap before the ledger notices.

1. **Before HTTP dispatch (`reserve_ok()`):** calculate worst-case spend from estimated input tokens plus the full `max_tokens` output ceiling: `(est_in * rate_in + max_tokens * rate_out) / 1e6`. If `spent_usd + worst > cap_usd`, halt cleanly before sending the call.
2. **After response (`record()`):** settle the ledger using exact billed counts (`resp.usage.input_tokens`, `resp.usage.output_tokens`).
3. **Dual role of `max_tokens`:** caps the maximum output length Claude can emit AND gives your reservation ledger a tight, honest worst-case headroom bound.

In `experiments/budget_guard.py` (`cap_usd = $0.00009`, `max_tokens = 120`, worst-case reserve `$0.000064`), Requests 1 and 2 settle to `$0.000035` total, leaving `$0.000055`. Request 3 is cleanly **BLOCKED** because `$0.000035 + $0.000064 = $0.000099 > $0.00009`.

## 3. Stacking tiers, prompt caching, and Batch API (10,000 req/day)

Workload: 10,000 requests/day · 4,000 input tokens · 500 output tokens · 80% static prefix.

| Model | Raw | Prompt Cache Only | Batch API (50% off) | Cache + Batch Stacked |
|---|---|---|---|---|
| `claude-opus-5-5` | `$260.00` | `$138.40` | `$130.00` | `$69.20` |
| `claude-sonnet-5-5` | `$130.00` | `$69.20` | `$65.00` | `$34.60` |
| `claude-haiku-5-5` | `$6.50` | `$3.62` | `$3.25` | `$1.81` |

- **140x total spread** (`$260.00` -> `$1.81`/day) on the exact same workload.
- **Batch API (`50%` off input & output):** for non-urgent asynchronous jobs with up to 24-hour turnaround; stacks cleanly with prompt caching.

## 4. Claude Managed Agents session billing & guardrails

Managed Agents sessions bill on two meters:
1. Standard Claude API token rates (input, output, cache writes, cache reads).
2. **`$0.08` per active session-hour** for the managed sandbox runtime.

### Crucial exam rules
- **Idle time is exempt (`$0.00`):** sessions paused waiting on human input or async callbacks do NOT tick the `$0.08/hr` meter.
- **Prompt caching carries over** identically inside Managed Agents sessions.
- **Batch API 50% discounts, Fast Mode, and data-residency pricing do NOT carry over** to Managed Agents sessions.

### Bounded vs runaway session (`claude-sonnet-5-5`)
- **Bounded (15 turns, 25k cached prefix, 2k dynamic, 600 out, 20m active):** `$0.247` tokens + `$0.027` runtime = **`$0.274` total**.
- **Runaway (90 turns, uncached, 6k dynamic tool logs, 900 out, 2h active):** `$6.402` tokens + `$0.160` runtime = **`$6.562` total** (~24x higher; tokens account for **>97%** of the bill!).

### Four mandatory Managed Agents controls
1. Place prompt-cache breakpoints on stable system instructions and environment context.
2. Prune verbose tool output and cap `max_tokens`.
3. Enforce maximum turn counts (`max_turns`).
4. Enforce active session timeouts and hard workspace spend limits.

## 5. Exam anchors (Domain 5, Skill 3)
1. **Diagnose the dominant cost driver first** from usage logs (oversized model tier, uncached repeated input prefixes, synchronous billing for offline jobs, or uncapped output/thinking tokens).
2. **Compaction protects budget:** keep `claude-haiku-5-5` threads under 100K tokens to prevent the 5x rate step-up (`$0.10/$0.50` -> `$0.50/$2.50`).
3. **Never propose Batch API for live Managed Agents sessions:** Batch discounts do not carry over; bound tokens, turns, timeouts, and caching instead.
