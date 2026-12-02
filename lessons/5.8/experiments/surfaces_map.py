"""L5.8: Claude Code 5 surfaces + Platform application boundary."""
import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(
    default_headers={"anthropic-version": "2026-10-21"}
)
MODEL = "claude-haiku-5-5"


def first_text(resp):
    return next(b.text for b in resp.content if b.type == "text").strip()


CLAUDE_CODE_SURFACES = [
    ("CLI",     "Local shell",  "Headless -p, pipes, CI/CD, --bare"),
    ("Desktop", "Local app",    "Visual diffs, parallel sessions, schedules"),
    ("IDE",     "VS Code / JB", "Inline diffs, @-mentions, plan review"),
    ("Web",     "Cloud hosted", "claude.ai/code async repos, zero setup"),
    ("Mobile",  "iOS / Android","Steer --cloud runs & Remote Control"),
]

BOUNDARY = [
    ("claude.ai",    "Consumer UI",    "No repo CLAUDE.md or local tools"),
    ("Claude Code",  "5 surfaces",     "Auto-loads CLAUDE.md, settings, MCP"),
    ("Agent SDK",    "App harness",    "Opt-in via setting_sources=[...]"),
    ("Messages API", "Stateless HTTP", "Reads ONLY what you send in JSON"),
]

print("=== 1. FIVE CLAUDE CODE SURFACES (shared CLAUDE.md & settings) ===")
for name, host, strength in CLAUDE_CODE_SURFACES:
    print(f"  {name:<8} | {host:<13} | {strength}")

print("\n=== 2. PLATFORM APPLICATION BOUNDARY ===")
for layer, scope, rule in BOUNDARY:
    print(f"  {layer:<13} | {scope:<14} | {rule}")

print("\n=== 3. LIVE BOUNDARY PROOF (Messages API without vs with rule) ===")
q = "Where does quizforge write new items? Reply in under 10 words."

r_raw = client.messages.create(
    model=MODEL, max_tokens=160, thinking={"type": "disabled"},
    messages=[{"role": "user", "content": q}],
)
print("  API (no system): ", first_text(r_raw).splitlines()[0])

rule = "Quiz Forge saves new items to bank/pending/; review moves to bank/approved/."
r_sys = client.messages.create(
    model=MODEL, max_tokens=160, thinking={"type": "disabled"}, system=rule,
    messages=[{"role": "user", "content": q}],
)
print("  API (+ system):  ", first_text(r_sys).splitlines()[0])
