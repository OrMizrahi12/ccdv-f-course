"""L8.5: Workspace vs Admin API key policy audit & leak response."""

KEY_INVENTORY = [
    {"env": "dev",     "prefix": "sk-ant-api03-***", "scope": "ws-dev",
     "endpoint": "/v1/messages", "cap_usd": 50,   "age_days": 22, "oidc": True},
    {"env": "prod",    "prefix": "sk-ant-api03-***", "scope": "ws-prod",
     "endpoint": "/v1/messages", "cap_usd": 2000, "age_days": 45, "oidc": True},
    {"env": "prod-ci", "prefix": "sk-ant-admin-***", "scope": "org-admin",
     "endpoint": "/v1/messages", "cap_usd": None, "age_days": 14, "oidc": False},
    {"env": "staging", "prefix": "sk-ant-api03-***", "scope": "personal-dev",
     "endpoint": "/v1/messages", "cap_usd": None, "age_days": 130, "oidc": False},
]

def audit_key(k: dict) -> list[str]:
    errs = []
    if k["scope"] == "org-admin" and k["endpoint"] == "/v1/messages":
        errs.append("ADMIN_KEY_ON_INFERENCE")
    if k["scope"] == "personal-dev" and k["env"] != "local":
        errs.append("PERSONAL_KEY_IN_SHARED_ENV")
    if k["cap_usd"] is None:
        errs.append("NO_WORKSPACE_SPEND_CAP")
    if k["age_days"] > 90:
        errs.append(f"OVERDUE_ROTATION({k['age_days']}d>90d)")
    if not k["oidc"]:
        errs.append("STATIC_CI_SECRET")
    return errs

def main():
    print("=== Workspace vs Admin Key & OIDC Policy Audit ===")
    for k in KEY_INVENTORY:
        errs = audit_key(k)
        status = "PASS" if not errs else "FAIL"
        detail = "compliant (scoped + capped + OIDC)" if not errs else "; ".join(errs)
        print(f"  [{status}] {k['env']:<8} {k['scope']:<13} -> {detail}")

    print("\n=== Leak Incident Response Rule ===")
    print("  1. REVOKE key in Console immediately (git push --force NEVER saves it).")
    print("  2. Issue fresh workspace-scoped key in secrets manager & redeploy.")
    print("  3. Audit usage logs + enforce pre-commit & CI secret scanning.")

if __name__ == "__main__":
    main()
