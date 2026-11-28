## ADDED Requirements

### Requirement: Account model allowlists

The dashboard SHALL let an operator select allowed models for each account using the API key model picker. An unset or empty selection SHALL allow every model otherwise eligible for that account. The proxy SHALL apply the account restriction in addition to API key, plan and ownership constraints, including retries and new turns on reused connections.

#### Scenario: Only one account allows a model

- **GIVEN** account A allows only model X and account B allows model Y
- **WHEN** an eligible API key requests Y
- **THEN** only B may receive the request
- **AND** a request bound exclusively to A fails before upstream dispatch

#### Scenario: Operator clears a restriction

- **WHEN** the operator clears the selected models and saves
- **THEN** the account can again receive requests for any otherwise eligible model
- **AND** editing another account setting preserves its model selection
