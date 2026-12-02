"""Full-corpus + prompt caching vs Retrieval (RAG) decision calculator.

Reference tier: Sonnet 5.5 ($2.00/M input, 1.25x cache write, 0.05x cache read).
"""

INPUT_PER_M = 2.00
WRITE_MULT = 1.25
READ_MULT = 0.05
FULL_CONTEXT_THRESHOLD = 200_000
RAG_TOP_K_TOKENS = 6_000

SCENARIOS = [
    ("Handbook (stable)",     85_000, 500,   1),
    ("Inventory (volatile)", 160_000,  30, 720),
    ("Archive (2.4M tok)", 2_400_000, 500,   1),
]

print(f"{'Scenario':21} {'Corpus':>9} {'Cache/1k':>9} {'RAG/1k':>8}  Decision")
print("-" * 74)

for name, tokens, q_per_hr, updates_per_day in SCENARIOS:
    q_day = q_per_hr * 24
    writes = max(updates_per_day, 24)
    w_cost = (tokens / 1e6) * INPUT_PER_M * WRITE_MULT * writes
    r_cost = (tokens / 1e6) * INPUT_PER_M * READ_MULT * q_day
    full_1k = ((w_cost + r_cost) / q_day) * 1000
    rag_1k = (RAG_TOP_K_TOKENS / 1e6) * INPUT_PER_M * 1000

    if tokens > FULL_CONTEXT_THRESHOLD:
        decision = "RAG (>200k)"
    elif full_1k > rag_1k:
        decision = "RAG (volatile)"
    else:
        decision = "Full + cache"

    print(f"{name:21} {tokens:9,} ${full_1k:8.2f} ${rag_1k:7.2f}  {decision}")
