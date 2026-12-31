# 11 — CI/CD Integration and Release Gates

The Stage 18 workflow runs `python -m unittest discover -s tests -v`. Adding `test_stage19_*.py` therefore expands the already-required `Python tests` job without changing its visible context name.

## Fast pull-request gate

- Full unittest suite, including Stage 19 modules.
- Python compile check.
- Stage 17 repository governance audit.
- Whitespace check.
- Existing infrastructure validation and dependency audit jobs.

## Optional local lanes

Service-backed integration and performance benchmarking are deliberate local commands, not required PR status checks. Do not add an always-on integration dependency on a local Docker daemon to hosted GitHub runners.

## Existing required contexts

- `Python tests`
- `Infrastructure validation`
- `Dependency audit`

The `Delivery artifact` job remains a main-push job and is not a required PR status check. Do not rename or remove these checks as part of Stage 19.
