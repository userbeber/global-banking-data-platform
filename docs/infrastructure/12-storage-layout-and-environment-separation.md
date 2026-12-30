# 12 — Storage Layout and Environment Separation

## Logical zones

Separate landing, bronze, silver, gold, quarantine and control metadata. Local SeaweedFS uses a single bucket with prefixes for the lab. AWS reference uses two buckets for landing and lakehouse; production may choose separate buckets, accounts or access boundaries based on policy.

## Environment separation

Development, test and production must have distinct identities, networks, storage, keys, policies, monitoring and data. Never promote a local secret or local volume into production.

## Naming

Use stable names based on environment, domain, product and dataset. Avoid personal identifiers, credentials and sensitive content in object names.
