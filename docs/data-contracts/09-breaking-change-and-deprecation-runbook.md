# 09 — Breaking-change and deprecation runbook

1. Open a change request with business reason, data impact and proposed effective date.
2. Classify the change as semantic, additive or breaking.
3. Identify all registered consumers and accountable owners.
4. Publish a candidate schema under a new major version or subject where required.
5. Run compatibility, producer, consumer, data-quality and security tests.
6. Publish migration guidance and synthetic before/after examples.
7. Operate a controlled coexistence window; do not silently change field meaning.
8. Monitor old-version traffic and consumer migration acknowledgements.
9. Obtain producer owner, consumer owner and governance approval for retirement.
10. Disable new publication on the old version, retain schema/audit metadata, and retire only after retention and replay obligations are satisfied.

Rollback means reverting producer deployment or routing to the last approved schema; do not mutate an already registered schema version in place.
