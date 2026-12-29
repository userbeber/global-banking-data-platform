# 13 — Service Reporting and Continuous Review

## 1. Monthly service report

Every production-like service report should include:
- approved service tier and current owner;
- SLO target and observed SLI by region/product;
- availability and downtime with incident references;
- freshness, completeness, batch timeliness and correctness;
- error-budget consumption and burn-rate alerts;
- incidents, customer/consumer impact and communication quality;
- backup success and restore-test status;
- actual RTO/RPO evidence from exercises;
- capacity, cost and forecast risks;
- open corrective actions, owner and due date;
- approved SLO/SLA changes.

## 2. Service review forum

The Technical Service Owner chairs a monthly review with Data Product Owner, Platform Operations/SRE, relevant Data Owner, Security and Risk/Compliance representatives. High-risk or exhausted-budget services are escalated to the enterprise technology/risk governance forum.

## 3. Improvement loop

For each material breach: perform a blameless review, identify contributing technical and process factors, assign measurable actions, update runbooks/architecture/tests, and verify that the action reduces recurrence or impact.

## 4. Version control

Store service-level definitions in version control. Every change must include rationale, impact assessment, owner approval, effective date and consumer communication. Preserve historical target versions so reports remain interpretable.
