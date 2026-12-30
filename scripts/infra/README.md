# Stage 15 Infrastructure Scripts

Run these Bash scripts from the repository or invoke them by their relative path:
- `start-storage.sh` starts only the local S3-compatible object store.
- `start-streaming.sh` starts only the single-node Redpanda broker.
- `stop-services.sh` stops Stage 15 services without deleting named volumes.
- `validate-local-infrastructure.sh` validates profiles and checks running services.

Scripts never target the existing `bank-postgres` container or `bank-postgres-data` volume. Review each script before running it.
