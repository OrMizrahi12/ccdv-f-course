"""L7.8: LLM-as-judge calibration, Cohen kappa, false-pass rate & order swap."""

def metrics(human: list[str], judge: list[str]) -> tuple[float, float, float]:
    n = len(human)
    gg = sum(h == "good" and j == "good" for h, j in zip(human, judge))
    gb = sum(h == "good" and j == "bad"  for h, j in zip(human, judge))
    bg = sum(h == "bad"  and j == "good" for h, j in zip(human, judge))
    bb = sum(h == "bad"  and j == "bad"  for h, j in zip(human, judge))
    acc = (gg + bb) / n
    pe = ((gg + gb) * (gg + bg) + (bg + bb) * (gb + bb)) / (n * n)
    kappa = 0.0 if pe == 1.0 else (acc - pe) / (1.0 - pe)
    fpr = bg / max(1, (bg + bb))  # bad items wrongly passed
    return acc, kappa, fpr

def swap_check(pairs: list[tuple[str, str, str]]) -> None:
    print("\n=== Position-Bias Order-Swap Audit (A/B vs B/A) ===")
    for cid, pick_ab, pick_ba in pairs:
        consistent = (pick_ab == pick_ba)
        verdict = f"STABLE ({pick_ab})" if consistent else "POSITION_BIAS -> TIE/REVIEW"
        print(f"  {cid}: (A,B)->{pick_ab} | (B,A)->{pick_ba}  ==>  {verdict}")

def main():
    # Imbalanced held-out golden set: 18 good, 2 bad (90% / 10%)
    golden = ["good"] * 18 + ["bad"] * 2
    rubber_stamp = ["good"] * 20
    calibrated   = ["good"] * 17 + ["bad"] + ["bad", "bad"]

    print("=== Held-Out Golden Calibration (18 good, 2 bad) ===")
    for name, preds in [("Rubber-stamp judge", rubber_stamp),
                        ("Calibrated judge  ", calibrated)]:
        acc, k, fpr = metrics(golden, preds)
        print(f"  {name} | Acc={acc:5.1%} | Kappa={k:5.2f} | False-Pass={fpr:5.1%}")

    swap_check([
        ("Pair-1", "Resp-A", "Resp-A"),
        ("Pair-2", "Resp-A", "Resp-B"),   # Always picked slot 1!
        ("Pair-3", "Resp-B", "Resp-B"),
    ])
    print("\nBias guards: order-swap (position), anchored rubric (verbosity), cross-model (self).")

if __name__ == "__main__":
    main()
