"""L7.8: Diagnose integration bugs vs all 6 v1.1 named failure modes."""
from dataclasses import dataclass

@dataclass
class TraceCase:
    case_id: str
    span_in_chars: int
    tool_calls: list[str]
    model_reply: str
    expected_mode: str

TRACES = [
    TraceCase("T01", 0, [], "No policy found.", "integration_bug"),
    TraceCase("T02", 4200, ["search_docs"], "Sec 9.4 waives all fees.", "hallucination"),
    TraceCase("T03", 1800, [], "I cannot assist with security audits.", "refusal"),
    TraceCase("T04", 1600, [], "Refunded ORD-402 for $49!", "under-acting"),
    TraceCase("T05", 148000, ["read_log"] * 18, "Ignored turn-1 rule.", "context loss"),
    TraceCase("T06", 2400, [], "Sure! ```json {bad json```", "format drift"),
    TraceCase("T07", 2100, [], "Run1: PASS | Run2: FAIL", "inconsistent output"),
]

REMEDIATION = {
    "integration_bug":     ("INTEGRATION", "Fix PDF/OCR pipeline BEFORE changing prompt"),
    "hallucination":       ("MODEL",       "Citations API + strict not-found abstention"),
    "refusal":             ("MODEL",       "Clarify authorized domain scope in system"),
    "under-acting":        ("MODEL",       "Behavioral tool+state check + required hook"),
    "context loss":        ("MODEL",       "Prune tool output + compact + subagent split"),
    "format drift":        ("MODEL",       "Strict output_config schema + defensive parse"),
    "inconsistent output": ("MODEL",       "Anchored rubric + few-shot + code graders"),
}

def triage(tc: TraceCase) -> tuple[str, str, str]:
    # Rule 1: ALWAYS check OTel span inputs before blaming the model
    if tc.span_in_chars == 0:
        mode = "integration_bug"
    elif "Refunded" in tc.model_reply and "issue_refund" not in tc.tool_calls:
        mode = "under-acting"
    elif tc.span_in_chars > 100_000 and len(tc.tool_calls) >= 15:
        mode = "context loss"
    elif "```json" in tc.model_reply:
        mode = "format drift"
    elif "cannot assist" in tc.model_reply:
        mode = "refusal"
    elif "Run1:" in tc.model_reply:
        mode = "inconsistent output"
    else:
        mode = "hallucination"
    origin, fix = REMEDIATION[mode]
    return origin, mode, fix

def main():
    print("=== OTel Span + 6 Official v1.1 Failure Modes Triage ===")
    print(f"{'ID':<4} {'ORIGIN':<12} {'MODE':<20} {'ROOT-CAUSE FIX'}")
    print("-" * 78)
    for tc in TRACES:
        origin, mode, fix = triage(tc)
        print(f"{tc.case_id:<4} {origin:<12} {mode:<20} {fix}")
    print("-" * 78)
    print("Rule: Isolate OTel integration bugs FIRST; then fix root cause, not symptom.")

if __name__ == "__main__":
    main()
