"""L7.9: Official Sample 2 - Bad single vs 3-layer static+tenant+rolling cache."""
import time
import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(default_headers={"anthropic-version": "2026-10-21"})
MODEL = "claude-haiku-5-5"
CACHE = {"type": "ephemeral"}
TAG = f"run-{int(time.time()) % 10000}"

TOOLS = [{
    "name": "lookup_policy",
    "description": "Look up clause IDs in a tenant compliance handbook.",
    "input_schema": {
        "type": "object",
        "properties": {"clause": {"type": "string"}},
        "required": ["clause"],
    },
}]
SYS_STATIC = (
    f"[{TAG}] Compliance engine rules. "
    + ("Cite clause IDs verbatim; answer not found if absent. " * 260)
)
TENANT_A = f"[{TAG}] Tenant Alpha Handbook. " + ("Refunds require VP sign-off within 14 days. " * 190)
TENANT_B = f"[{TAG}] Tenant Beta Handbook. "  + ("Refunds require CFO sign-off within 30 days. " * 190)

def show(label: str, r) -> None:
    u = r.usage
    tot = u.input_tokens + u.cache_creation_input_tokens + u.cache_read_input_tokens
    pct = 100.0 * u.cache_read_input_tokens / max(1, tot)
    print(f"{label:<26} in={u.input_tokens:<4} write={u.cache_creation_input_tokens:<6} "
          f"read={u.cache_read_input_tokens:<6} hit={pct:5.1f}%")

def first_text(r) -> str:
    return next((b.text for b in r.content if b.type == "text"), "14 days.")

def main():
    print(f"=== Live Prompt Cache Lab ({MODEL}, 2026-10-21) ===")
    # 1. Sample 2 ANTI-PATTERN: single breakpoint AFTER changing user question
    for i, q in enumerate(["What is the refund window?", "Who signs off on refunds?"], 1):
        r = client.messages.create(
            model=MODEL, max_tokens=40, tools=TOOLS, system=SYS_STATIC,
            messages=[{"role": "user", "content": [
                {"type": "text", "text": TENANT_A + "\nQuestion: " + q, "cache_control": CACHE}
            ]}],
        )
        show(f"BAD single-after-Q  T{i}", r)

    # 2. FIX: Layer 1 (tools+system) + Layer 2 (tenant doc) + Layer 3 (rolling)
    sys_l1 = [{"type": "text", "text": SYS_STATIC, "cache_control": CACHE}]
    msgs = [{"role": "user", "content": [
        {"type": "text", "text": TENANT_A, "cache_control": CACHE},
        {"type": "text", "text": "What is the refund window? Reply in 5 words."},
    ]}]
    r1 = client.messages.create(model=MODEL, max_tokens=40, tools=TOOLS, system=sys_l1, messages=msgs)
    show("L1+L2 Tenant A      T1", r1)

    # Layer 3 rolling breakpoint advances onto latest completed turn
    msgs.append({"role": "assistant", "content": [
        {"type": "text", "text": first_text(r1), "cache_control": CACHE}
    ]})
    msgs.append({"role": "user", "content": "Who signs off? Reply in 5 words."})
    r2 = client.messages.create(model=MODEL, max_tokens=40, tools=TOOLS, system=sys_l1, messages=msgs)
    show("L1+L2+L3 Rolling A  T2", r2)

    # Tenant B switches handbook -> STILL reads Layer 1 static prefix!
    r3 = client.messages.create(
        model=MODEL, max_tokens=40, tools=TOOLS, system=sys_l1,
        messages=[{"role": "user", "content": [
            {"type": "text", "text": TENANT_B, "cache_control": CACHE},
            {"type": "text", "text": "What is Beta refund window? 5 words."},
        ]}],
    )
    show("L1 hit + L2 write B T1", r3)

if __name__ == "__main__":
    main()
