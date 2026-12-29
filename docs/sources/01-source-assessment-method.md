# 01 — Source Assessment Method

## 1. Objective

Assess each source's business purpose, ownership, data content, quality, scale, change behaviour, interface, security, operational dependency and readiness for onboarding.

## 2. Assessment dimensions

| Dimension | Questions | Evidence expected |
|---|---|---|
| Business criticality | Which decisions or processes depend on the source? | Business owner, process map, criticality tier |
| Ownership | Who approves access, definitions and changes? | System owner and data owner approval |
| Data content | Which entities, keys, measures and events exist? | Data dictionary, schema, sample synthetic records |
| Volume | Current and forecast rows, bytes and growth? | Profiled counts, export metadata, capacity estimate |
| Velocity | Batch frequency, event rate and burst profile? | Scheduler configuration, event metrics or test results |
| Variety | Tables, files, APIs, events, nested payloads? | Interface specification and schema samples |
| Veracity | Are values complete, valid, unique and consistent? | Profiling report and known issue list |
| Change behaviour | How are inserts, updates, deletes and corrections represented? | CDC logs, change feed, audit columns or snapshots |
| Integration | API, CDC, event stream, file, database read replica? | Technical interface and connectivity test |
| Security/privacy | What data is sensitive and where may it be processed? | Classification, legal/privacy assessment and access approval |
| Reliability | What availability, maintenance and recovery behaviour exists? | Source service objectives and incident history where available |
| Lineage | Can records be traced to source and version? | Stable identifiers, extraction metadata and lineage fields |

## 3. Readiness scoring

Score each dimension from 0 to 4:

- 0 — unknown or no evidence
- 1 — major gap; unsafe or not usable
- 2 — partial capability; remediation required
- 3 — acceptable with documented controls
- 4 — evidenced and approved

Suggested weighted score: business/ownership 15%, data content 15%, integration/change capture 15%, quality 15%, security/privacy 20%, operations/reliability 10%, volume/capacity 10%.

The weighted score is a prioritization aid, not an automatic production approval. A score cannot override a security, privacy, legal or ownership blocker.

## 4. Mandatory blockers

A source is **Blocked** if any of these apply:

- No accountable source owner or no permission to access the source.
- No lawful basis / approved purpose or unresolved data-residency restriction.
- Secrets, production credentials or real sensitive data are proposed for the public portfolio repository.
- No safe extraction method that protects source-system performance.
- No defined handling for deletes, corrections or late-arriving records where they affect downstream correctness.
- No stable key or documented alternative for required entity resolution.
- Critical financial fields lack precision, currency or effective-time semantics.

## 5. Evidence discipline

Record evidence location, reviewer, timestamp, environment, test method and outcome. Mark simulated portfolio evidence separately from production evidence. Do not state that a source is CDC-capable, API-available, compliant or highly available until that capability has been tested or formally attested.

## 6. Assessment outputs

Each assessment must produce: source profile, data inventory, interface decision, quality baseline, classification, volume/velocity estimate, risks, proposed ingestion pattern, target data products, owner approvals and a go/no-go decision.
