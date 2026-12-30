# 01 — Infrastructure Build Overview

## Build sequence

1. Confirm the WSL2 and Docker runtime.
2. Validate Compose configuration.
3. Start and verify local object storage.
4. Start and verify the event broker independently.
5. Verify existing PostgreSQL is still healthy without changing it.
6. Validate Terraform formatting and configuration; do not apply.
7. Record container health, endpoints, volume names and resource limits.
8. Hand off stable endpoints to Stage 16.

## Built versus referenced

Built locally: SeaweedFS and Redpanda containers, project network, project volumes and helper scripts. Existing PostgreSQL remains managed separately.

Referenced only: AWS S3 bucket foundation. No VPC, IAM, KMS key, NAT gateway, MSK cluster, Glue catalog, EKS cluster or CloudWatch resource is created.

## Acceptance evidence

Keep the output of `docker compose config --quiet`, service status, endpoint checks, `rpk cluster info`, Terraform fmt/validate and `git status` with the stage review.
