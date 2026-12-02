import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

print(f"{'MODEL ID':27} {'LINE':7} {'STATUS':8} {'IN TOK':>9} {'OUT TOK':>8}")
print("-" * 64)
for model in client.models.list(limit=20):
    print(
        f"{model.id:27} {str(model.line):7} {str(model.lifecycle):8} "
        f"{model.max_input_tokens:>9,} {model.max_tokens:>8,}"
    )

alias = client.models.retrieve("claude-haiku-4-5")
print(f"\nAlias claude-haiku-4-5 -> {alias.id} ({alias.lifecycle})")

message = client.messages.create(
    model="claude-haiku-4-5",
    max_tokens=20,
    messages=[{"role": "user", "content": "Say hi."}],
)
print("Answered by:", message.model)
