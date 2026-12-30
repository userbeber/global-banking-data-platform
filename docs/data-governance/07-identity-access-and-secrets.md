# 07 — Identity, Access Control and Secrets

## Principles

Use least privilege, deny by default, separation of duties, short-lived credentials where supported, strong authentication, workload identity and auditable emergency access.

## Identity categories

Separate human users, service/workload identities, administrators and break-glass identities. Do not share service accounts between unrelated pipelines. Do not embed passwords, access keys or tokens in code, notebooks, container images, Git history or logs.

## Authorization model

Combine role-based access with contextual attributes where required: domain, product, data classification, jurisdiction, purpose, environment and approved case/workflow. Apply authorization at catalog, storage, query, API and export boundaries; perimeter-only controls are insufficient.

## Privileged access

Require approval, time limits, reason, strong authentication and immutable audit evidence. Review privileged membership and remove access promptly after role changes or termination.

## Secrets lifecycle

Use a managed secrets store in production, rotation policy, limited read access and secret scanning. In the local lab, use environment variables or ignored local files; never commit secrets. The local PostgreSQL password must remain outside tracked files.

## Access reviews

Data owners periodically attest access; security reviews high-risk privileges; service owners review workload identities. Revoke obsolete grants and preserve evidence of approval and removal.
