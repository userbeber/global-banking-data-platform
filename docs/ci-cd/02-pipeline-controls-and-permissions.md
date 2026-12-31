# Pipeline Controls, Permissions and Security

## Token permissions

The workflow grants `contents: read` only. Checkout uses `persist-credentials: false`. There is no `id-token: write`, package write, deployment write, pull-request write or repository administration permission.

## Immutable actions

The workflow uses full commit SHA references for `actions/checkout` v7.0.1, `actions/setup-python` v7.1.0, `hashicorp/setup-terraform` v4.0.1 and `actions/upload-artifact` v7.0.2. Dependabot checks the GitHub Actions ecosystem weekly.

## Python dependency security

`pip-audit==2.10.1` scans dependencies declared by `requirements-stage-16.txt`, including resolved dependencies. A reported known vulnerability fails the job. The pipeline does not automatically change pins or suppress advisories. Investigate the advisory and remediate in a separate PR.

## Terraform safety

The workflow runs in `infra/terraform/aws-reference` with the provider lock file read-only. Initialization uses `-backend=false`. AWS resources are disabled by default. There is no `terraform plan` or `terraform apply`, AWS key, OIDC role or deployment environment.

## Delivery-path safety

Before archiving, the packaging script requires clean `main` and checks Git-tracked paths. It blocks populated dotenv files, private keys, Terraform state/plans, `.terraform`, local artifacts/logs, databases and generated Parquet/Avro/ORC outputs. `.env.example` and synthetic contract fixtures remain allowed.

The artifact contains committed files from the selected Git revision. Its manifest records repository, ref, full commit SHA, commit timestamp and archive name. A separate `.sha256` file supports integrity verification.

## Pull request threat model

Pull-request workflows receive read-only permissions. Do not execute untrusted PR code with secrets or privileged tokens. Do not change this trigger to `pull_request_target`. Review third-party action updates and pin them to verified immutable commits.
