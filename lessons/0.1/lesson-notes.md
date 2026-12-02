# Lesson 0.1 Notes: How CCDV-F Works (Version 1.1 — Effective December 7, 2026)

## Official Exam Snapshot (Section 4)
| Setting | Official v1.1 Value |
|---|---|
| Credential | Claude Certified Developer – Foundations (`CCDV-F`) |
| Blueprint Effective Date | Version 1.1 · December 7, 2026 |
| Total Items | **70 items**: **60 scored** + **10 unscored** (unscored items are unmarked and do not affect your score) |
| Item Format | Scenario-based multiple choice (multi-select stems state exact number of options to select) |
| Time Limit | **120 minutes** (~102.9 s / ~1:43 per item; ~1:38/item with a 5-minute review buffer) |
| Passing Score | **720** scaled score on a **100–1,000** criterion-referenced scale (not curved) |
| Fee & Validity | **$125 USD** per attempt · **12 months** validity |
| Renewal | Free, non-proctored assessment via Anthropic Partner Academy while credential is active |
| Cancel / Reschedule Cutoffs | **OnVUE online:** 1 hour before start · **Test center:** 48 hours before appointment |
| Retake Cooldowns | **14 days** after attempt 1 · **30 days** after attempt 2 · **90 days** after attempt 3 (cap: **4 attempts / 12 months**) |
| Score Report | Pass/fail + scaled score (100–1,000) + diagnostic percent-correct by domain (pass/fail depends solely on total scaled score) |

## Official 8-Domain, 24-Skill Blueprint (Section 5 — Domain-Level Weights Only)
| Rank | Domain | Weight | Est. Scored Items (`weight × 60`) |
|---|---|---:|---:|
| 1 | Domain 2: Applications and Integration | **20%** | ~12.0 |
| 2 | Domain 1: Agents and Workflows | **17%** | ~10.2 |
| 3 | Domain 6: Prompt and Context Engineering | **15%** | ~9.0 |
| 4 | Domain 5: Model Selection and Optimization | **12%** | ~7.2 |
| 5 | Domain 4: Eval, Testing, and Debugging | **10%** | ~6.0 |
| 6 | Domain 8: Tools and MCP | **10%** | ~6.0 |
| 7 | Domain 3: Claude Code | **8%** | ~4.8 |
| 8 | Domain 7: Security and Safety | **8%** | ~4.8 |

- **Top 3 rule:** Domains 2 + 1 + 6 account for **52%** of all scored items.
- **No per-skill weights:** Version 1.1 publishes domain-level percentages only across the **24 official skills**. Any table citing exact per-skill percentages is outdated or invented.

## Hands-On Verification Formula (Python)
```python
weights = [0.20, 0.17, 0.15, 0.12, 0.10, 0.10, 0.08, 0.08]
scored_estimates = [round(w * 60, 1) for w in weights]
seconds_per_item = round(120 * 60 / 70, 1)  # 102.9s (~1m 43s)
```

## Course Study System
- **79 lessons** organized around one companion application (**Quiz Forge**) covering all 8 domains and all 24 official skills.
- **3 full 70-question, 120-minute timed practice exams** (`PE1`–`PE3`).
- **Extra: Full Exam Simulation** — 70 fresh questions with live 1:43 countdown pacing and full option-by-option walkthroughs.
