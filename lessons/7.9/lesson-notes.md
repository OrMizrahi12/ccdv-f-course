# Lesson 7.9 Notes: Layered and rolling prompt cache breakpoints

- **Exam mapping:** CCDV-F v1.1 · Domain 5 — Model Selection and Optimization (12%), Skill 3: Cost Diagnosis and Optimization (**Official Sample Question 2**); Domain 2 (20%)
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, `claude-haiku-5-5`

## 1. Exact prefix matching & breakpoint rules

Anthropic's prompt cache matches strictly from **byte zero** up to each `cache_control` breakpoint in fixed prefix order:
1. **`tools`** (tool definitions)
2. **`system`** (system instructions)
3. **`messages`** (conversation turns / per-tenant documents)

Key rules tested on CCDV-F:
- You may place up to **4 `cache_control` breakpoints** per request.
- Every cached prefix must meet the model's **minimum cacheable token threshold** (prefixes below the minimum are silently ignored by the cache).
- Any dynamic text placed **before** a breakpoint invalidates the entire prefix from that point onward.

## 2. Official Sample Question 2 solved live (`experiments/layered_cache_demo.py`)

**Scenario:** A document-review service sends every request with a static multi-thousand-token system prompt + tool definitions, followed by a per-customer policy handbook updated a few times daily, followed by the user's question — with a **single `cache_control` breakpoint after the user's question**.

### Live `claude-haiku-5-5` API results
| Call | Input | Cache Write | Cache Read | Cache Hit |
|---|---:|---:|---:|---:|
| `BAD single-after-Q T1` | `4` | `9,114` | `0` | **`0.0%`** |
| `BAD single-after-Q T2` | `4` | `9,117` | `0` | **`0.0%`** |
| `L1+L2 Tenant A T1` | `20` | `9,102` | `0` | `0.0%` (warm) |
| `L1+L2+L3 Rolling A T2` | `21` | `22` | `9,102` | **`99.5%`** |
| `L1 hit + L2 write B T1` | `18` | `3,510` | `5,781` | **`62.1%`** |

### Why Option B wins on Sample Question 2
- **Option B (Correct):** Place Breakpoint 1 after static `tools + system` and Breakpoint 2 after the per-customer policy document — cuts input spend by **+87.6%** with zero behavior change.
- **Option A (Wrong):** Extending TTL on the broken trailing breakpoint still gets **0% hits** because each user question is unique.
- **Option C (Wrong):** Switching to a smaller model tier alters model quality/behavior.
- **Option D (Wrong):** Trimming the prompt gives small savings while risking behavior drift.

## 3. Three-layer + rolling breakpoint architecture

1. **Layer 1 (`sys_l1`):** `cache_control: {"type": "ephemeral"}` on the static system prompt (locks in `tools + system` across ALL tenants -> `62.1%` hit immediately when Tenant Beta arrives).
2. **Layer 2 (`TENANT_A` / `TENANT_B`):** breakpoint on the per-tenant handbook block inside the first user message (shared across all queries for that tenant).
3. **Layer 3 (Rolling breakpoint):** advance a breakpoint onto the **latest completed assistant turn** on every turn in a multi-turn conversation so Turn 2, Turn 3, ..., Turn N read prior history at **0.10x** (`99.5%` hit on Turn 2).

## 4. Quantified daily savings & 5-minute vs 1-hour TTL (`experiments/ttl_savings_calc.py`)

### Sample Question 2 daily input cost (10,000 reqs/day, 20 tenants, $3/Mtok base)
| Architecture | Daily Input Spend | Savings vs Uncached |
|---|---:|---:|
| Uncached baseline | `$276.00/day` | `+0.0%` |
| Bad single breakpoint after question | `$345.00/day` | **`-25.0%` (worse!)** |
| **3-Layer breakpoints** | **`$34.31/day`** | **`+87.6%`** |

### 5-minute TTL vs 1-hour TTL (10 turns, 20K-token prefix)
| Cache TTL | Write Multiplier | Read Multiplier | Fast Chat (1.5-min pause) | Human Review (9-min pause) |
|---|---:|---:|---:|---:|
| **5-minute default** (`ephemeral`) | `1.25x` | `0.10x` (90% off) | **`$0.129` (Winner)** | `$0.750` (expires every turn) |
| **1-hour extended** (`ttl: "1h"`) | `2.00x` | `0.10x` (90% off) | `$0.174` | **`$0.174` (Winner, -76.8%)** |

## 5. Exam anchors (Domain 5, Skill 3)
1. Never place a cache breakpoint **after** per-request dynamic input (user query, timestamp, request ID) — it forces 1.25x writes with 0% reads (`+25%` cost penalty).
2. Separate breakpoints by **change cadence**: static `tools + system` -> per-tenant context -> rolling conversation turn.
3. Keep the **5-minute TTL** when requests arrive faster than every 5 minutes (every hit refreshes the timer!); upgrade to **`ttl: "1h"`** only when real gaps (such as human review pauses) exceed 5 minutes.
