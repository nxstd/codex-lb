## Why

Operators need to reserve subscription accounts for specific models even when a plan or upstream catalog supports more.

## What Changes

- Add an optional model allowlist to each account and expose it through the existing dashboard account editor and API.
- Apply the policy when routing model requests and reusing upstream connections.
- Publish the patched Docker image to GHCR on branch pushes.

## Capabilities

### Modified Capabilities

- `account-routing` gains per-account model restrictions.
- `release-automation` gains a patch image channel.

## Impact

The change touches account persistence, proxy selection, the dashboard, and GitHub Actions. Existing accounts start unrestricted.
