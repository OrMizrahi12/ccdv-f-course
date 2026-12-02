# Claude Certified Developer – Foundations (CCDV-F) v1.1: Course Materials

Companion code, lesson notes, cheatsheets, labs, and study resources for *Pass the CCDV-F Exam 2026: Claude Certified Developer Course* — updated for Anthropic's **CCDV-F Exam Guide Version 1.1 (effective December 7, 2026)**, Messages API `anthropic-version: 2026-10-21`, Python SDK `2.x`, TypeScript SDK `1.x`, MCP `2026-07-28`, and active Claude 5.5 / 4.5 models.

This is independent training material. It is not affiliated with or endorsed by Anthropic, and it contains no live exam content.

## Exam Blueprint (Version 1.1 — Effective December 7, 2026)
- **Format:** 70 items (60 scored + 10 unscored) · **120 minutes** · **720 / 1000** passing score
- **8 Domains (24 Official Skills):**
  - Domain 2: Applications and Integration (`20%`)
  - Domain 1: Agents and Workflows (`17%`)
  - Domain 6: Prompt and Context Engineering (`15%`)
  - Domain 5: Model Selection and Optimization (`12%`)
  - Domain 8: Tools and MCP (`10%`)
  - Domain 4: Eval, Testing, and Debugging (`10%`)
  - Domain 3: Claude Code (`8%`)
  - Domain 7: Security and Safety (`8%`)

## Repository Layout
- `setup/`: environment setup guides for Windows, macOS, and Linux (Python, VS Code, Node.js, git, GitHub CLI, Claude Code)
- `lessons/<id>/`: lesson notes, reference code, and companion files for all 79 core lessons and the 5 Extra Full Exam Simulation videos (`E0`–`E4`)
- `labs/L<n>/`: `starter/`, `solution/`, and self-check tests for each module lab
- `cheatsheets/`: one-page Version 1.1 exam traps & decision cheatsheets for Modules 1–9
- `library/`: the frozen lesson-notes snapshot Quiz Forge reads

## Getting Started
1. Follow the setup guide for your operating system in `setup/`.
2. Copy `.env.example` to `.env` and add your own Anthropic API key. Never commit `.env`.
3. Create a virtual environment and install the pinned requirements for the lesson or lab you're working on.
