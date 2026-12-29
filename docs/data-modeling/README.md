# Data Modeling Documentation

Read the Stage 10 documents in numerical order. Together they describe the domain boundaries, business concepts, canonical entities, physical implementation, analytical model and lifecycle controls.

The diagrams under `diagrams/data-models/` are editable Mermaid source. The PostgreSQL DDL under `sql/ddl/` is an executable local reference model, not the complete target lakehouse implementation.

## Modeling status vocabulary

- **Conceptual:** business concepts and their relationships, without implementation detail.
- **Logical:** entities, attributes, keys, cardinalities and business constraints, independent of a database vendor.
- **Physical:** actual schemas, types, indexes, constraints and storage-specific design.
- **Analytical:** dimensions, facts, measures and declared grain for BI or data products.
- **Target:** approved design direction not yet implemented in the local repository.
- **Local reference implementation:** executable SQL included in this portfolio.
