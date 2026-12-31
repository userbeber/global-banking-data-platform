## Summary

Describe the problem and the change. Link the relevant issue or decision record.

## Change classification

- [ ] Feature
- [ ] Bug fix
- [ ] Documentation
- [ ] Refactor
- [ ] Test-only
- [ ] Infrastructure / configuration

## Validation evidence

List the exact commands executed and their actual results. Do not check boxes without evidence.

- [ ] Relevant unit tests passed.
- [ ] Contract compatibility and schema evolution were reviewed.
- [ ] Data-quality and idempotency implications were reviewed.
- [ ] Security, privacy, secrets, and access-control implications were reviewed.
- [ ] Documentation and diagrams were updated.

Commands and results:

```text
<paste actual test commands and concise results>
```

## Data and operational impact

- Data products / domains affected:
- Source and target systems affected:
- Backfill, replay, or migration required:
- SLA / SLO / observability impact:

## Rollback plan

Describe how to revert the code safely and identify any data operations that require a separate recovery procedure.

## Reviewer checklist

- [ ] Scope is focused and the diff is understandable.
- [ ] No real banking data, credentials, or generated runtime artifacts are included.
- [ ] Tests are meaningful and reproducible.
- [ ] Required reviews and conversations are resolved.
