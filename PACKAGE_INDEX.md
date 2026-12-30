# Stage 16 Package Index

| Path | Purpose |
|---|---|
| `src/global_banking_pipeline/` | Reusable Python modules for configuration, contract validation, S3 storage and DuckDB transformations |
| `scripts/pipeline/` | Topic preparation, producer, consumer pipeline, verification and demo runner |
| `tests/test_stage16_pipeline.py` | Contract and DuckDB transformation unit tests |
| `requirements-stage-16.txt` | Pinned dependencies compatible with the project Python 3.14 environment |
| `docs/data-pipeline-implementation/` | Implementation architecture, runbooks, controls and interview narrative |
| `docs/data-pipeline-implementation/pipeline-implementation-inventory.csv` | Executable pipeline component and control inventory |
| `docs/diagrams/` | Editable Stage 16 implementation diagrams |
| `docs/adr/0017-payment-event-ingestion-and-medallion-implementation.md` | Architecture Decision Record |
| `docs/roadmap/stage-15-package-index.md` | Preserved Stage 15 package index |
| `docs/roadmap/stage-16-acceptance-criteria.md` | Stage completion criteria |
| `README_STAGE_16.md` | Installation and end-to-end execution guide |

The pipeline uses synthetic payment events only. PostgreSQL schemas and data are not modified. The implementation is a local development proof of concept, not a production bank platform.
