# Lesson 1.6: Choosing a model

The lesson's files, updated for active Claude 5.5 tiers, API version `2026-10-21`, and the retirement of `claude-sonnet-4-5` (November 30, 2026).

| File | What it is |
|---|---|
| `experiments/models.py` | Calls `client.models.list()` to show every active model your key can access (newest first, with line, lifecycle, and token limits), resolves the `claude-haiku-4-5` alias to its pinned snapshot, and verifies `message.model` |
| `experiments/compare.py` | Benchmarks `claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`, and `claude-haiku-4-5-20251001` on one quiz-question task: latency, tokens, cost per finished task, and output |
| `experiments/upgrade.py` | Calls retired `claude-sonnet-4-5` (`404: retired on 2026-11-30`), tests deprecated habits (`temperature`, assistant prefill) on `2026-10-21`, and verifies the migrated request succeeds on active models |

Run from your `quiz-forge` project with `.venv` active:

```bash
python experiments/models.py    # active models + alias resolution
python experiments/compare.py   # latency, tokens, and cost per finished task
python experiments/upgrade.py   # retired 404 + migration checks
```

Use `compare.py` as a quick sanity check, not a full eval: in production, pin exact model IDs and run regression evaluations against your golden set before promoting a new model release (CCDV-F v1.1 Domain 5, Skill 2).
