# 11 — Cost and Resource Guardrails

## Local resources

The local environment has finite CPU, memory and disk. Run only the profile needed for the current exercise. Monitor `docker stats`, `free -h` and `df -h`. Keep synthetic data volumes small.

## AWS guardrails

The reference Terraform defaults to creating zero resources. Enabling AWS resource creation requires separate approval, a valid account, unique bucket name suffix, budget alert, region decision, IAM permission review and cost estimate.

S3 storage, requests, transfer, KMS, monitoring and other services may incur charges. A no-cost claim cannot be inferred from an empty or small plan if resources are later enabled.
