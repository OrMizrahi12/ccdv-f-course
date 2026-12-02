"""L8.5: Server-side API proxy vs client-side key embedding audit."""
import re

# Simulated client SPA bundle (ANTI-PATTERN: browser-exposed secret)
BAD_CLIENT_BUNDLE = """
const cfg = {
  endpoint: "https://api.anthropic.com/v1/messages",
  apiKey: "NEXT_PUBLIC_ANTHROPIC_KEY=sk-ant-api03-***"
};
"""

def audit_client_bundle(bundle: str) -> list[str]:
    findings = []
    if re.search(r"NEXT_PUBLIC_.*KEY|VITE_.*KEY|sk-ant-", bundle):
        findings.append("CRITICAL: Anthropic key or public env var in browser bundle!")
    if "api.anthropic.com/v1/messages" in bundle:
        findings.append("CRITICAL: Direct browser-to-Anthropic call bypasses server auth!")
    return findings

class ClaudeBackendProxy:
    """Server-side proxy: validates user session, enforces quota, holds vault key."""
    def __init__(self, vault_key_ref: str, max_rpm: int = 2):
        self._vault_ref = vault_key_ref      # Never returned to browser or logged
        self._max_rpm = max_rpm
        self._sessions = {"sess_dev_9a2f": {"user": "u_104", "rpm": 0}}

    def handle_post_chat(self, token: str, prompt: str) -> dict:
        user = self._sessions.get(token)
        if not user:
            return {"status": 401, "error": "invalid_or_expired_session"}
        if user["rpm"] >= self._max_rpm:
            return {"status": 429, "error": "per_user_rate_limit_exceeded"}
        user["rpm"] += 1
        return {
            "status": 200,
            "route": "backend -> Anthropic /v1/messages",
            "auth_used": f"vault:{self._vault_ref} (server-only)",
            "user": user["user"],
        }

def main():
    print("=== 1. Client Bundle Security Audit (Anti-Pattern) ===")
    for issue in audit_client_bundle(BAD_CLIENT_BUNDLE):
        print(f"  [FAIL] {issue}")

    print("\n=== 2. Server-Side Authenticated Proxy (/api/chat) ===")
    proxy = ClaudeBackendProxy(vault_key_ref="aws-sm://prod/anthropic-ws-key", max_rpm=1)
    for label, tok in [("No/bad token  ", "bad_tok"),
                       ("Valid session ", "sess_dev_9a2f"),
                       ("Over-quota req", "sess_dev_9a2f")]:
        res = proxy.handle_post_chat(tok, "Explain prompt caching.")
        detail = res.get('error') or f"{res['route']} [{res['auth_used']}]"
        print(f"  {label} -> HTTP {res['status']} | {detail}")

if __name__ == "__main__":
    main()
