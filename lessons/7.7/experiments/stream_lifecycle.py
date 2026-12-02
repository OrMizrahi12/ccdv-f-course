"""L7.7: Official Sample 1 - SSE streaming lifecycle (buggy vs fixed)."""
import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(
    default_headers={"anthropic-version": "2026-10-21"}
)
MODEL = "claude-haiku-5-5"

ORDER_TOOL = {
    "name": "get_order_status",
    "description": "Look up a customer order by alphanumeric order_id.",
    "input_schema": {
        "type": "object",
        "properties": {"order_id": {"type": "string"}},
        "required": ["order_id"],
    },
}


def run_buggy(stream):
    """DEFECT: exits on first content_block_stop; never reads message_delta."""
    text, blocks_seen = [], 0
    for ev in stream:
        if ev.type == "content_block_start":
            blocks_seen += 1
        elif ev.type == "content_block_delta" and ev.delta.type == "text_delta":
            text.append(ev.delta.text)
        elif ev.type == "content_block_stop":
            break  # BUG: stops after 1st block; misses stop_reason & extra blocks
    return "".join(text), blocks_seen, "assumed_complete"


def run_fixed(stream):
    """FIX: wait for message_stop and read stop_reason + usage from message_delta."""
    events, text, tool_calls, stop_reason, out_tok = [], [], [], None, 0
    for ev in stream:
        if ev.type not in events or ev.type in ("content_block_start", "content_block_stop"):
            events.append(ev.type)
        if ev.type == "content_block_start" and ev.content_block.type == "tool_use":
            tool_calls.append(ev.content_block.name)
        elif ev.type == "content_block_delta" and ev.delta.type == "text_delta":
            text.append(ev.delta.text)
        elif ev.type == "message_delta":
            stop_reason = ev.delta.stop_reason
            out_tok = ev.usage.output_tokens
        elif ev.type == "message_stop":
            break
    status = "TRUNCATED" if stop_reason == "max_tokens" else "COMPLETE"
    return "".join(text), tool_calls, stop_reason, out_tok, status, events


print("=== 1. SAMPLE 1 BUG: TRUNCATION AT max_tokens (stop_reason hidden) ===")
q1 = "Explain the 4 steps of TLS handshake in full detail with examples."
s1 = client.messages.create(
    model=MODEL, max_tokens=28, stream=True, thinking={"type": "disabled"},
    messages=[{"role": "user", "content": q1}],
)
b_txt, b_n, b_st = run_buggy(s1)
print(f"  BUGGY -> status={b_st} | blocks={b_n} | tail=...{b_txt[-34:]!r}")

s2 = client.messages.create(
    model=MODEL, max_tokens=28, stream=True, thinking={"type": "disabled"},
    messages=[{"role": "user", "content": q1}],
)
f_txt, _, f_sr, f_out, f_st, f_ev = run_fixed(s2)
print(f"  FIXED -> status={f_st} | stop_reason={f_sr} | out_tok={f_out}")
print("  EVENTS-> " + " -> ".join(f_ev))

print("\n=== 2. MULTI-BLOCK STREAM: TEXT + tool_use (block 2 dropped by buggy) ===")
q2 = "Say checking order ORD-402 in one short line, then call get_order_status."
s3 = client.messages.create(
    model=MODEL, max_tokens=160, stream=True, tools=[ORDER_TOOL],
    thinking={"type": "disabled"},
    messages=[{"role": "user", "content": q2}],
)
b2_txt, b2_n, b2_st = run_buggy(s3)
print(f"  BUGGY -> blocks_seen={b2_n} | tools_captured=[] (dropped block 2!)")

s4 = client.messages.create(
    model=MODEL, max_tokens=160, stream=True, tools=[ORDER_TOOL],
    thinking={"type": "disabled"},
    messages=[{"role": "user", "content": q2}],
)
f2_txt, f2_tools, f2_sr, f2_out, _, _ = run_fixed(s4)
print(f"  FIXED -> tools_captured={f2_tools} | stop_reason={f2_sr} | out_tok={f2_out}")
