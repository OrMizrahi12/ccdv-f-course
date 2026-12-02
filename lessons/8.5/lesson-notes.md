# Lesson 8.5 Notes: Secrets, API keys, and identity (backend proxy and admin keys)

- **Exam mapping:** CCDV-F v1.1 · Domain 7 — Security and Safety (8%), Skill 3: API Key and Credential Handling
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`

## 1. Server-side API proxying vs client-side embedding

Never embed an Anthropic API key in a browser SPA (`NEXT_PUBLIC_*`, `VITE_*`), mobile app binary, or public desktop client:
- **Why obfuscation fails:** minification or bundling never protects a client-side credential. Anyone opening browser DevTools or inspecting outgoing network headers to `https://api.anthropic.com/v1/messages` extracts the raw key in seconds and runs unlimited calls against your billing quota.
- **Production architecture (`ClaudeBackendProxy`):**
  1. The browser or mobile client holds only a **short-lived user session token** (for example `sess_dev_9a2f`) issued by your application's authentication layer.
  2. Every chat request goes to your own backend endpoint (`/api/chat`).
  3. Your backend validates the session token (`HTTP 401 invalid_or_expired_session` on failure), enforces per-user rate limits (`HTTP 429 per_user_rate_limit_exceeded` on burst), runs input guardrails and spend quotas, and only then calls Anthropic `/v1/messages` using a **server-only vault reference** (`aws-sm://prod/anthropic-ws-key`).
  4. The Anthropic key stays strictly in backend memory and is never returned to the browser or echoed in logs.

## 2. Workspace-scoped keys vs organization Admin keys vs personal keys

Treat every credential type as a strict blast-radius boundary (`experiments/key_scope_audit.py`):

| Key Type | Prefix / Scope | Permitted Use | Never Use For |
|---|---|---|---|
| **Workspace-scoped service-account key** | `sk-ant-api03-...` (`ws-dev`, `ws-staging`, `ws-prod`) | Production, staging, and dev `/v1/messages` workloads, each in its own isolated workspace with an explicit monthly spend cap (`cap_usd`) and `<= 90`-day rotation | Cross-environment sharing (`dev` must never share `prod`'s quota or rate limits) |
| **Organization Admin API key** | `sk-ant-admin-...` (`org-admin`) | Organization governance only: workspace creation, billing and usage reports, user management, and automated key rotation | Application inference or CI workers calling `/v1/messages` (violates least privilege completely, even when freshly rotated) |
| **Personal developer key** | `sk-ant-api03-...` (`personal-dev`) | Ad-hoc local experimentation on an engineer's own laptop | Shared `staging` or `prod` services (breaks service ownership when an engineer changes teams and bypasses workspace audit trails) |

### Policy audit results (`experiments/key_scope_audit.py`)
- **`dev` (`ws-dev`) & `prod` (`ws-prod`) → `[PASS]`:** workspace-scoped service-account keys, explicit monthly spend caps (`$50` / `$2000`), within 90-day rotation (`22d` / `45d`), deployed via OIDC.
- **`prod-ci` (`org-admin`, 14d old) → `[FAIL]`:** `ADMIN_KEY_ON_INFERENCE`, `NO_WORKSPACE_SPEND_CAP`, `STATIC_CI_SECRET`. Freshness never excuses using an organization Admin key on `/v1/messages`.
- **`staging` (`personal-dev`, 130d old) → `[FAIL]`:** `PERSONAL_KEY_IN_SHARED_ENV`, `NO_WORKSPACE_SPEND_CAP`, `OVERDUE_ROTATION(130d>90d)`, `STATIC_CI_SECRET`.

## 3. Leak incident response: why `git push --force` never saves a key

If an engineer accidentally commits an API key to Git, running `git rebase` and `git push --force` **does not** protect the credential:
- Copies remain reachable in GitHub reflogs, forks, CI runner caches, developer clones, and automated secret scrapers scanning public pushes within seconds.

Follow this exact 4-step response order:
1. **Revoke the key immediately in the Anthropic Console** (always Step 1).
2. **Issue a fresh workspace-scoped service-account key** in your secrets manager and redeploy.
3. **Audit usage and billing logs** for unauthorized token spend or anomalous workspace activity.
4. **Enforce deterministic pre-commit and CI secret scanning** so key-shaped strings are blocked before leaving a laptop.

## 4. Keyless CI/CD with GitHub Actions OIDC & secret scanning

In `experiments/oidc_deploy.yml`:
- Grant `permissions: { id-token: write, contents: read }` so GitHub mints a short-lived signed OIDC JWT per job run.
- Exchange that JWT with `aws-actions/configure-aws-credentials@v4` for temporary IAM credentials scoped exclusively to `role/claude-proxy-deploy`—zero static cloud keys stored in repository secrets.
- Run `python -m quizforge.security.secret_scan` before deployment and verify the scanner deterministically with `pytest -q tests/test_secret_scan.py` (`4 passed`).

## 5. Exam anchors (Domain 7, Skill 3)
1. **Browser SPAs, mobile apps, and public clients:** always route through an authenticated server-side backend proxy holding vault-managed keys; never embed `ANTHROPIC_API_KEY` or `NEXT_PUBLIC_*` keys in client bundles.
2. **Least-privilege key scoping:** isolate `dev`, `staging`, and `prod` into separate capped workspaces with service-account keys; restrict `sk-ant-admin-*` strictly to org/billing governance; keep personal keys local only.
3. **CI/CD federation:** prefer GitHub Actions OIDC (`id-token: write`) over long-lived static secrets.
4. **Incident response:** immediate Console revocation is always Step 1—never rely on `git push --force`.
