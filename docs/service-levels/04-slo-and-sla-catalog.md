# 04 — SLO and SLA Catalog

## 1. Proposed internal SLO baselines

The following values are portfolio design proposals. They require business impact analysis, cost modelling, architecture validation and owner approval. They are not claims about a deployed service.

| Service | Proposed availability SLO | Freshness / completion objective | Measurement window |
|---|---:|---|---|
| Fraud Detection Intelligence | 99.9% during agreed service window | 95% of valid events queryable within 60 seconds in the local reference profile; production target to be approved | Monthly availability; rolling 30-day freshness |
| AML Investigation Intelligence | 99.9% during agreed service window | Monitoring events available within 5 minutes for the proposed reference profile; source screening/monitoring control remains authoritative | Monthly availability; rolling 30-day freshness |
| Payment Intelligence | 99.5% | Streaming view p95 within 2 minutes; reconciliation batch complete by defined operational cutoff | Monthly and per batch window |
| Customer 360 | 99.5% | Daily profile refresh complete by agreed regional business time; source freshness shown per attribute | Monthly and daily |
| Credit Risk Intelligence | 99.5% | Approved portfolio refresh complete before risk reporting cutoff | Monthly and per reporting cycle |
| Financial Consolidation | 99.5% during agreed close calendar | Close datasets reconciled and delivered by finance-approved milestones | Monthly and close calendar |
| Regulatory Reporting | 99.9% during approved submission preparation windows | Dataset and evidence package delivered before controlled internal deadline | Monthly plus each reporting cycle |

## 2. Proposed availability calculation

`Availability % = (eligible minutes - unavailable minutes) / eligible minutes × 100`.

For request-based SLIs, use successful eligible requests divided by all eligible requests. Do not mix a time-based denominator with a request-based numerator.

## 3. SLA formation checklist

An SLA must identify: provider, consumer, covered service, support window, SLI/SLO target, measurement source, reporting cadence, planned maintenance policy, consumer responsibilities, upstream dependency exclusions, incident communication, escalation, service credits or other remedies if applicable, dispute process, effective date and approvers.

## 4. Exclusion policy

Do not silently exclude incidents. Any exclusion must be defined in the approved SLA, supported by evidence, and applied consistently. Security incidents, cloud-provider events, operator mistakes and source outages should be reported even when contract terms treat their availability impact differently.

## 5. Approval status

All values in this document are `PROPOSED`. The Business Service Owner, Technical Service Owner, Platform Operations, Risk/Compliance and Legal/Procurement (where contractual) must approve the final SLA. Until then, describe them as design objectives only.
