# 14 — Source Volume, Velocity and Capacity Estimates

## 1. Principles

Volume values in this document are planning assumptions, not measured facts. The project must store both the assumption and the evidence needed to replace it. Size infrastructure from measured payload distributions and peak patterns, not only daily record count.

## 2. Enterprise scenario scale

The fictional group scenario targets up to 50 million customers, 100 million accounts and 100 million transactions per day. This is an architectural scale scenario only. The laptop demonstration will use configurable sample sizes.

## 3. Example planning profile

| Source | Illustrative daily change volume | Peak factor assumption | Local demo default |
|---|---:|---:|---:|
| Core Banking | 25 million records/events | 5x average | 10,000 accounts; 50,000 postings |
| Payments | 100 million lifecycle events/transactions at enterprise peak profile | 8x average | 100,000 payment events |
| CRM | 500,000 changed customer/profile records | 3x average | 10,000 customers |
| Fraud | 100 million score/alert-decision events linked to payment activity | 8x average | 100,000 decisions; configurable alert rate |
| AML | 2 million monitoring signals/case changes | 4x average | 10,000 alerts/case events |
| Lending | 5 million application/facility/repayment changes | 4x average | 20,000 facilities and schedules |
| General Ledger | Close-window batch; highly variable | close-period burst | 100,000 journal lines |
| FX | Provider-dependent reference observations | rate-window burst | 10,000 deterministic observations |
| Reference Registry | Small, versioned changes | release-driven | 1,000 reference rows |

These numbers are deliberately illustrative and must not be summed blindly: “transaction”, “event”, “decision” and “changed record” are different grains and may represent the same business process.

## 4. Capacity calculation approach

For each source collect:

- average and peak records/second;
- average, p95 and maximum payload bytes;
- daily compressed and uncompressed bytes;
- retention and replay window;
- number of partitions/shards and concurrency;
- change rate versus full source size;
- late-arrival and retry multiplier;
- replication and backup overhead;
- expected Bronze/Silver/Gold expansion;
- index, metadata and small-file overhead.

A first-order raw daily storage estimate is:

`daily_raw_bytes = daily_records × average_payload_bytes`

A retained raw estimate is:

`retained_raw_bytes = daily_raw_bytes × retention_days × replication_factor`

This omits compression, metadata, file formats, indexes and derived layers; actual capacity planning must measure those separately.

## 5. Local resource boundary

The user's WSL environment previously reported approximately 7.8 GiB visible memory. Keep the default local profile small, start services in profiles, cap containers, avoid running all services together and include teardown commands. Large enterprise-scale data must be generated in bounded batches and cleaned up. No local benchmark may be extrapolated to production without a documented scaling model and representative test environment.
