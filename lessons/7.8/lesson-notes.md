# Lesson 7.8 Notes: Failure-mode diagnosis and behavioral evals

- **Exam mapping:** CCDV-F v1.1 · Domain 4 — Eval, Testing, and Debugging (10% weight, up 3.8x from 2.6% in v1.0), Skill 1 (Evaluation Design) & Skill 2 (Failure-Mode Diagnosis)
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`

## 1. Rule 1: Isolate integration-layer defects before editing prompts

When a production Claude workflow fails, inspect **OpenTelemetry execution spans** before rewriting a single line of prompt text:
- If `span_in_chars == 0` (broken PDF extractor, failed OCR job, empty retrieval payload, truncated tool output, or wrong API wiring), the root cause is an **integration defect**, not a model failure.
- Rewriting system prompts when Claude received empty or corrupted input wastes hours and leaves the outage unfixed.

## 2. The six official CCDV-F v1.1 named failure modes

Once the OpenTelemetry span confirms clean input reached Claude, classify the exact failure mode and apply its root-cause remediation:

| # | Official v1.1 Failure Mode | Production Symptom | Root-Cause Remediation |
|---|---|---|---|
| 1 | **`hallucination`** | Invents unsupported policy clauses (`"Sec 9.4 waives all fees."`) | Ground with the **Citations API** and enforce strict `"not found"` abstention rules |
| 2 | **`refusal`** | Over-refuses an authorized workflow (`"I cannot assist with security audits."`) | Clarify authorized domain scope and legitimate use cases in the system prompt |
| 3 | **`under-acting`** | Claims `"Refunded ORD-402 for $49!"` with `tool_calls=[]` and unchanged DB state | Add **behavioral tool + state checks** and deterministic enforcement hooks |
| 4 | **`context loss`** | 18 unpruned tool dumps push context to ~148K chars; Claude drops turn-1 rules | Prune verbose tool output, compact conversation history, or isolate in subagents |
| 5 | **`format drift`** | Adds prose chatter or markdown fences (` ```json `) that break downstream JSON parsers | Enforce strict `output_config` structured outputs plus defensive parsing |
| 6 | **`inconsistent output`** | Contradictory verdicts (`Run1: PASS | Run2: FAIL`) across identical inputs | Tighten an anchored rubric, add few-shot boundary examples, and move objective checks to deterministic code graders |

## 3. Behavioral evals vs prose-only graders (`experiments/behavioral_eval.py`)

For tool-using agents, grading polite prose alone hides **`under-acting`** completely:
- In `run_under_acting`, the agent replies `"Done! I have refunded $49.00 for order ORD-402."` — a **prose-only grader** sees `"refund"` and `"ORD-402"` and reports **`PASS`**, even though `tool_calls == []` and `db_after["ORD-402"] == "paid"`.
- A **behavioral grader** asserts both required tool calls (`"issue_refund" in run["tool_calls"]`) AND final system state (`run["db_after"]["ORD-402"] == "refunded"`), catching `FAIL -> MISSING_TOOL:issue_refund, STATE_MISMATCH:paid` immediately.

## 4. Calibrating an LLM-as-judge harness (`experiments/judge_bias_check.py`)

### Dev split vs held-out golden split
- **`dev` split:** human-labeled examples used to iterate on the judge prompt and rubric.
- **Held-out `golden` split:** human-labeled examples kept completely untouched during prompt iteration so final agreement numbers remain unbiased.

### Why raw accuracy misleads on imbalanced sets (18 good, 2 bad)
| Judge | Raw Accuracy | Cohen's Kappa | False-Pass Rate | Verdict |
|---|---:|---:|---:|---|
| **Rubber-stamp judge** (always predicts `"good"`) | `90.0%` | `0.00` | `100.0%` | Broken — zero skill beyond chance; every bad output escapes |
| **Calibrated judge** | `95.0%` | `0.77` | `0.0%` | Reliable — high beyond-chance agreement and zero bad outputs passed |

### Three classic LLM-judge biases and mitigations
1. **Position bias** (prefers slot 1 in pairwise comparison): run an **order-swap audit** grading `(A, B)` and `(B, A)`; flag any flip (`Pair-2: (A,B)->Resp-A | (B,A)->Resp-B`) as `POSITION_BIAS -> TIE/REVIEW`.
2. **Verbosity bias** (rewards longer, padded answers): use **anchored, concise rubrics** that explicitly penalize filler.
3. **Self-preference bias** (favors the same model family's style): use **cross-model grading** or blind evaluation.

## 5. Exam anchors (Domain 4)
1. Always check trace/span inputs first to isolate **integration bugs** from **model failures**.
2. Never trust prose-only grading on tool-using agents — verify **tool invocations + mutated state**.
3. Never accept raw accuracy alone on an imbalanced eval set — report **Cohen's kappa** and **false-pass rate** on a held-out golden split, and swap `(A,B)` / `(B,A)` order on pairwise LLM judges.
