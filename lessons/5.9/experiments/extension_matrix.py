"""L5.9: 6-way Claude Code extension decision matrix."""

EXTENSIONS = [
    ("Rules file",    "Always / path glob", "Main",     "Repo .claude/rules/"),
    ("Skill",         "Model or /skill",    "Main",     "User or Plugin"),
    ("Slash Command", "Explicit /cmd",      "Main",     "Repo or User"),
    ("Hook",          "Deterministic event","External", "Settings or Plugin"),
    ("Subagent",      "Delegated task",     "Isolated", "Repo or Plugin"),
    ("Plugin",        "Bundled package",    "Multi",    "Semver Marketplace"),
]

SCENARIOS = [
    ("Block edits to bank/approved/ even if prompted",
     "Hook", "PreToolUse deterministic exit code 2"),
    ("Enforce JSON schema rules only on bank/** files",
     "Rules file", ".claude/rules/items.md with paths: glob"),
    ("Reusable 5-step exam-item checklist invoked on demand",
     "Skill", "Progressive-disclosure SKILL.md + helper script"),
    ("Quick developer shortcut /release-notes with args",
     "Slash Command", "Explicit human-triggered prompt template"),
    ("Audit 40 files without filling main session context",
     "Subagent", "Isolated context window + read-only toolset"),
    ("Ship hooks, skills, and agents to 30 engineers",
     "Plugin", "Versioned plugin.json + marketplace.json"),
]

print("=== 1. SIX CLAUDE CODE EXTENSIONS ===")
print(f"  {'Mechanism':<14} | {'Trigger':<19} | {'Context':<8} | Distribution")
print("  " + "-" * 68)
for name, trig, ctx, dist in EXTENSIONS:
    print(f"  {name:<14} | {trig:<19} | {ctx:<8} | {dist}")

print("\n=== 2. EXAM SCENARIO ROUTER (6/6) ===")
for i, (need, pick, why) in enumerate(SCENARIOS, 1):
    print(f"  S{i}. {need}")
    print(f"      -> {pick:<13} ({why})")
