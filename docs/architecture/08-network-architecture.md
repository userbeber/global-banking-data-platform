# 08 — Network Architecture

## 1. Network objectives

Isolate workloads, minimize attack surface, control east-west and north-south traffic, protect data in transit and prevent unintended internet exposure.

## 2. AWS reference topology

```mermaid
flowchart TB
  Internet((Internet / approved partners)) --> EDGE[WAF / API Gateway / controlled ingress]
  EDGE --> PUB[Public subnets: edge only]
  PUB --> APP[Private application subnets]
  APP --> DATA[Private data subnets]
  APP --> STREAM[Private broker subnets]
  APP --> ORCH[Private orchestration and compute]
  DATA --> VPCE[VPC endpoints / PrivateLink]
  STREAM --> VPCE
  ORCH --> VPCE
  VPCE --> AWS[AWS managed services]
  ADMIN[Controlled admin access / SSO] --> APP
  LOG[Central network and flow logs] --- PUB
  LOG --- APP
  LOG --- DATA
  LOG --- STREAM
```

## 3. Subnet and routing principles

- Separate edge, application, data and broker subnets across availability zones in production.
- No public IP on data services or worker nodes by default.
- Use route tables and security groups to constrain traffic by workload and port.
- Restrict egress; use NAT only when required and budgeted, with endpoints where supported.
- Keep management access through approved identity-aware mechanisms; do not expose SSH/RDP broadly.
- Apply DNS, time synchronization and certificate management consistently.

## 4. Local WSL2/Docker network

Create isolated Docker networks for application, data and observability services when needed. Publish only developer-facing ports to loopback (`127.0.0.1`) where possible. Do not bind MinIO, Kafka administration, PostgreSQL or Airflow interfaces to all host interfaces without a documented reason. Use separate service credentials and Compose profiles.

## 5. Port and protocol inventory

Maintain a version-controlled port inventory alongside Compose files. Port numbers are configuration, not assumptions; document container-to-container ports separately from host-published ports. TLS should be enabled for production and tested where local service configurations support it.

## 6. Network controls and evidence

Evidence includes VPC/subnet diagrams, security-group policy, flow logs, endpoint policies, firewall/WAF rules, DNS/certificate records, network tests and periodic rule review. A local Docker network is not proof of AWS VPC segmentation.
