# Contributing

## Development principles

- Keep all banking datasets synthetic.
- Explain code and configuration for beginner readers with comments wherever the file format supports comments.
- Add or update automated tests when behavior changes.
- Update architecture decisions and documentation when design choices change.
- Never commit credentials, access tokens, private keys, customer records, or local `.env` files.

## Branch and pull-request approach

Use short-lived branches such as `feature/customer-360-source-ingestion` or `fix/payment-schema-validation`. Open a pull request into the default branch, summarize the business and technical change, attach test evidence, and request review before merging.

The exact branch protections and CI checks will be configured in the GitHub workflow phase.
