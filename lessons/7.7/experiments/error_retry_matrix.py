"""L7.7: Anthropic API error-class retry, backoff+jitter, and fallback policy."""
import random
import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic(
    default_headers={"anthropic-version": "2026-10-21"}
)
random.seed(7)


def retry_policy(status: int, attempt: int, retry_after: float | None = None):
    if status in (400, 401, 403, 404):
        return False, 0.0, "FAIL FAST (permanent client/auth/schema defect)"
    if status == 413:
        return False, 0.0, "CHUNK / PRUNE PAYLOAD (never blindly retry)"
    if status in (429, 500, 503, 529):
        base = min(32.0, 1.0 * (2 ** attempt))
        delay = retry_after if retry_after else round(random.uniform(0, base), 2)
        extra = " + honor Retry-After" if status == 429 else " + tier fallback"
        return True, delay, f"RETRY with full jitter{extra}"
    return False, 0.0, "ESCALATE"


print("=== 1. ERROR-CLASS DECISION MATRIX ===")
cases = [
    (400, 0, None, "invalid_request_error"),
    (401, 0, None, "authentication_error"),
    (403, 0, None, "permission_error"),
    (413, 0, None, "request_too_large"),
    (429, 1, 4.0,  "rate_limit_error"),
    (529, 2, None, "overloaded_error"),
]
for code, att, ra, name in cases:
    ok, wait, action = retry_policy(code, att, ra)
    print(f"  HTTP {code} ({name:<21}) | retry={str(ok):<5} | wait={wait:4.2f}s | {action}")

print("\n=== 2. LIVE 400 FAIL-FAST PROOF (deprecated temperature on 2026-10-21) ===")
attempts = 0
for attempt in range(3):
    attempts += 1
    try:
        client.messages.create(
            model="claude-haiku-5-5", max_tokens=20, extra_body={"temperature": 0.7},
            messages=[{"role": "user", "content": "ping"}],
        )
    except anthropic.APIStatusError as err:
        ok, wait, action = retry_policy(err.status_code, attempt)
        msg = err.body["error"]["message"][:62]
        print(f"  Attempt {attempts}: HTTP {err.status_code} | retry={ok} | {action}")
        print(f"  API msg:   {msg}")
        if not ok:
            break
print(f"  Result: stopped after {attempts} attempt (saved 2 wasted calls)")
