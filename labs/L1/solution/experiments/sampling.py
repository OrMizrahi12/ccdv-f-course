import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

PROMPT = "Write one quiz question about tokens. Reply with the question only."


def ask(model, **extra):
    kwargs = {}
    if extra:
        kwargs["extra_body"] = extra
    message = client.messages.create(
        model=model,
        max_tokens=60,
        messages=[{"role": "user", "content": PROMPT}],
        **kwargs,
    )
    return message.content[0].text.strip()


print("Haiku 5.5, default sampling (5 runs):")
for i in range(1, 6):
    print(f"  {i}. {ask('claude-haiku-5-5')}")

print("\nSending temperature=0 on API 2026-10-21:")
for model in ["claude-haiku-4-5-20251001", "claude-haiku-5-5"]:
    try:
        print(" ", model, "->", ask(model, temperature=0))
    except anthropic.BadRequestError as error:
        print(f"  {model}: 400 {error.body['error']['message']}")
