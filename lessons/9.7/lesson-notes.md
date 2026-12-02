# Lesson 9.7: Module 9 Exam Traps and Recap

**CCDV-F Exam Guide v1.1 (effective December 7, 2026)** · Domain 2: Applications and Integration (20%, ~12 of 60 scored items; 70 total items) and Release Planning (Domain 5, 12%).

Companion one-page sheet: [module-9-cheatsheet.md](./module-9-cheatsheet.md)

## The Four Module 9 Exam Traps

1. **Trap 1 — "Newest Is Safest"**
   - **Distractor sound:** *"Point production at the latest moving alias"* or *"Cut over on Friday afternoon without evals."*
   - **Exam fix:** Pin every artifact that defines a release (git commit SHA, config hash, exact model snapshot ID like `claude-haiku-5-5` or `claude-sonnet-5-5`, immutable versioned prompt files, semver-constrained plugin tags). Check migration guides and tokenizer deltas, run held-out golden regression evals against baseline, roll out via a canary with pre-written rollback thresholds, and keep rollback to one revert.

2. **Trap 2 — "Big Bang"**
   - **Distractor sound:** *"Rewrite the entire legacy service in a single PR without characterization tests."*
   - **Exam fix:** Run discovery (inventory, dependency map, coverage baseline, parity harness), pin existing behavior with characterization tests and prove those tests catch intentional breaks, refine your living rulebook on a small trial slice first, and ship small tested commits with calibrated human review (strictest on auth, payments, and DB changes).

3. **Trap 3 — "Pick by Brand or List Price"**
   - **Distractor sound:** *"Deploy on whichever cloud we already use without checking feature parity or residency."*
   - **Exam fix:** Translate stakeholder asks into numbered functional and infrastructure requirements with real token-count math up front. Check binding constraints first (DPAs, ZDR eligibility, regional inference residency, billing channels, Structured Outputs / Batches / Caching parity), centralize client creation in one platform factory that fails fast at startup on unsupported features, and capture the tradeoff in an ADR.

4. **Trap 4 — "Copy-Paste Reuse"**
   - **Distractor sound:** *"Fork the repo five times"* or *"Put all clients in one shared workspace and separate them via the system prompt."*
   - **Exam fix:** Ship one parameterized accelerator separating shared assets (code, versioned prompts, graders, tests) from per-deployment configuration. Enforce tenant isolation strictly in infrastructure (separate workspaces, scoped API keys, spend caps, data stores, and logs; central coordinators read aggregated status only), and prove portability with a fresh-clone test following only the README.

## Next Step
Complete the Module 9 Quiz (`Q9`) and advance to Module 10: Capstone and Exam Review Sprints.
