# Lesson 4.8: Agent pattern diagnosis from execution traces

Companion files for **CCDV-F v1.1 · Domain 1, Skill 3: Agent Pattern Diagnosis** (reinforcing Domain 6 Context Management).

## Files
- `lesson-notes.md` — concise exam study notes mapping all four JSONL execution trace failure modes to their exact missing agent design patterns.
- `experiments/traces/trace1_loop.jsonl` — broken runaway `search_docs` loop trace.
- `experiments/traces/trace2_subagent.jsonl` — broken subagent context bloat and over-privileged `Edit` trace.
- `experiments/traces/trace3_memory.jsonl` — broken cross-tenant shared & unbounded `/memories/notes.md` trace.
- `experiments/traces/trace4_decay.jsonl` — broken 20-turn uncompacted tool-output context-decay trace.
- `experiments/trace_doctor.py` — automated diagnostic checker validating all four agent pattern guards.
- `experiments/fix_loop_trace.py` — deterministic loop-termination harness generating `experiments/traces/trace1_loop_fixed.jsonl`.

## Run locally
```bash
python experiments/trace_doctor.py
python experiments/fix_loop_trace.py
python experiments/trace_doctor.py experiments/traces/trace1_loop_fixed.jsonl
```
