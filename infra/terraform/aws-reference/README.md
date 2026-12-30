# AWS S3 Reference Foundation

This directory is a plan/validation-only AWS reference by default.

## Safety

`enable_aws_resources` is `false` by default and all managed resources use a conditional count. The default Terraform plan therefore contains no S3 buckets or related resources.

Do not enable resources or run `terraform apply` as part of this local-first project stage. An authorized deployment requires a reviewed AWS account, unique globally available bucket suffix, region, budget, credentials, IAM permissions, security/privacy approval and a deployment/change ticket.

## Included resources if explicitly enabled

- Landing and lakehouse S3 buckets.
- Public access block on each bucket.
- Versioning on each bucket.
- SSE-S3 encryption.
- Bucket policies denying requests that do not use secure transport.

## Validation

```bash
# Check HCL formatting without initializing providers.
terraform fmt -check -recursive

# Initialize the provider without configuring a remote backend.
terraform init -backend=false

# Validate configuration and provider schemas.
terraform validate

# Review the default zero-resource plan.
terraform plan
```

The AWS provider version is pinned to `6.75.0` as observed on 2026-12-30. Check the official registry before upgrading. The local state file and `.terraform` directory are ignored by Git.
