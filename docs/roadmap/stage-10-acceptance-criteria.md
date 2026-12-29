# Stage 10 Acceptance Criteria

- [ ] Enterprise domain taxonomy and domain ownership are documented.
- [ ] Conceptual model describes core concepts and cardinalities.
- [ ] Logical model defines entities, keys, relationships and business constraints.
- [ ] Physical PostgreSQL reference DDL creates the documented schemas and tables.
- [ ] AWS S3/Iceberg/Glue mapping is distinguished from the local reference model.
- [ ] Every analytical fact has a declared grain and measure semantics.
- [ ] SCD Type 1/2/3 selection criteria and temporal interval semantics are documented.
- [ ] Party, Customer, Account and Account-Party relationship are not conflated.
- [ ] Currency, FX, ledger and reconciliation controls are documented.
- [ ] Bronze/Silver/Gold promotion gates are defined.
- [ ] Privacy classification and retention decision requirements are documented.
- [ ] Editable Mermaid diagrams are included.
- [ ] SQL DDL and validation queries are included and have been applied to PostgreSQL 16.
- [ ] Local tests use synthetic data only and do not claim production-scale performance.
- [ ] Model-to-requirement and model-to-product traceability is documented.
