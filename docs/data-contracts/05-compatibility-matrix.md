# 05 — Compatibility matrix

| Change | Backward | Forward | Default decision |
|---|---|---|---|
| Add optional field | Usually yes | Depends on unknown-field policy | Allow after tests |
| Add required field | Usually no | Often no | Major version |
| Remove optional field | Depends on consumers | Usually no | Major unless proven safe |
| Rename field | No | No | Major version |
| Widen accepted enum values | Usually yes | Depends on older enum handling | Test registry mode |
| Remove enum value | No for historical values | No | Major version |
| Change type | No | No | Major version |
| Change unit or meaning | Structurally may pass, semantically breaking | Structurally may pass, semantically breaking | Major version and migration |
| Change nullable to non-null | May reject old records | May reject new records | Major version |

Compatibility is a relationship between producer behavior, schema rules, serializers, registry mode and consumer implementation. Never infer it from a version number alone.
