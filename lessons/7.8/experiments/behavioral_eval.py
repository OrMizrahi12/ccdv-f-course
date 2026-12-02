"""L7.8: Prose-only grader vs behavioral tool-call + state grader."""

AGENT_RUNS = [
    {
        "run_id": "run_under_acting",
        "reply": "Done! I have refunded $49.00 for order ORD-402.",
        "tool_calls": [],                          # NEVER called tool!
        "db_after": {"ORD-402": "paid"},           # State UNCHANGED!
    },
    {
        "run_id": "run_verified",
        "reply": "Confirmed: refund of $49.00 issued for order ORD-402.",
        "tool_calls": ["get_order", "issue_refund"],
        "db_after": {"ORD-402": "refunded"},       # State MUTATED!
    },
]

def prose_only_grader(run: dict) -> tuple[bool, str]:
    ok = ("refund" in run["reply"].lower()) and ("ORD-402" in run["reply"])
    return ok, "polite text mentions refund & ORD-402"

def behavioral_grader(run: dict) -> tuple[bool, str]:
    errors = []
    if "issue_refund" not in run["tool_calls"]:
        errors.append("MISSING_TOOL:issue_refund")
    if run["db_after"].get("ORD-402") != "refunded":
        errors.append(f"STATE_MISMATCH:{run['db_after'].get('ORD-402')}")
    return (len(errors) == 0), ("verified tool + DB state" if not errors else ", ".join(errors))

def main():
    print("=== Behavioral Eval: Tool Calls & Final System State ===")
    for run in AGENT_RUNS:
        p_ok, p_why = prose_only_grader(run)
        b_ok, b_why = behavioral_grader(run)
        print(f"\n[{run['run_id']}] tools={run['tool_calls']} db={run['db_after']}")
        print(f"  Prose-only grader : {'PASS' if p_ok else 'FAIL':<4} -> {p_why}")
        print(f"  Behavioral grader : {'PASS' if b_ok else 'FAIL':<4} -> {b_why}")
    print("\nTakeaway: Never grade agent tasks on polite prose alone -> check tools + state.")

if __name__ == "__main__":
    main()
