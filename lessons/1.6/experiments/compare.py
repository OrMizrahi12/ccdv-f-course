import time
import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()

TASK = (
    "Write one multiple-choice quiz question about HTTP status codes: "
    "four options, mark the answer, one-line explanation."
)

# Dollars per million tokens (input, output) - checked 2026-12-02
PRICES = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-opus-5-5": (4.00, 20.00),
    "claude-haiku-4-5-20251001": (1.00, 5.00),
}

print(f"{'MODEL':26} {'TIME':>6} {'IN':>5} {'OUT':>5} {'COST':>9}")
print("-" * 56)
for model, (price_in, price_out) in PRICES.items():
    start = time.perf_counter()
    message = client.messages.create(
        model=model,
        max_tokens=800,
        messages=[{"role": "user", "content": TASK}],
    )
    seconds = time.perf_counter() - start
    u = message.usage
    cost = (u.input_tokens * price_in + u.output_tokens * price_out) / 1_000_000
    text = next(b.text for b in message.content if b.type == "text")
    qline = next((ln for ln in text.splitlines() if "?" in ln), text.splitlines()[0])
    qline = qline.replace("**", "").removeprefix("Question:").strip()
    print(f"{model:26} {seconds:5.2f}s {u.input_tokens:5} {u.output_tokens:5}  ${cost:.5f}")
    print(f"  -> {qline[:74]}")
