# 09 — Infrastructure Health and Observability

## Local health checks

- Docker daemon responds.
- Compose configuration resolves.
- SeaweedFS TCP port 8333 accepts a connection when storage profile is active.
- Redpanda `rpk cluster info` succeeds when streaming profile is active.
- Named volumes exist and are mounted to the expected service.
- Existing PostgreSQL remains running independently.

## Production telemetry mapping

Later platform implementation should emit service logs, metrics, health status, container restarts, resource saturation, disk usage, broker lag, object-store errors and database connection health. Connect these to the Stage 14 SLI catalog.

## Incident response

A failed local health check should be triaged before Stage 16 uses the service. Do not delete a volume to fix a startup failure. Capture container logs, inspect configuration and determine whether state can be preserved.
