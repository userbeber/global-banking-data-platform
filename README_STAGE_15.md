# GLOBAL BANKING GROUP — STAGE 15
## Build the Infrastructure

### 1. Objective

Turn the approved architecture and governance designs into a small, repeatable infrastructure foundation that can support the pipeline implementation in Stage 16.

### 2. What is built in this stage

**Local, runnable foundation**
- S3-compatible object storage using SeaweedFS in single-node `weed mini` mode.
- Kafka-compatible event broker using one Redpanda broker.
- Docker Compose profiles so storage and streaming can be started independently.
- Loopback-only host port bindings.
- Persistent named volumes dedicated to this project.
- Local start, stop and validation scripts.

**AWS reference infrastructure**
- Terraform reference for two private-by-default S3 buckets (landing and lakehouse).
- Public access blocks, bucket versioning, server-side encryption with S3-managed keys, and a deny-insecure-transport bucket policy.
- `enable_aws_resources = false` by default. No AWS resources are created by default.
- No Terraform `apply` is part of this stage.

### 3. Deliberate laptop constraints

The development computer has 15.3 GB physical RAM and Ubuntu WSL2 has approximately 7.8 GiB available. The existing PostgreSQL container is already configured separately. The Stage 15 Compose project therefore:
- Does not recreate, stop, rename, attach or delete `bank-postgres`.
- Does not touch `bank-postgres-data`.
- Does not start both new services automatically.
- Caps SeaweedFS at 768 MiB and Redpanda at 1.5 GiB.
- Binds published host ports to `127.0.0.1`.
- Leaves Airflow, Spark, Kubernetes, and a full observability stack for later implementation stages or an appropriately sized environment.

### 4. Compatibility and version references

The package uses the Redpanda `v26.3.2` single-broker image pattern shown in Redpanda's current Docker Compose lab. Redpanda documents its Docker quickstart as a development/testing deployment, not a production deployment. SeaweedFS `4.59` is used as the pinned single-node S3-compatible storage image. Terraform AWS provider `6.75.0` is pinned in the reference configuration. Confirm image and provider support before upgrading.

Official references:
- Docker Compose profiles: https://docs.docker.com/reference/compose-file/profiles/
- Redpanda single broker Docker Compose lab: https://docs.redpanda.com/labs/docker-compose/single-broker/
- SeaweedFS Docker documentation: https://github.com/seaweedfs/seaweedfs/blob/master/docker/README.md
- SeaweedFS release history: https://github.com/seaweedfs/seaweedfs/releases
- Terraform AWS provider registry: https://registry.terraform.io/providers/hashicorp/aws/latest

### 5. Install the local configuration

After extracting the package at the repository root:

```bash
# Move into the local infrastructure directory.
cd ~/projects/global-banking-data-platform/infra/local

# Create a private local environment file from the safe template.
cp .env.example .env

# Generate a unique local-only access secret without displaying it.
SECRET_VALUE="$(openssl rand -hex 32)"

# Replace the template secret in the local environment file.
sed -i "s/replace-with-local-random-secret/${SECRET_VALUE}/" .env

# Restrict the local environment file to its owner.
chmod 600 .env

# Return to the repository root.
cd ~/projects/global-banking-data-platform

# Verify that the local environment file is ignored by Git.
git check-ignore -v infra/local/.env
```

The credentials are local development credentials. Do not reuse them in AWS or production.

### 6. Validate Docker Compose without starting services

```bash
# Enter the local infrastructure directory.
cd ~/projects/global-banking-data-platform/infra/local

# Validate the storage profile and its resolved configuration.
docker compose --profile storage config --quiet

# Validate the streaming profile and its resolved configuration.
docker compose --profile streaming config --quiet

# Display the Compose version.
docker compose version
```

### 7. Start the object store

```bash
# Start only the object storage service.
bash ../../scripts/infra/start-storage.sh

# Confirm the service status.
docker compose --profile storage ps
```

The local S3 endpoint is `http://127.0.0.1:8333`. The default bucket created for the lab is `banking-lakehouse`; use prefixes for `bronze/`, `silver/`, `gold/` and `quarantine/`.

### 8. Start the event broker separately

```bash
# Start only the streaming broker.
bash ../../scripts/infra/start-streaming.sh

# Confirm the service status.
docker compose --profile streaming ps
```

The Kafka API is available to applications on the WSL host at `localhost:19092`. The Schema Registry endpoint is `http://127.0.0.1:18081`. A single broker is a learning environment and provides no broker-level high availability.

### 9. Verify and stop services safely

```bash
# Return to the repository root.
cd ~/projects/global-banking-data-platform

# Run the local infrastructure validation script.
bash scripts/infra/validate-local-infrastructure.sh

# Stop Stage 15 containers without deleting named volumes.
bash scripts/infra/stop-services.sh
```

The stop script uses `docker compose stop`. It does not remove containers, networks or data volumes. Do not add `-v` to a Compose down command. Do not delete `bank-postgres-data`.

### 10. AWS Terraform reference

The AWS reference is under `infra/terraform/aws-reference/`.

```bash
# Enter the Terraform reference directory.
cd ~/projects/global-banking-data-platform/infra/terraform/aws-reference

# Check Terraform formatting.
terraform fmt -check -recursive

# Initialize providers without configuring a remote state backend.
terraform init -backend=false

# Validate Terraform configuration syntax and provider schemas.
terraform validate

# Inspect the default variable values.
terraform plan
```

The default `enable_aws_resources` value is `false`, so the default plan creates no AWS resources. Do not change it to `true` or run `terraform apply` unless a separately approved AWS account, budget, region, naming suffix, credentials, and deployment authorization exist. This project does not require paid AWS usage.

### 11. Important boundaries

- This is single-node local development infrastructure, not a highly available or production-secure banking deployment.
- SeaweedFS is used as an S3-compatible local development endpoint. It is not AWS S3, and local credentials do not provide production identity/security.
- Redpanda's Docker single-node pattern is for development/testing. It is not a three-broker production cluster.
- The existing PostgreSQL service remains separate and untouched. Continue to reach it from WSL using its existing host port `5433`.
- Local object storage and Redpanda do not automatically connect to PostgreSQL. Stage 16 will implement application and pipeline integrations.
- Terraform local state and provider artifacts must not be committed.
- The AWS reference is intentionally limited; VPC, IAM federation, KMS, managed streaming, catalog, monitoring, backup and network endpoints require separate approved modules and cost/security reviews.

### 12. Stage 16 handoff

Stage 16 will implement ingestion and transformation code against these local endpoints, connect to the existing PostgreSQL development database, and move synthetic banking events through Bronze, Silver and Gold processing.
