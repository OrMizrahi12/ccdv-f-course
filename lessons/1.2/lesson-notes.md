# Lesson 1.2 Notes: Sampling and Non-Determinism

- **Exam mapping:** CCDV-F v1.1 · Domain 5 — Model Selection and Optimization (12%), Skill 1: Generation Mechanics and Model Options
- **Baseline:** `anthropic-version: 2026-10-21`, Anthropic Python SDK `2.16.0`, `claude-haiku-5-5` & `claude-haiku-4-5-20251001`

## 1. How token sampling works

At each generation step, Claude computes a probability distribution over every token in its vocabulary and **samples** from that distribution weighted by those probabilities rather than always picking the single top-scoring token. Because every subsequent token conditions on all previously selected tokens, one early runner-up pick forks the rest of the response down a completely different path. Running the exact same prompt five times therefore yields five distinct answers.

## 2. Historical sampling controls (know these for Domain 5)

| Parameter | Historical role | Status on `2026-10-21` |
|---|---|---|
| `temperature` | Scaled distribution sharpness (lower concentrated probability on top tokens; `1.0` kept natural spread) | **Removed — HTTP 400** |
| `top_k` | Restricted sampling to the `k` most probable tokens | **Removed — HTTP 400** |
| `top_p` | Nucleus sampling: sampled from the smallest top set whose cumulative probability reached `p` | **Removed — HTTP 400** |

## 3. What changed on API version `2026-10-21`

- Anthropic Python SDK `2.x` (`2.16.0`) sends `anthropic-version: 2026-10-21` automatically and removes `temperature`, `top_p`, and `top_k` from `messages.create()` signatures.
- Even if you inject `temperature=0` into the raw request body via `extra_body={"temperature": 0}`, the API returns:
  `400 temperature: Extra inputs are not permitted`
- This rule is enforced by the **`2026-10-21` API version contract across every model**, including older models such as `claude-haiku-4-5-20251001`, and even when sending default values.
- Only legacy workloads that explicitly pin the older `anthropic-version: 2023-06-01` header can still pass legacy sampling parameters to older models. For modern `2026-10-21` systems, remove sampling parameters completely.

## 4. Three levers to steer Claude on `2026-10-21`

1. **Clear prompt instructions** — state task rules, tone, and constraints explicitly.
2. **Structured outputs (`messages.parse()` + Pydantic `BaseModel`)** — enforce exact JSON shape and field types at generation time.
3. **Reasoning effort (`output_config={"effort": "low" | "medium" | "high"}`)** — match reasoning depth to task complexity.

## 5. Testing non-deterministic outputs reliably

- Even before `2026-10-21`, floating-point GPU scheduling and batching meant `temperature=0` never guaranteed bit-for-bit determinism.
- Do **not** write exact-string equality assertions (`assert output == "..."`) against free-form LLM output.
- Write **property-based or rubric assertions** over structured outputs:
  ```python
  ok = len(q.options) == 4 and 0 <= q.answer < 4 and q.question.endswith("?")
  ```
- On the CCDV-F exam, treat any option recommending `temperature=0` or exact string matching for unit tests as an exam trap.
