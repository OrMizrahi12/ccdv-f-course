"""L7.6: Late-2026 Claude 5.5 tiers, BudgetGuard, Caching/Batch, Managed Agents."""
import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(
    default_headers={"anthropic-version": "2026-10-21"}
)
MODEL = "claude-haiku-5-5"

# USD per 1M tokens (Claude 5.5 tiers, checked Dec 2026)
RATES = {
    "claude-haiku-5-5":  {"in": 0.10, "out": 0.50, "cache_r": 0.10},
    "claude-sonnet-5-5": {"in": 2.00, "out": 10.00, "cache_r": 0.05},
    "claude-opus-5-5":   {"in": 4.00, "out": 20.00, "cache_r": 0.05},
}
MANAGED_SESSION_HR = 0.08  # Active session-hour fee (idle time = $0.00)


class BudgetGuard:
    def __init__(self, cap_usd: float, max_tokens: int):
        self.cap_usd = cap_usd
        self.max_tokens = max_tokens
        self.spent_usd = 0.0

    def reserve_ok(self, model: str, est_in: int) -> bool:
        r = RATES[model]
        worst = (est_in * r["in"] + self.max_tokens * r["out"]) / 1e6
        return (self.spent_usd + worst) <= self.cap_usd

    def record(self, model: str, in_tok: int, out_tok: int) -> float:
        r = RATES[model]
        cost = (in_tok * r["in"] + out_tok * r["out"]) / 1e6
        self.spent_usd += cost
        return cost


print("=== 1. LIVE METERING & BUDGET GUARD (claude-haiku-5-5) ===")
guard = BudgetGuard(cap_usd=0.00009, max_tokens=120)
prompts = [
    "Name 2 prompt caching benefits in 12 words.",
    "Name 2 Batch API tradeoffs in 12 words.",
    "Name 2 Managed Agents cost controls in 12 words.",
]
for i, text in enumerate(prompts, 1):
    if not guard.reserve_ok(MODEL, est_in=40):
        print(f"  Req {i}: BLOCKED (worst-case would exceed ${guard.cap_usd:.5f} cap)")
        continue
    resp = client.messages.create(
        model=MODEL, max_tokens=guard.max_tokens, thinking={"type": "disabled"},
        messages=[{"role": "user", "content": text}],
    )
    u = resp.usage
    c = guard.record(MODEL, u.input_tokens, u.output_tokens)
    print(f"  Req {i}: OK  in={u.input_tokens:3d}  out={u.output_tokens:3d}  "
          f"cost=${c:.6f}  total=${guard.spent_usd:.6f}")

print("\n=== 2. 10,000 REQ/DAY COST PROJECTION (4k in, 500 out, 80% static) ===")
N, IN_T, OUT_T, STATIC = 10_000, 4_000, 500, 0.80
for name, r in RATES.items():
    raw = N * (IN_T * r["in"] + OUT_T * r["out"]) / 1e6
    cached_in = IN_T * (1 - STATIC) + IN_T * STATIC * r["cache_r"]
    cached = N * (cached_in * r["in"] + OUT_T * r["out"]) / 1e6
    batch = raw * 0.50
    both = cached * 0.50
    print(f"  {name:<18} | Raw ${raw:6.2f} | Cache ${cached:6.2f} "
          f"| Batch ${batch:6.2f} | Both ${both:5.2f}")

print("\n=== 3. MANAGED AGENTS SESSION COST (Sonnet 5.5 + $0.08/active hr) ===")
# Prompt caching applies; Batch 50% discount does NOT carry over.
def ma_cost(turns, static_tok, dyn_tok, out_tok, active_min, cached=True):
    r = RATES["claude-sonnet-5-5"]
    read_mult = r["cache_r"] if cached else 1.0
    in_cost = (static_tok * 1.25 + (turns - 1) * static_tok * read_mult
               + turns * dyn_tok) * r["in"] / 1e6
    out_cost = turns * out_tok * r["out"] / 1e6
    runtime = (active_min / 60.0) * MANAGED_SESSION_HR
    return in_cost + out_cost, runtime

tok_b, run_b = ma_cost(15, 25_000, 2_000, 600, active_min=20, cached=True)
tok_r, run_r = ma_cost(90, 25_000, 6_000, 900, active_min=120, cached=False)
print(f"  Bounded (15 turns, cached, 20m active):  "
      f"tokens=${tok_b:5.3f} + runtime=${run_b:.3f} = ${tok_b+run_b:.3f}")
print(f"  Runaway (90 turns, uncached, 2h active): "
      f"tokens=${tok_r:5.3f} + runtime=${run_r:.3f} = ${tok_r+run_r:.3f}")
print("  Controls: max_tokens + max_turns + session timeout + workspace spend cap")
