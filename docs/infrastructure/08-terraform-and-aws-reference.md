# 08 — Terraform and AWS Reference

## Purpose

The `infra/terraform/aws-reference` directory demonstrates repeatable infrastructure-as-code structure for two S3 buckets: landing and lakehouse. Resources are disabled by default with `enable_aws_resources = false`.

## Version pins

The configuration uses Terraform `1.17.3` and the AWS provider `6.75.0` as the versions observed on 2026-12-30. Before changing them, check the official release and provider pages.

## Included controls

- S3 public access block.
- Bucket versioning.
- Server-side encryption with S3-managed keys (SSE-S3).
- Bucket policy denying insecure transport.
- Resource tags.

## Not included

No bucket is created by default. No KMS key, IAM role, VPC, subnet, route table, NAT gateway, VPC endpoint, log group, Glue catalog or managed streaming resource is created. Those require separate design, permission, budget and risk approval.

## Safe workflow

Run `terraform fmt -check -recursive`, `terraform init -backend=false`, `terraform validate` and `terraform plan`. Default plan should be empty. Never run `terraform apply` as part of this stage.
