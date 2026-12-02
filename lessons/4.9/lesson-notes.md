# Lesson 4.9: Module 4 Exam Traps and Recap

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · Domain 1: Agents and Workflows (17%, ~10 of 60 scored items) + Domain 6: Prompt and Context Engineering (15%).

Companion one-page sheet: [module-4-cheatsheet.md](./module-4-cheatsheet.md)

## The Four Module 4 Exam Traps

1. **Trap 1 — "Make It an Agent"**
   - **Distractor sound:** *"Use an autonomous multi-agent swarm for a fixed three-step audit pipeline"* or *"Parallel subagents reduce total token cost."*
   - **Exam fix:** Single agents consume ~4× chat tokens and multi-agent systems ~15× chat tokens; parallel subagents buy wall-clock speed and isolation, not lower bills. Start with deterministic workflow patterns (chaining, routing, sectioning/voting, orchestrator-workers, evaluator-optimizer). Match compliance: custom loop or Claude Agent SDK in your VPC for ZDR/HIPAA; Managed Agents (Cloud, Amazon Bedrock, or self-hosted sandboxes) for long-running async jobs when ZDR/HIPAA is not required.

2. **Trap 2 — "Bigger Context Fixes Drift"**
   - **Distractor sound:** *"Keep the entire 180k raw transcript intact so Claude never misses a detail."*
   - **Exam fix:** Raw tool dumps cause context rot and multiply per-turn spend. Use deliberate pruning (knowing pruning invalidates prompt cache from that edit onward), focused compaction of older turns, and fresh contexts with clean handoff artifacts across phases. Keep stable corpora under ~200k tokens cached in context; switch to hybrid BM25 + embedding retrieval returning `search_result` blocks for large or rapidly changing corpora.

3. **Trap 3 — "Ask It Nicely" (Execution Trace Loop Termination)**
   - **Distractor sound:** *"Add 'stop after 10 turns and $5' to `system`"* or *"Use `task_budget` as a hard cutoff."*
   - **Exam fix:** Prompt instructions are advisory and `task_budget` is a soft pacing hint. Enforce `MAX_ITERATIONS`, pre-request worst-case dollar reservations, duplicate `(tool, args)` and empty-retry cycle detection, explicit `stop_reason` (`refusal`, `pause_turn`) handling, and human approval gates placed AFTER code checks and right BEFORE irreversible actions.

4. **Trap 4 — "Share Everything" (Subagent & Memory Isolation)**
   - **Distractor sound:** *"Append all worker tool calls to the supervisor's `messages` list"* or *"Store every user's notes in a single global `/memories` folder."*
   - **Exam fix:** Give every subagent an isolated context, least-privilege read-only tools, and a compact 1–2k token return schema. Canonicalize and strictly scope `/memories` paths per authenticated tenant with size caps and TTLs; keep PR-reviewed repository standards in git `CLAUDE.md`.

## Next Step
Complete the Module 4 Quiz (`Q4`) and move into Module 5: Claude Code and the Agent SDK (Domain 3 — 8%).
