## ADDED Requirements

### Requirement: Patch branch container image

A push to the account-model-allowlists feature branch SHALL publish the repository Dockerfile to its GHCR package with a dedicated patch tag and a commit-specific tag.

#### Scenario: Patch branch advances

- **WHEN** a commit is pushed to `feature/account-model-allowlists`
- **THEN** the workflow publishes the resulting image as `account-model-allowlists` and with a tag identifying the commit
