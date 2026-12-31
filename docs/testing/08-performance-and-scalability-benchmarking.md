# 08 — Performance and Scalability Benchmarking

## Benchmark method

The optional benchmark generates synthetic payment-event dictionaries, calls the real DuckDB transformation, writes Parquet only inside temporary directories, repeats the measurement and reports median runtime and approximate rows/second. It does not start Docker, connect to AWS, or set an acceptance threshold.

## Required report context

Record CPU model, RAM available to WSL2, Python/DuckDB versions, row count, repetitions, output row counts, median runtime and any memory or process failures. A result from this development laptop is not a bank production benchmark.

## Why no hard performance gate yet

A valid performance threshold needs a workload model, concurrency, event-size distribution, target SLI/SLO, hardware profile and measurement window approved by the relevant service owner. Until those exist, the script provides repeatable observations, not pass/fail compliance.

Run a modest workload first:

```bash
python scripts/testing/benchmark-payment-transform.py --rows 5000 --repetitions 3
```

## Recorded Stage 19 benchmark — 31 December 2026

### Environment

- Host operating system: Windows 11 Pro with Ubuntu on WSL2.
- CPU: AMD Ryzen 5 5600U with Radeon Graphics.
- Installed host RAM: 15.3 GB.
- WSL2 memory snapshot: 7.8 GiB total and 6.1 GiB available when inspected.
- Python: 3.14.4.
- DuckDB: 2.0.1.

The WSL2 memory figure is an environment snapshot taken during the
benchmark evidence review. It is not a measurement of peak benchmark
memory consumption.

### Workload and observed results

The benchmark used 5,000 synthetic payment-event dictionaries and
three repetitions. Each repetition called the actual
`build_parquet_outputs()` transformation and wrote its Parquet outputs
inside a temporary directory.

| Measurement | Observed result |
|---|---:|
| Synthetic input rows | 5,000 |
| Repetitions | 3 |
| Repetition 1 | 0.1442 seconds |
| Repetition 2 | 0.1205 seconds |
| Repetition 3 | 0.1265 seconds |
| Median runtime | 0.1265 seconds |
| Reported median throughput | 39,514.38 rows/second |
| Silver output row-count validation | Passed |

The benchmark generates the synthetic input before starting its timer.
The measured interval covers the DuckDB transformation and Parquet
output operation. It does not measure Kafka ingestion, object-store
network transfer, orchestration, concurrent workloads or full pipeline
latency.

### Interpretation and limitations

This is a bounded local development observation, not a production
performance result. No approved workload model, concurrency target,
event-size distribution, service SLO or production hardware profile
was supplied for this exercise.

No peak-memory measurement or production-scale stress test was
performed. The result must not be used as a bank production capacity
claim or an SLO compliance assertion.
