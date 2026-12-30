# 10 — Product Publishing and Consumer Interfaces

## Interface options

| Interface | Suitable consumers | Contract/control expectations |
|---|---|---|
| Governed lakehouse table/view | Analysts, data science, BI, downstream pipelines | Catalogue entry, schema/version, row/column access, freshness and quality state |
| Semantic model | BI/reporting consumers | Approved measures/dimensions, currency and time semantics, certified release process |
| API/read model | Operational applications and approved services | API contract, authentication, authorization, rate limits, availability and audit logs |
| Feature interface | Approved fraud/credit model workflows | Point-in-time correctness, feature version, training/serving consistency and access control |
| Controlled file extract | Regulators/partners or approved legacy consumers | Encryption, manifest, checksum, delivery receipt, recipient authorization and retention |

## Publication states

`DRAFT -> VALIDATED -> CERTIFIED -> PUBLISHED -> DEPRECATED -> RETIRED`.

Only designated owners may certify a product. A pipeline run can succeed technically yet fail certification due to reconciliation or quality controls. Consumers must be able to see `as_of_time`, `published_at`, schema/product version and certification state.

## Consumer onboarding

Register consumer identity and purpose; approve minimum required attributes; agree schema and change notifications; define permitted query/API/export pattern; set rate/volume limits; document support and incident communication; and periodically recertify access.

## Change management

Use the Stage 12 compatibility policy for event contracts and an explicit product contract/version for Gold interfaces. Additive optional fields may be compatible only when consumer expectations and semantics remain stable. Rename, removal, meaning changes, type narrowing and grain changes are potentially breaking and require a migration plan.
