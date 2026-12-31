# 10 — Operations and Troubleshooting

| Symptom | Likely cause | Safe action |
|---|---|---|
| `.env` missing | Private Stage 15 config not present in this checkout | Restore the existing local file from the user's secure local backup; do not add it to Git or the ZIP |
| `.env` permissions fail | Group/other access bits are present | Review and correct permissions locally; do not display values |
| Docker unavailable | Docker Desktop/WSL integration or daemon is stopped | Start Docker through the normal desktop workflow, then retry preflight |
| Compose profile invalid | YAML/environment configuration problem | Inspect Compose errors; do not recreate containers to bypass validation |
| Required volume missing | Wrong Docker context/project or deleted volume | Stop and investigate Docker context and backups; do not create a replacement and assume data is restored |
| Existing container has unexpected labels | Container belongs to a different Compose project | Inspect labels/mounts manually and reconcile ownership; do not remove it automatically |
| Redpanda health check fails | Broker startup/configuration issue | Inspect `docker logs gbg-redpanda`; preserve its volume |
| SeaweedFS connection fails | Storage container/port not ready | Inspect `docker logs gbg-seaweedfs`; preserve its volume |
| Pipeline smoke test fails | Broker/topic/credentials/schema/object-store issue | Inspect non-secret error output and Stage 16 runbook; never print `.env` |

Useful read-only commands:

```bash
# Display the two deployment containers without environment values.
docker ps --filter 'name=^gbg-redpanda$'
docker ps --filter 'name=^gbg-seaweedfs$'

# Inspect Redpanda logs without changing broker data.
docker logs --tail 100 gbg-redpanda

# Inspect SeaweedFS logs without changing object data.
docker logs --tail 100 gbg-seaweedfs

# Inspect required named-volume metadata.
docker volume inspect gbg-redpanda-data gbg-seaweedfs-data
```
