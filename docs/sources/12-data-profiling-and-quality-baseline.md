# 12 — Data Profiling and Quality Baseline

## 1. Profiling objectives

Before onboarding, establish what the source actually contains, how its values behave and which defects could affect downstream decisions. Profiling must be read-only, bounded and approved by the source owner.

## 2. Core profiling dimensions

| Dimension | Example measurement | Example failure |
|---|---|---|
| Completeness | Required non-null / required total | Payment has no currency |
| Uniqueness | Distinct business keys / total records | Duplicate source event ID |
| Validity | Records satisfying domain rules / total | Invalid ISO currency code |
| Consistency | Records agreeing across related fields/systems | Posting debit/credit sign conflicts with indicator |
| Timeliness | Event-to-availability lag | Delayed payment status |
| Referential integrity | Child references with parent / child total | Account references missing customer-party link |
| Accuracy/reconciliation | Agreement with authoritative control totals | Extract total differs from source total |
| Distribution | Min/max, quantiles, cardinality, top values | Unexpected currency or country concentration |

A profile does not prove business accuracy. Accuracy requires an authoritative comparison, reconciliation or validated outcome label.

## 3. Minimum entity profiling

Profile primary keys, natural keys, null rates, duplicate rates, timestamp ranges, late-arrival distribution, update/delete patterns, enum frequencies, numerical precision, negative/zero values, outliers, orphan references, schema drift and sensitive-field presence.

## 4. Financial profiling rules

- Use fixed-precision decimal types for monetary values.
- Profile amount and currency together; never aggregate unlike currencies without an approved FX policy.
- Compare source control totals by legal entity, ledger, business date and currency.
- Distinguish booking date, value date, event timestamp and ingestion timestamp.
- Test reversal, correction, backdated and late journal scenarios.

## 5. Event profiling rules

- Measure duplicate event IDs, event-time skew, arrival lag, out-of-order percentage, replay volume, missing sequence values and dead-letter rate.
- Preserve source event ID and source event time.
- Test idempotent replay and late-arriving updates.
- Define whether ordering is per account, payment, customer or another aggregate key; do not claim global order unless the source provides it.

## 6. Baseline report template

For each source/entity, record: profile run ID, date/time, environment, source snapshot/watermark, sample method, sampled row count, full count if authorized, tool/version, field-level statistics, rule results, issue severity, owner, remediation, sign-off and limitations.

## 7. Sampling safeguards

Use synthetic data for portfolio execution. For a real environment, obtain approval before sampling; mask or tokenize sensitive fields; avoid full table scans on transactional systems; set query timeouts and row limits; schedule in low-impact windows; and stop when source load or latency exceeds approved guardrails.

## 8. Quality baseline acceptance

No source is production-ready until its critical fields, key constraints, financial reconciliations, late data, correction semantics and quality owners have been agreed. Thresholds must be tied to business impact; avoid arbitrary universal 99.9% rules.
