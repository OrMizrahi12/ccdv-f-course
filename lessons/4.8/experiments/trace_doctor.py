import json
import sys
from pathlib import Path

TRACE_DIR = Path("experiments/traces")

def load_events(path):
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]

def diagnose(path):
    events = load_events(path)
    issues = []

    # 1. Tool-loop termination & cycle detection
    empty_streak, seen_calls = 0, set()
    for e in events:
        if e.get("tool") == "search_docs":
            sig = (e["tool"], json.dumps(e.get("args", {}), sort_keys=True))
            if sig in seen_calls:
                issues.append("LOOP_CYCLE: duplicate (tool, args) call without dedupe")
            seen_calls.add(sig)
            empty_streak = empty_streak + 1 if e.get("result_count", 1) == 0 else 0
            if empty_streak > 2:
                issues.append("LOOP_NO_STOP: >2 empty retries with no escalation cap")

    # 2. Subagent isolation & least-privilege tools
    for e in events:
        if e.get("event") == "spawn_subagent":
            if e.get("passed_tokens", 0) > 12_000:
                issues.append(f"SUBAGENT_BLOAT: dumped {e['passed_tokens']:,} parent tokens")
            if set(e.get("tools", [])) & {"Edit", "Bash"}:
                issues.append("SUBAGENT_PRIVILEGE: write tools granted to reviewer")

    # 3. Memory owner scoping & size cap
    owners_by_path, max_bytes = {}, {}
    for e in events:
        if str(e.get("op", "")).startswith("memory_"):
            p = e["path"]
            owners_by_path.setdefault(p, set()).add(e["tenant"])
            max_bytes[p] = max(max_bytes.get(p, 0), e.get("bytes_total", 0))
    for p, owners in owners_by_path.items():
        if len(owners) > 1:
            issues.append(f"MEMORY_CROSS_TENANT: {p} shared by {sorted(owners)}")
    for p, size in max_bytes.items():
        if size > 32_768:
            issues.append(f"MEMORY_UNBOUNDED: {p} reached {size:,} bytes (cap 32,768)")

    # 4. Context-window decay in long-running sessions
    max_ctx = max((e.get("context_tokens", 0) for e in events), default=0)
    raw_bloat = any(e.get("raw_tool_bytes", 0) > 10_000 and not e.get("compacted") for e in events)
    if max_ctx > 100_000 and raw_bloat:
        issues.append(f"CONTEXT_DECAY: {max_ctx:,} tokens from unpruned raw tool outputs")

    return sorted(set(issues))

def main():
    targets = [Path(a) for a in sys.argv[1:]] or [
        p for p in sorted(TRACE_DIR.glob("trace[1-4]_*.jsonl")) if not p.name.endswith("_fixed.jsonl")
    ]
    print("=== Agent Execution Trace Doctor (CCDV-F Domain 1, Skill 3) ===")
    for path in targets:
        issues = diagnose(path)
        status = "PASS" if not issues else "FAIL"
        print(f"\n[{status}] {path.name}")
        for issue in issues:
            print(f"  - {issue}")
        if not issues:
            print("  - All 4 agent pattern guards satisfied.")

if __name__ == "__main__":
    main()
