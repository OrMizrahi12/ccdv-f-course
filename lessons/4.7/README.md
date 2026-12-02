# Lesson 4.7: Four ways to build an agent

Companion files for **CCDV-F v1.1 · Domain 1, Skill 1: Architecture and Runtime Selection**.

## Files
- `lesson-notes.md` — concise exam study notes covering all four official runtimes, Managed Agents hosting modes (Cloud, Amazon Bedrock, Self-hosted), and ZDR/HIPAA boundaries.
- `experiments/four_ways_snippets.py` — side-by-side entry-point reference for Raw Messages API loop, Claude Agent SDK, Claude Managed Agents, and Claude Code headless (`claude -p`).
- `experiments/runtime_matrix.py` — runnable Python decision matrix comparing control, hosting boundary, sandbox isolation, ZDR/HIPAA eligibility, and operational burden across five enterprise workloads.

## Run locally
```bash
python experiments/runtime_matrix.py
```
