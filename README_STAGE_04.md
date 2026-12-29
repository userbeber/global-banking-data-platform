# Stage 4 — Define the Enterprise Data Products Needed

## Purpose

This package defines the data products required by the fictional Global Banking Group. It translates the business goals, KPIs/use cases, and stakeholder ownership model from Stages 1–3 into a governed portfolio of reusable data products.

The portfolio contains seven domain-aligned data products:

1. Global Customer 360
2. Global Payment Intelligence
3. Fraud Detection Intelligence
4. AML Investigation Intelligence
5. Credit Risk Intelligence
6. Global Financial Consolidation
7. Regulatory Reporting Data Product

These are logical product definitions, not claims that production pipelines or APIs already exist. Implementations, formal machine-readable contracts, physical schemas, and tested service-level objectives will be developed in later stages.

## Install into the existing repository

Extract this ZIP into a temporary directory, then copy its `docs/` directory into the repository's existing `docs/` directory and copy this README to the repository root. Example Ubuntu/WSL commands (adjust the Windows Downloads path if needed):

```bash
# Go to the existing project repository.
cd ~/projects/global-banking-data-platform

# Create a temporary directory for the extracted Stage 4 package.
mkdir -p /tmp/global-bank-stage-04

# Extract the downloaded ZIP archive into the temporary directory.
python3 -m zipfile -e /mnt/c/Users/USeR/Downloads/global-banking-data-platform-stage-04.zip /tmp/global-bank-stage-04

# Copy the Stage 4 documentation into the repository's existing docs directory.
cp -a /tmp/global-bank-stage-04/global-banking-data-platform-stage-04/docs/. docs/

# Copy the Stage 4 installation guide into the repository root.
cp /tmp/global-bank-stage-04/global-banking-data-platform-stage-04/README_STAGE_04.md .

# Remove the temporary extraction directory.
rm -rf /tmp/global-bank-stage-04

# List the installed data-product documentation.
find docs/data-products -maxdepth 1 -type f -print | sort

# Display the new and modified repository files.
git status --short
```

## Important design boundaries

- All data is synthetic. Never add real customer, account, card, payment, identity, or employee data.
- The bank's stated 100-million-transactions-per-day scale is an architectural target, not a workload to materialize on the development laptop.
- The local stack is not itself AWS. AWS service mappings and deployment evidence must be documented separately.
- Draft freshness/availability objectives in these product definitions are design hypotheses. They must be validated against baselines, risk appetite, operating costs, and approved business requirements before being treated as contractual SLOs.
- Stage 12 will formalize versioned data contracts and schema evolution. Stage 7 will establish the enterprise SLA/SLO/RTO/RPO framework. Stage 4 records product-level requirements to feed those stages.

## Validation and Git workflow

After extraction, inspect the files and stage them:

```bash
# Stage the Stage 4 installation guide.
git add README_STAGE_04.md

# Stage all Stage 4 data-product documentation.
git add docs/data-products/

# Stage the Stage 4 architecture decision record.
git add docs/adr/0005-data-product-operating-model.md

# Stage the Stage 4 acceptance criteria.
git add docs/roadmap/stage-04-acceptance-criteria.md

# Check staged files for whitespace errors.
git diff --cached --check

# Review the staged file summary.
git diff --cached --stat

# Review the staged file names and status.
git status --short --branch
```

Do not commit or push until the staged-file review is complete.
