# Lesson 8.5: Secrets, API keys, and identity (backend proxy and admin keys)

- **Course:** Pass the CCDV-F Exam 2026: Claude Certified Developer Course (v1.1 Update)
- **Domain / Skill:** Domain 7 — Security and Safety (8%), Skill 3: API Key and Credential Handling
- **API Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`

## Included Files

| File | Description |
|---|---|
| `lesson-notes.md` | Complete study notes, credential boundary matrix, leak incident response checklist, and CCDV-F v1.1 exam anchors |
| `experiments/backend_proxy_demo.py` | Audits a broken browser SPA bundle (`NEXT_PUBLIC_ANTHROPIC_KEY` + direct `/v1/messages` call) and proves `ClaudeBackendProxy` enforcing `HTTP 401`, `HTTP 200` (server-only vault key), and `HTTP 429` |
| `experiments/key_scope_audit.py` | Policy auditor checking workspace-scoped service-account keys vs organization Admin keys (`sk-ant-admin-*`), personal developer keys, spend caps, 90-day rotation, and OIDC deployment + 3-step leak response rule |
| `experiments/oidc_deploy.yml` | Keyless GitHub Actions workflow using `permissions: { id-token: write, contents: read }`, `python -m quizforge.security.secret_scan`, and `aws-actions/configure-aws-credentials@v4` |

## Running the Experiments

From your `quiz-forge` repository root (zero live API cost; runs offline):

```bash
python experiments/backend_proxy_demo.py
python experiments/key_scope_audit.py
pytest -q tests/test_secret_scan.py
```

Expected highlights:
- `backend_proxy_demo.py` flags 2 `[FAIL]` issues on the SPA bundle and returns `HTTP 401` (invalid session), `HTTP 200` (vault-backed server proxy), and `HTTP 429` (per-user rate-limit exceeded).
- `key_scope_audit.py` marks `dev` (`ws-dev`) and `prod` (`ws-prod`) as `[PASS]`, and flags `prod-ci` (`ADMIN_KEY_ON_INFERENCE`, `NO_WORKSPACE_SPEND_CAP`, `STATIC_CI_SECRET`) and `staging` (`PERSONAL_KEY_IN_SHARED_ENV`, `NO_WORKSPACE_SPEND_CAP`, `OVERDUE_ROTATION(130d>90d)`, `STATIC_CI_SECRET`).
- `pytest -q tests/test_secret_scan.py` reports `4 passed`.
