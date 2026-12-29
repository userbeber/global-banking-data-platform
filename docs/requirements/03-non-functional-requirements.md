# 03 — Non-functional requirements

## 1. Measurement rules

NFRs describe quality attributes and must have a workload, measurement window, percentile or threshold, environment and evidence method. The values below are **proposed design targets for stakeholder review**, not regulatory limits or proven performance. Local laptop results must be reported separately from production-scale targets.

## 2. Performance and latency

| ID | Priority | Requirement / proposed target | Measurement method |
|---|---|---|---|
| NFR-001 | Must | For the local streaming demonstration, 95% of valid synthetic payment events shall become queryable in the Silver layer within 60 seconds of event creation during a documented test run. | Timestamp event creation and Silver availability; report p50/p95/p99, input rate and test duration. |
| NFR-002 | Should | The production design target for a streaming payment feature path is p95 end-to-end availability within 10 seconds at the agreed peak workload. | Load test in a suitably provisioned non-local environment before claiming target attainment. |
| NFR-003 | Must | A local batch demonstration of up to 100,000 synthetic transactions shall complete within a documented time budget established after baseline measurement. | Repeatable benchmark with hardware, configuration, data size and duration captured. |
| NFR-004 | Must | Product queries shall return freshness timestamp, data-as-of timestamp and quality status with the result or its metadata. | API/SQL contract test. |

## 3. Availability and reliability

| ID | Priority | Requirement / proposed target | Measurement method |
|---|---|---|---|
| NFR-010 | Should | Production critical ingestion and serving services shall target 99.9% monthly service availability, excluding approved maintenance only when defined in the service agreement. | Synthetic probes and service-level event calculation. |
| NFR-011 | Must | Local demonstrations shall expose explicit health checks and fail clearly when a required dependency is unavailable. | Stop dependency and assert degraded/failed health. |
| NFR-012 | Must | Retriable pipeline failures shall use bounded retries with backoff and a terminal failure state; retry exhaustion shall alert operators. | Fault-injection test. |
| NFR-013 | Must | Reprocessing a known input range shall be deterministic or shall document any non-deterministic component and its control. | Repeat-run comparison. |

## 4. Scalability and capacity

| ID | Priority | Requirement | Measurement method |
|---|---|---|---|
| NFR-020 | Must | Architecture shall separate logical scale targets from local execution limits and support horizontal scaling of stateless workers where the chosen runtime permits. | Architecture review and bounded scale test. |
| NFR-021 | Must | Every performance report shall state actual record/event volume, input rate, concurrency, duration, CPU, memory and storage footprint. | Benchmark artifact review. |
| NFR-022 | Must | Local default profiles shall be resource-bounded and services shall be startable by profile rather than requiring the entire stack simultaneously. | Compose/profile startup test and resource inspection. |
| NFR-023 | Should | Production capacity models shall include average, peak, burst, recovery/replay and data-growth scenarios. | Capacity model review. |

## 5. Resilience, maintainability and portability

| ID | Priority | Requirement | Measurement method |
|---|---|---|---|
| NFR-030 | Must | Infrastructure and local services shall be reproducible from version-controlled configuration and documented commands. | Clean-environment deployment rehearsal. |
| NFR-031 | Must | Application and pipeline components shall separate configuration from code and shall not contain committed secrets. | Secret scanning and repository review. |
| NFR-032 | Must | Schemas, APIs, transformation logic and infrastructure changes shall be version-controlled and reviewable. | Pull-request and repository audit. |
| NFR-033 | Should | Core processing components shall expose portable interfaces so the local implementation can be mapped to AWS services without changing business semantics. | Architecture and contract review. |
| NFR-034 | Must | Critical business transformations shall have unit and integration tests and documented ownership. | CI test and code ownership review. |

## 6. Usability and accessibility

| ID | Priority | Requirement | Measurement method |
|---|---|---|---|
| NFR-040 | Should | Operational dashboards shall distinguish healthy, degraded, failed and stale states using text as well as color. | Usability inspection. |
| NFR-041 | Must | Runbooks shall state prerequisites, commands, expected results, failure symptoms and recovery steps for supported workflows. | Runbook walkthrough by a reviewer other than the author. |
| NFR-042 | Should | Data product documentation shall define business terms and examples understandable to a business consumer. | Product owner review. |

## 7. Local versus production target declaration

| Dimension | Local portfolio demonstration | Production design target |
|---|---|---|
| Workload | Bounded synthetic dataset; baseline first | 100 million transactions/day scenario, with peak profile formally modeled |
| Streaming freshness | Proposed p95 ≤60 seconds | Proposed p95 ≤10 seconds at approved peak load |
| Availability | Best-effort local service with health checks | Proposed 99.9% monthly for critical services |
| Recovery | Demonstrated backup/restore on local storage | RTO/RPO approved per product and jurisdiction |
| Security | Synthetic data, local identities/secrets, controlled exposure | Enterprise IAM, KMS, network segmentation, centralized audit and approved identity federation |

No local result proves production target attainment. Any change to these proposed targets must be approved by the product/service owner and recorded in the NFR baseline.
