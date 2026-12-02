# Lesson 7.9: Layered and rolling prompt cache breakpoints

Companion files for **CCDV-F v1.1 · Domain 5 (12%), Skill 3: Cost Diagnosis and Optimization (Official Sample Question 2)** & Domain 2 (20%).

## Files
- `lesson-notes.md` — exam study notes covering Anthropic's exact prefix hierarchy (`tools -> system -> messages`), up to 4 cache breakpoints, Official Sample Question 2 walkthrough, 3-layer static + per-tenant + rolling breakpoint architecture, and 5-minute (`1.25x`) vs 1-hour (`2.0x`) TTL cost math.
- `experiments/layered_cache_demo.py` — live Messages API demo on `claude-haiku-5-5` (`anthropic-version: 2026-10-21`) reproducing the broken trailing breakpoint (`0.0%` hit) vs 3-layer caching (`99.5%` rolling hit, `62.1%` cross-tenant hit).
- `experiments/ttl_savings_calc.py` — deterministic calculator proving Sample Question 2 daily savings (`$276.00` -> `$34.31/day`, `+87.6%`) and the 5-minute vs 1-hour TTL crossover on `1.5 min` vs `9 min` pauses.

## Run locally
`ttl_savings_calc.py` runs offline; `layered_cache_demo.py` requires `ANTHROPIC_API_KEY` in `.env` (or your environment) and Python SDK `2.16.0+`:
```bash
python experiments/ttl_savings_calc.py
python experiments/layered_cache_demo.py
```
