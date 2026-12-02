# Lesson 5.8: One app, many surfaces

Companion files for **CCDV-F v1.1 · Domain 3, Skill 1 (Claude Code Operation) & Domain 2, Skill 2 (Application Boundary and Surface Behavior)**.

## Files
- `lesson-notes.md` — concise exam study notes covering all five v1.1 Claude Code surfaces (CLI, Desktop, IDE, Web, Mobile), `CLAUDE.md` and `settings.json` precedence, headless `claude -p` vs `--bare` isolation, and the four-layer platform application boundary.
- `experiments/surfaces_map.py` — runnable v1.1 script printing the five-surface reference, four-layer platform boundary table, and live Messages API proof (`anthropic-version: 2026-10-21`, `claude-haiku-5-5`, without vs with explicit `system` rule).
- `experiments/interfaces.py` — six-path interface comparison across Messages API, Claude Agent SDK (`setting_sources`), and `claude -p` / `--bare`.
- `experiments/session_hygiene.py` — shared session vs isolated session comparison.
- `tests/test_sessions.py` — session isolation test for `quiz-forge`.

## Run locally
With your `quiz-forge` virtual environment active and `ANTHROPIC_API_KEY` set in `.env`:

```bash
python experiments/surfaces_map.py
```
