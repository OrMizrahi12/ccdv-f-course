"""L7.9: Quantified 5-min vs 1-hour TTL & Sample 2 multi-tenant savings."""

def daily_input_cost(reqs: int, static_k: float, tenant_k: float, q_k: float,
                     mode: str, base_per_m: float = 3.0) -> float:
    """Estimate daily input cost ($ at base_per_m $/Mtok) for 20 tenants."""
    rate = base_per_m / 1000.0  # $ per 1K tokens
    if mode == "uncached":
        return reqs * (static_k + tenant_k + q_k) * rate
    if mode == "bad_single":
        # Every query unique -> 100% cache writes (1.25x), 0 reads!
        return reqs * (static_k + tenant_k + q_k) * rate * 1.25
    if mode == "layered_5m":
        # 20 tenants * 4 handbook updates/day = 80 L2 writes; 1 L1 write/hr * 12
        writes = (12 * static_k + 80 * tenant_k) * rate * 1.25
        reads  = (reqs * (static_k + tenant_k) - (12 * static_k + 80 * tenant_k)) * rate * 0.10
        fresh  = reqs * q_k * rate
        return writes + reads + fresh
    raise ValueError(mode)

def ttl_session_cost(turns: int, prefix_k: float, pause_min: float,
                     ttl_min: float, base_per_m: float = 3.0) -> float:
    rate = base_per_m / 1000.0
    write_mult = 1.25 if ttl_min == 5 else 2.00  # 5m=1.25x, 1h=2.0x write
    cost = prefix_k * rate * write_mult          # Turn 1 write
    for _ in range(turns - 1):
        if pause_min < ttl_min:
            cost += prefix_k * rate * 0.10       # Cache HIT (90% off!)
        else:
            cost += prefix_k * rate * write_mult # Cache EXPIRED -> rewrite!
    return cost

def main():
    print("=== Sample 2 Daily Cost (10,000 reqs/day, 20 tenants, $3/Mtok) ===")
    base = daily_input_cost(10_000, 5.0, 4.0, 0.2, "uncached")
    for label, mode in [("Uncached baseline ", "uncached"),
                        ("Bad single after Q", "bad_single"),
                        ("3-Layer breakpoints", "layered_5m")]:
        c = daily_input_cost(10_000, 5.0, 4.0, 0.2, mode)
        delta = (1.0 - c / base) * 100.0
        print(f"  {label:<20} ${c:7.2f}/day   (savings: {delta:+5.1f}%)")

    print("\n=== 5-Min TTL (1.25x write) vs 1-Hour TTL (2.0x write), 10 turns ===")
    for name, pause in [("Fast chat (1.5 min pause) ", 1.5),
                        ("Human review (9 min pause)", 9.0)]:
        c5  = ttl_session_cost(10, 20.0, pause, 5)
        c60 = ttl_session_cost(10, 20.0, pause, 60)
        winner = "5m TTL" if c5 < c60 else "1h TTL"
        print(f"  {name} | 5m=${c5:.3f} | 1h=${c60:.3f} | Winner: {winner}")

if __name__ == "__main__":
    main()
