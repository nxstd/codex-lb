## Implementation

- [x] 1.1 Persist the account policy and expose partial updates and summaries.
- [x] 1.2 Enforce the policy on routed and account-bound model requests.
- [x] 1.3 Add the dashboard selector and operator documentation.
- [x] 1.4 Add the branch GHCR build.
- [x] 1.5 Verify migration, routing, dashboard, and OpenSpec.

## Upgrade verification

Started the official upstream 1.24.0 image (manifest `sha256:ba5598aaa70f7acf74a958139037604621ec2582a7fb5fe1e870f08bece807d6`) against SQLite and PostgreSQL 17. Each instance had a password-protected dashboard, an imported test account and a model-restricted API key with authentication enabled.

Replaced the application container on the same storage. On both databases the old password and API key still worked, the exported test credentials matched, and the existing account was unrestricted. An allowlist saved after upgrade survived restart. Both runs reached `20261128_000000_add_account_allowed_models` with `migration_policy=ok` and `schema_drift=none` on upgrade and restart.
