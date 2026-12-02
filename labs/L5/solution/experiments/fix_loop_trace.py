import json
from pathlib import Path

# Fixed loop harness: max_iterations cap + (tool, args) dedupe + empty-retry escalation
MAX_ITERATIONS = 5
MAX_EMPTY_RETRIES = 2

QUERIES = ["SSO SAML setup", "SAML SSO config", "enterprise SSO", "SSO SAML setup"]
OUT_PATH = Path("experiments/traces/trace1_loop_fixed.jsonl")

seen = set()
empty_streak = 0
events = []

for turn, q in enumerate(QUERIES, start=1):
    if turn > MAX_ITERATIONS:
        events.append({"turn": turn, "status": "stopped_max_iterations"})
        break
    sig = ("search_docs", json.dumps({"q": q}, sort_keys=True))
    if sig in seen:
        events.append({"turn": turn, "status": "escalated_duplicate_call", "query": q})
        break
    seen.add(sig)
    # Simulated empty search result from missing enterprise SSO doc
    events.append({"turn": turn, "tool": "search_docs", "args": {"q": q}, "result_count": 0, "tokens": 2100 + turn * 900})
    empty_streak += 1
    if empty_streak >= MAX_EMPTY_RETRIES:
        events.append({"turn": turn + 1, "status": "escalated_not_found", "reason": "empty_retry_cap_reached"})
        break

OUT_PATH.write_text("\n".join(json.dumps(e) for e in events) + "\n")
print(f"Wrote guarded trace -> {OUT_PATH} ({len(events)} events, stopped cleanly on turn {events[-1]['turn']})")
for e in events:
    print(" ", json.dumps(e))
