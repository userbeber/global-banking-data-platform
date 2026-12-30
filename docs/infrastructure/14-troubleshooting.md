# 14 — Troubleshooting

## Port already in use

Inspect with `ss -ltnp | grep -E '8333|18081|18082|19092'`. Do not terminate an unknown process. Change the local host port only after updating docs and validation commands.

## Docker daemon unavailable

Check `docker info` and Docker Desktop/WSL integration. Do not reinstall or reset Docker data as a first response.

## Container exits or restarts

Use `docker compose logs --tail=100 <service>` and `docker inspect`. Check available memory and disk. Preserve named volumes during diagnosis.

## Redpanda fails to start

Review the `redpanda` logs, resource limits and WSL memory. The single-node developer mode is for testing. Do not increase limits beyond available WSL resources without checking host and WSL memory.

## SeaweedFS S3 check fails

Inspect service logs, `.env` syntax and port binding. Ensure the bucket environment variable is present. Do not expose S3 ports publicly or weaken credentials to fix a local connection issue.

## Terraform init fails

Check network/TLS and provider registry reachability. Do not disable TLS verification or use `-verify=false`. Use a secure browser download or diagnose certificate/proxy configuration if necessary.
