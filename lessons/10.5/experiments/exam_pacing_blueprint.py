"""L10.5: CCDV-F v1.1 Exam-Day Pacing, Logistics & 3 Official Samples."""

CHECKPOINTS = [
    ("Q23", "40 min", "80 min left", "Block 1 done (~1:38/item)"),
    ("Q47", "80 min", "40 min left", "Block 2 done (flag tough stems, keep moving)"),
    ("Q70", "114 min", "6 min left", "Final review of flagged items & unanswered check"),
]

SAMPLES = [
    ("Sample 1 (D2)", "B", "message_stop terminal + read stop_reason in message_delta"),
    ("Sample 2 (D5)", "B", "Layered breakpoints: static tools/sys + per-tenant policy"),
    ("Sample 3 (D8)", "B", "Disambiguate order_id + example + ask + structured error"),
]


def main():
    print("=== CCDV-F v1.1 Exam-Day Dashboard (Effective Dec 7, 2026) ===")
    print("Format : 70 items (60 scored + 10 unscored) | 120 min | Pass: 720 / 1000")
    print("Fee/Val: $125 USD | Valid 12 months (free non-proctored renewal on Partner Academy)")
    print("Policy : Cancel/reschedule <=1h OnVUE vs <=48h test center | Retake: 14/30/90d")

    print("\n=== Target Pacing Checkpoints (~1:38/item + 6-min review buffer) ===")
    for q, elapsed, left, note in CHECKPOINTS:
        print(f"  {q:<4} @ {elapsed:<7} ({left:<11}) -> {note}")

    print("\n=== All 3 Official v1.1 Sample Questions (Elimination Key) ===")
    for label, ans, why in SAMPLES:
        print(f"  {label:<14} -> Option {ans} | {why}")


if __name__ == "__main__":
    main()
