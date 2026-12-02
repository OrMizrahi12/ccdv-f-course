# Lesson 3.7: Module 3 Exam Traps and Recap

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · Domain 8: Tools and MCP (10%, ~6 of 60 scored items) + Domain 2: Applications and Integration (20%).

Companion one-page sheet: [module-3-cheatsheet.md](./module-3-cheatsheet.md)

## The Four Module 3 Exam Traps

1. **Trap 1 — "Faster Means Cheaper"**
   - **Distractor sound:** *"Run 50 parallel threads or switch to streaming to lower your overnight API bill"* or *"Match batch results by array index."*
   - **Exam fix:** Parallel calls and SSE streaming improve wall-clock latency and TTFT, not per-token cost. Use the **Message Batches API** for asynchronous workloads tolerating up to 24 hours (up to 100,000 requests, **50% off** input and output tokens) and join out-of-order outputs by unique `custom_id`.

2. **Trap 2 — "Dump Everything" (v1.1 Tool Design & Official Sample 3)**
   - **Distractor sound:** *"Return the raw 40 KB database record so Claude has full context"* or *"Expose all 50 microservice endpoints upfront."*
   - **Exam fix:** Return minimal shaped JSON with `next_cursor` and `total_count` pagination; write explicit parameter descriptions stating what an identifier IS and IS NOT with a concrete format example (Official Sample 3: `^ORD-[0-9]{5}$`, never a customer name); validate inputs and return `is_error: true` with an actionable recovery hint (`search_orders`); keep 3–5 core tools loaded and use `defer_loading: true` tool search for rare tools.

3. **Trap 3 — "Built-In Reaches Anything"**
   - **Distractor sound:** *"Use built-in `web_fetch` to query an internal VPC database"* or *"Files API `file_id` eliminates input token charges."*
   - **Exam fix:** Built-in server tools run on Anthropic's infrastructure (public URLs only; handle `stop_reason: "pause_turn"`). Use client tools or private MCP servers for private databases, credentials, and human approval gates. Files API `file_id` avoids re-uploading bytes, but content is still billed as input tokens per request and requires application-layer tenant authorization checks.

4. **Trap 4 — "Drop the Loop Contract"**
   - **Distractor sound:** *"Send three separate `user` messages for three parallel `tool_use` blocks"* or *"Strip thinking blocks during a tool loop to save tokens."*
   - **Exam fix:** Execute independent read-only calls concurrently, then send ALL matching `tool_result` blocks together in **ONE `user` message** before any trailing text, matched by `tool_use_id`. Return `is_error: true` with clear recovery hints on failure, preserve thinking blocks and signatures unmodified within a tool-use turn, and write a manual loop whenever human approval or custom branching is needed.

## Next Step
Complete the Module 3 Quiz (`Q3`) and move into Module 4: Multi-Turn Agents and Loops (Domain 1 — 17%).
