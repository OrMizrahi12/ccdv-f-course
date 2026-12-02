# Architecture & Runtime Selection Matrix (CCDV-F Domain 1, Skill 1)

RUNTIMES = [
    {
        "name": "Messages API loop",
        "control": "Full (custom loop)",
        "hosting": "Your app / VPC",
        "sandbox": "You build it",
        "zdr_hipaa": "Eligible (stateless)",
        "ops_burden": "High",
    },
    {
        "name": "Claude Agent SDK",
        "control": "High (hooks + tools)",
        "hosting": "Your process / VPC",
        "sandbox": "Your container/VM",
        "zdr_hipaa": "Eligible via API/VPC",
        "ops_burden": "Medium",
    },
    {
        "name": "Managed Agents",
        "control": "Configurable harness",
        "hosting": "Cloud / Bedrock / Self",
        "sandbox": "Managed or Self-hosted",
        "zdr_hipaa": "Cloud: NO ZDR (stateful)",
        "ops_burden": "Lowest",
    },
    {
        "name": "Claude Code (claude -p)",
        "control": "Flags + hooks + MCP",
        "hosting": "CI runner / CLI host",
        "sandbox": "CI runner container",
        "zdr_hipaa": "Follows API/Bedrock cfg",
        "ops_burden": "Low (CI-native)",
    },
]

WORKLOADS = [
    ("HIPAA custom claims router (strict ZDR, custom state)", "Messages API loop"),
    ("App-embedded coding copilot with deterministic hooks", "Claude Agent SDK"),
    ("Long-running async research in AWS VPC (IAM + containers)", "Managed Agents (Bedrock)"),
    ("Enterprise async agent keeping egress/files on-prem", "Managed Agents (Self-hosted)"),
    ("Nightly PR security audit inside GitHub Actions", "Claude Code (claude -p)"),
]

print("=== 1. Four Ways to Build an Agent: Runtime Comparison ===")
print(f"{'Runtime':24} {'Hosting':22} {'ZDR / HIPAA Boundary':24} {'Ops'}")
print("-" * 82)
for r in RUNTIMES:
    print(f"{r['name']:24} {r['hosting']:22} {r['zdr_hipaa']:24} {r['ops_burden']}")

print("\n=== 2. Workload-to-Runtime Decision Check ===")
for scenario, rec in WORKLOADS:
    print(f"  * {scenario}")
    print(f"      -> {rec}")
