# Lesson 10.5 — Exam Strategy: 70-Item Pacing, Official Samples, and Pearson VUE Rules

> **Baseline:** Anthropic **CCDV-F Exam Guide Version 1.1** (Effective December 7, 2026) · API `anthropic-version: 2026-10-21` · Claude Code CLI (`claude -p --model claude-haiku-5-5`).

## 1. Exact CCDV-F Version 1.1 Structure & Scoring Rules

| Parameter | Official v1.1 Specification |
|---|---|
| **Total items** | **70** scenario-based multiple-choice items (**60 scored** + **10 unmarked unscored** pretest items) |
| **Time limit** | **120 minutes** (`~1:43/item` raw ceiling; target **`~1:38/item`**) |
| **Scaled score range** | **100 to 1,000** |
| **Passing cut score** | **720 / 1,000** |
| **Guessing penalty** | **Zero** — never leave any question blank |
| **Score report** | Total scaled score + percent-correct per domain (pass/fail is decided strictly by **total scaled score**) |

### Target Pacing Checkpoints (`~1:38/item` + 6-Minute Review Buffer)

| Checkpoint | Elapsed Time | Time Remaining | Execution Goal |
|---|---|---|---|
| **Q23** | **40 min** | 80 min left | Block 1 complete (`~1:38/item`) |
| **Q47** | **80 min** | 40 min left | Block 2 complete — flag dense multi-turn traces and keep moving |
| **Q70** | **114 min** | **6 min left** | All 70 items answered; final pass on flagged items + unanswered check |

**Key Scoring Takeaways (Official Guide Section 8):**
1. Never waste mental energy trying to spot which 10 items are unscored pretest items — treat every item as live and answer all 70.
2. Because pass/fail is strictly determined by your **total scaled score**, high-weight domains carry outsized leverage: **Domain 2 (20%)**, **Domain 1 (17%)**, **Domain 6 (15%)**, and **Domain 5 (12%)** account for **64%** of the exam.

---

## 2. Pearson VUE Logistics, Scheduling Cutoffs, & Retake Policy

| Policy Area | Official v1.1 Rule |
|---|---|
| **Exam fee** | **$125 USD** |
| **Certification validity** | **12 months** |
| **On-time renewal** | **Free** non-proctored update assessment on the **Anthropic Partner Academy** (letting it lapse requires a full paid retake) |
| **OnVUE online cancel / reschedule** | Up to **1 hour** before your appointment |
| **In-person test center cancel / reschedule** | At least **48 hours** notice (canceling inside 48 hours forfeits the $125 fee) |
| **Photo ID profile name sync** | Match your government photo ID name to your registration profile **at least 24 hours ahead** for test centers (profile sync runs once per day) |
| **Retake waiting periods** | **14 days** after 1st fail -> **30 days** after 2nd fail -> **90 days** after 3rd fail |
| **Attempt cap** | Maximum **4 attempts** per rolling **12 months** |

### Quick Recall Check
If you wake up sick **12 hours** before your exam:
- **In-person test center:** Inside the 48-hour cutoff -> rescheduling forfeits the `$125` fee.
- **OnVUE online proctored:** 11 hours before the 1-hour cutoff -> reschedule free and keep any partner discount.

---

## 3. All 3 Official v1.1 Sample Questions — Distractor Elimination Key

| Sample | Domain | Root Cause | Correct Answer | Why Distractors Fail |
|---|---|---|---|---|
| **Sample 1** | Domain 2 (Streaming) | Support app exits on `content_block_stop` and ignores `stop_reason`, truncating replies mid-sentence | **Option B:** Treat `message_stop` as terminal event + read `stop_reason` from `message_delta` | **A** (raise `max_tokens`) hides truncation; **C** (disable streaming) degrades UX to mask a bug; **D** (retry short replies) treats a deterministic output limit like a transient error |
| **Sample 2** | Domain 5 (Prompt Caching) | Single `cache_control` breakpoint placed after the changing user question -> ~0% cache reads | **Option B:** Layer one breakpoint after static tools + system prompt and a second after the per-customer policy doc | **A** (extend TTL) saves nothing on a never-matched prefix; **C** (smaller model tier) alters answer quality |
| **Sample 3** | Domain 8 (Tools & MCP) | `get_order_status` receives customer names instead of order IDs because its description only says `"Looks up an order"` | **Option B:** Rewrite tool description with alphanumeric ID format, concrete example, ask-when-missing guidance, and structured format error | **A** (generic system note) is weaker than the tool contract; **C** (force `tool_choice`) still passes the wrong argument; **D** (add `get_order_status_by_name`) bloats tools and risks cross-customer data leaks |

> **Golden Rule:** Eliminate band-aids, UX downgrades, and vague prompt hacks — then choose the targeted **root-cause architectural fix**.

---

## 4. Personalized 7-Day Study Plan via Headless `claude -p`

After completing **Practice Exam 1**, plug your 8-domain percentages into `experiments/study_plan_prompt.txt` and rank weak domains strictly by **`weight x gap`**:

```text
Priority = Domain Weight (%) x (100% - Your Domain Score %)
```

Example profile from the lesson:
- **Domain 1** (`17%` weight, `60%` score -> `40`-point gap): `17 x 40 = 680` -> **Days 1–2** (trace diagnosis + 90s stop-condition & handoff drills)
- **Domain 4** (`10%` weight, `50%` score -> `50`-point gap): `10 x 50 = 500` -> **Days 3–4** (behavioral tool/state evals + trace fault labeling)
- **Domain 5** (`12%` weight, `65%` score -> `35`-point gap): `12 x 35 = 420` -> **Day 5** (layered/rolling prompt-cache breakpoints + routing/batch drills)
- **Day 6:** Maintenance on stronger domains (`D5` misses + `D2` streaming/retries/rate limits)
- **Day 7:** Full **70-item, 120-minute** timed mock exam

Run the exact command locally:
```bash
claude -p --model claude-haiku-5-5 "$(cat experiments/study_plan_prompt.txt)" > exam-plan.md
cat exam-plan.md
```

## 5. Next Steps
1. Complete **Practice Exams 1, 2, and 3** in Section 10 under realistic timing.
2. Regenerate `exam-plan.md` after Practice Exam 1 to target your highest `weight x gap` domains.
3. For a full guided timed dress rehearsal across all 70 v1.1 questions, continue into **Section 11: Extra — Full Exam Simulation**.
