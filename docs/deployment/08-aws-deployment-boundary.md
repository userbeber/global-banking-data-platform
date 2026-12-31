# 08 — AWS Deployment Boundary

Stage 21 does not deploy AWS resources. The existing Terraform reference in `infra/terraform/aws-reference/` remains disabled by default and is retained for validation/design only.

Before any cloud deployment, the organization must approve:
- AWS account, region, budget and cost-owner tags.
- VPC/subnets/routing, private endpoints, DNS and egress controls.
- IAM roles, workload identity, least privilege and break-glass procedure.
- KMS keys, encryption policy, secret storage and rotation.
- Remote Terraform state, locking, access and recovery.
- Managed streaming/object storage/database architecture and service limits.
- Monitoring, audit, backup, restore, DR, incident response and change approval.
- Data residency, privacy, regulatory and security review.

Do not enable `enable_aws_resources`; do not execute `terraform apply` in this stage. AWS deployment is a later separately approved activity.
