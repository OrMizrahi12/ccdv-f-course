"""L10.1: Quiz Forge companion repo mapped to CCDV-F v1.1 (8 domains, 24 skills)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

BLUEPRINT_V1_1 = [
    ("D2", "Applications & Integration",  20, 4,
     ["quizforge/client.py", "quizforge/retry.py", "experiments/stream_lifecycle.py"]),
    ("D1", "Agents & Workflows",          17, 3,
     ["quizforge/agent.py", "quizforge/team.py", "experiments/trace_doctor.py"]),
    ("D6", "Prompt & Context Eng.",       15, 4,
     ["quizforge/prompts.py", "quizforge/schema.py", "experiments/abstention_eval.py"]),
    ("D5", "Model Selection & Optim.",    12, 3,
     ["models.lock.toml", "quizforge/meter.py", "experiments/layered_cache_demo.py"]),
    ("D8", "Tools & MCP",                 10, 3,
     ["quizforge/tools.py", "mcp_server/server.py", "experiments/response_shaping.py"]),
    ("D4", "Eval, Testing & Debugging",   10, 2,
     ["evals/calibrate.py", "evals/gate.py", "experiments/failure_mode_triage.py"]),
    ("D3", "Claude Code",                  8, 2,
     ["CLAUDE.md", "plugin/quiz-forge-tools", "experiments/extension_matrix.py"]),
    ("D7", "Security & Safety",            8, 3,
     ["quizforge/security/guard.py", "quizforge/security/secret_scan.py", "experiments/key_scope_audit.py"]),
]

def main():
    print("=== Quiz Forge -> CCDV-F v1.1 Blueprint (70 items: 60 scored + 10 unscored) ===")
    print(f"{'DOM':<4} {'DOMAIN':<28} {'WT':>4} {'SK':>3}  {'REPO IMPLEMENTATION FILES'}")
    print("-" * 82)
    total_wt, total_sk, missing = 0, 0, 0
    for code, name, wt, sk, files in BLUEPRINT_V1_1:
        total_wt += wt
        total_sk += sk
        for f in files:
            if not (ROOT / f).exists():
                missing += 1
        short = ", ".join(Path(f).name for f in files)
        print(f"{code:<4} {name:<28} {wt:>3}% {sk:>3}  {short}")
    print("-" * 82)
    print(f"Total: {total_wt}% weight | {total_sk} official skills | Missing paths: {missing}")
    print("Baseline: anthropic-version: 2026-10-21 | Active: claude-haiku-5-5 / claude-sonnet-5-5")

if __name__ == "__main__":
    main()
