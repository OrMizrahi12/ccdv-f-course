# Four Ways to Build an Agent: Core Entry Points (CCDV-F v1.1)

# 1. Raw Messages API tool loop (full control, stateless ZDR/HIPAA eligible)
# while stop_reason == "tool_use":
#     reply = client.messages.create(model="claude-sonnet-5-5", tools=TOOLS, messages=msgs)

# 2. Claude Agent SDK (Claude Code loop + hooks + tools inside your process/VPC)
# options = ClaudeAgentOptions(
#     model="claude-sonnet-5-5",
#     allowed_tools=["Read", "Grep", "Glob"],
#     hooks={"PreToolUse": [guardrail_hook]},
#     max_turns=8,
# )
# async for msg in query(prompt=task, options=options): ...

# 3. Claude Managed Agents (Anthropic cloud, Amazon Bedrock, or self-hosted sandbox)
# env = client.beta.environments.create(
#     name="prod-runner",
#     config={"type": "cloud", "networking": {"type": "limited"}},  # or self-hosted / Bedrock
# )
# session = client.beta.sessions.create(agent=agent.id, environment_id=env.id)

# 4. Claude Code headless / CI (zero custom harness for repo automation)
# claude -p "Audit this PR for unsafe SQL" --output-format json --max-turns 5
