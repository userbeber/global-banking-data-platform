# 09 — Testing and Release Gates

## Unit tests

- Valid Stage 12 fixture passes schema validation.
- Invalid currency or amount is rejected by schema validation when represented in the schema.
- DuckDB transforms a synthetic payment event into one Silver row.
- Gold output groups totals by currency.
- Parquet readback reproduces the expected count and total.

## Integration tests

- Redpanda topic exists.
- Producer delivery callback succeeds.
- Consumer retrieves a message.
- S3 Bronze write succeeds.
- Silver and Gold Parquet upload succeeds.
- Manifest exists.
- Offset commit happens only after output persistence.

## Release gate

Do not publish the stage if unit tests, compileall, or the end-to-end demo fail. Generated `artifacts/` must remain ignored. Do not commit `.env`, service credentials or real banking data.
