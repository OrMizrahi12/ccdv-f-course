# Lesson 1.2: Sampling and non-determinism

The two experiments and study notes from Lesson 1.2 of *Pass the CCDV-F Exam 2026: Claude Certified Developer Course*, updated for `anthropic-version: 2026-10-21` and Anthropic Python SDK `2.16.0`.

| File | What it is |
|---|---|
| `lesson-notes.md` | Concise reference covering token sampling, the `2026-10-21` removal of `temperature` / `top_p` / `top_k`, the three steering levers, and CCDV-F Domain 5 exam tips |
| `experiments/sampling.py` | Runs five live calls to `claude-haiku-5-5` showing five distinct outputs, then sends `temperature=0` via `extra_body` to both `claude-haiku-4-5-20251001` and `claude-haiku-5-5`, proving `HTTP 400: temperature: Extra inputs are not permitted` across all models on `2026-10-21` |
| `experiments/check_questions.py` | Runs five live `client.messages.parse()` calls to `claude-haiku-5-5` with a Pydantic `Question` schema and `output_config={"effort": "low"}`, asserting properties (four options, valid zero-based answer index, trailing question mark) instead of exact wording |

## Run the experiments

From your `quiz-forge` project directory with `.venv` active and `ANTHROPIC_API_KEY` set in `.env`:

```bash
python -c "import anthropic; print(anthropic.__version__)"  # 2.16.0 (sends anthropic-version: 2026-10-21)
python experiments/sampling.py                                # 5 Haiku 5.5 calls + two HTTP 400s on temperature=0
python experiments/check_questions.py                         # 5 structured Haiku 5.5 calls -> 5 PASS lines
```

## Key takeaway

On API version `2026-10-21`, `temperature`, `top_p`, and `top_k` are removed across every model. Steer outputs with clear prompts, structured outputs (`messages.parse()` / `output_config.format`), and `output_config.effort`, and verify behavior with property or rubric-based checks rather than exact string equality.
