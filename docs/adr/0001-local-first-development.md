# ADR-0001: Local-first development with an AWS migration path

- **Status:** Accepted as the project baseline
- **Decision date:** 2026-12-29
- **Decision owners:** Project team (portfolio simulation)

## Context

The project must demonstrate enterprise data engineering capabilities without requiring an AWS account or paid cloud services. The development machine runs Windows 11 Pro with Ubuntu on WSL2 and has approximately 15 GB of RAM.

## Decision

Build and test the core platform locally using Linux/Bash, Docker Compose, synthetic data, and open-source services. Document AWS service mappings and maintain a separate AWS infrastructure track for future validation in a real AWS account.

## Consequences

### Benefits

- The core project can be completed without cloud expenditure.
- Development and tests can be repeated locally.
- The portfolio can show containerization, infrastructure-as-code, testing, operations, and migration planning.

### Trade-offs

- Local emulators and open-source services do not reproduce every AWS managed-service behavior.
- The laptop cannot materialize the bank's full architectural data volume.
- Resource-intensive services must be started selectively and tuned for the machine.
- AWS deployment claims must wait until a real deployment is actually performed and evidenced.

## Validation

The decision is validated when the documented local profile can be started, tested, stopped, and reproduced from a clean checkout, and when AWS mappings are reviewed against the actual services and deployment templates used in a later phase.
