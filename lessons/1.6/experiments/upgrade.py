import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

ASK = [{"role": "user", "content": "Write one quiz question about DNS. Question only."}]

print("1. Calling retired model claude-sonnet-4-5 (retired 2026-11-30):")
try:
    client.messages.create(model="claude-sonnet-4-5", max_tokens=50, messages=ASK)
except anthropic.APIStatusError as error:
    print(f"  {error.status_code}  {error.body['error']['message']}")

REQUESTS = {
    "temperature": dict(messages=ASK, extra_body={"temperature": 0.2}),
    "prefill": dict(messages=ASK + [{"role": "assistant", "content": "Question:"}]),
    "migrated": dict(messages=ASK),
}

print("\n2. Migration checks on active models (API 2026-10-21):")
for model in ["claude-haiku-4-5-20251001", "claude-haiku-5-5"]:
    print(f"\n{model}")
    for name, req in REQUESTS.items():
        try:
            msg = client.messages.create(model=model, max_tokens=200, **req)
            text = next(b.text for b in msg.content if b.type == "text")
            print(f"  {name:12} OK   {' '.join(text.split())[:62]}")
        except anthropic.APIStatusError as error:
            print(f"  {name:12} {error.status_code}  {error.body['error']['message']}")
