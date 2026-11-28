## Context

The dashboard already has a searchable model picker. The account selector applies account scope, catalog, capacity and affinity constraints. Some transports reuse previously selected accounts across turns.

## Decisions

- Store nullable JSON on the account row. An empty selection clears the restriction. Apply partial account settings updates atomically.
- Match model aliases as for API keys. Apply the policy before account scoring and check the current policy when reusing a model connection. Preserve hard ownership constraints.
- Build the existing Dockerfile on pushes to the patch branch using the workflow token. Use a dedicated tag and a revision tag.

## Risks

Long-lived connections can retain stale account objects. Reuse checks need the updated routing policy after edits.
