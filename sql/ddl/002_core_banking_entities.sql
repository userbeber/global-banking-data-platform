-- Store the canonical identity of a person or organization without embedding sensitive identity documents.
CREATE TABLE IF NOT EXISTS core.party (
    -- Generate the enterprise party identifier.
    party_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Identify the source application that supplied this party record.
    source_system VARCHAR(80) NOT NULL,
    -- Retain the source-specific party key for lineage and crosswalks.
    source_party_key VARCHAR(160) NOT NULL,
    -- Distinguish an individual from an organization.
    party_type VARCHAR(20) NOT NULL CHECK (party_type IN ('PERSON', 'ORGANIZATION')),
    -- Optionally identify the party's reference country.
    country_code CHAR(2) REFERENCES ref.country (country_code),
    -- Store the canonical operational status.
    party_status VARCHAR(30) NOT NULL,
    -- Record when the canonical party was first created.
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Ensure the source key is unique only within its source system.
    CONSTRAINT uq_party_source UNIQUE (source_system, source_party_key)
);

-- Represent a banking customer as a relationship role associated with a party.
CREATE TABLE IF NOT EXISTS core.customer (
    -- Generate the enterprise customer identifier.
    customer_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Link the customer role to one canonical party in this reference model.
    party_id UUID NOT NULL UNIQUE REFERENCES core.party (party_id),
    -- Record the date the customer relationship began.
    customer_since DATE,
    -- Store the governed customer segment code.
    segment_code VARCHAR(40),
    -- Store the current governed customer risk tier.
    risk_tier VARCHAR(30),
    -- Store the customer lifecycle status.
    lifecycle_status VARCHAR(30) NOT NULL,
    -- Record when the customer record was created.
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Record when the canonical customer record was last updated.
    updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Store tokenized customer identity references instead of raw identity-document values.
CREATE TABLE IF NOT EXISTS core.customer_identifier (
    -- Generate an identifier for the protected identity reference.
    identifier_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Link the protected identifier to its customer.
    customer_id UUID NOT NULL REFERENCES core.customer (customer_id),
    -- Identify the type of identifier, such as a tokenized national ID reference.
    identifier_type VARCHAR(40) NOT NULL,
    -- Identify the country that issued the identifier, where known.
    issuer_country_code CHAR(2) REFERENCES ref.country (country_code),
    -- Store only a protected token or keyed hash, never the raw identifier.
    identifier_token VARCHAR(200) NOT NULL,
    -- Record the start of the identifier's business-valid period.
    valid_from DATE,
    -- Record the end of the identifier's business-valid period.
    valid_to DATE,
    -- Ensure the token has a valid effective date range.
    CONSTRAINT ck_customer_identifier_dates CHECK (valid_to IS NULL OR valid_from IS NULL OR valid_to > valid_from),
    -- Prevent duplicate token/type combinations for the same issuer.
    CONSTRAINT uq_customer_identifier_token UNIQUE (identifier_type, issuer_country_code, identifier_token)
);

-- Store a bank account with a tokenized account reference and explicit currency.
CREATE TABLE IF NOT EXISTS core.account (
    -- Generate the enterprise account identifier.
    account_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Identify the system that owns the source account record.
    source_system VARCHAR(80) NOT NULL,
    -- Retain the source-specific account key for reconciliation.
    source_account_key VARCHAR(160) NOT NULL,
    -- Store a tokenized account number rather than a raw account number.
    account_number_token VARCHAR(200) NOT NULL,
    -- Identify the bank legal entity responsible for the account.
    legal_entity_code VARCHAR(40) NOT NULL,
    -- Identify the account denomination currency.
    currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Store the governed account product code.
    product_code VARCHAR(40) NOT NULL,
    -- Store the account lifecycle status.
    account_status VARCHAR(30) NOT NULL,
    -- Record the date the account was opened.
    opened_on DATE NOT NULL,
    -- Record the date the account was closed, when applicable.
    closed_on DATE,
    -- Ensure a closed account has a valid closing date.
    CONSTRAINT ck_account_close_date CHECK (closed_on IS NULL OR closed_on >= opened_on),
    -- Prevent source keys from colliding across source applications.
    CONSTRAINT uq_account_source UNIQUE (source_system, source_account_key)
);

-- Model the many-to-many relationship between accounts and parties with effective dates.
CREATE TABLE IF NOT EXISTS core.account_party_relationship (
    -- Generate a unique identifier for this account-party relationship version.
    relationship_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Identify the account participating in the relationship.
    account_id UUID NOT NULL REFERENCES core.account (account_id),
    -- Identify the person or organization participating in the relationship.
    party_id UUID NOT NULL REFERENCES core.party (party_id),
    -- Store the business role, such as owner, joint owner or authorized signer.
    relationship_role VARCHAR(40) NOT NULL,
    -- Record when this relationship became valid.
    valid_from TIMESTAMPTZ NOT NULL,
    -- Record when this relationship ceased to be valid, if it has ended.
    valid_to TIMESTAMPTZ,
    -- Ensure the effective interval is valid.
    CONSTRAINT ck_account_party_dates CHECK (valid_to IS NULL OR valid_to > valid_from),
    -- Prevent duplicate relationship versions with the same start time.
    CONSTRAINT uq_account_party_start UNIQUE (account_id, party_id, relationship_role, valid_from)
);

-- Store one canonical payment instruction per source payment identity.
CREATE TABLE IF NOT EXISTS core.payment (
    -- Generate the enterprise payment identifier.
    payment_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Identify the source payment application.
    source_system VARCHAR(80) NOT NULL,
    -- Retain the source payment key for reconciliation and replay.
    source_payment_key VARCHAR(160) NOT NULL,
    -- Store the source-scoped idempotency key when supplied by the source contract.
    idempotency_key VARCHAR(160),
    -- Link the initiating customer when that identity has been resolved.
    customer_id UUID REFERENCES core.customer (customer_id),
    -- Identify the debit account held in the canonical account model.
    debit_account_id UUID NOT NULL REFERENCES core.account (account_id),
    -- Store a protected beneficiary account reference where the beneficiary is external.
    beneficiary_account_token VARCHAR(200),
    -- Store the positive payment amount with fixed decimal precision.
    payment_amount NUMERIC(20, 4) NOT NULL CHECK (payment_amount > 0),
    -- Identify the currency in which the instructed payment amount is denominated.
    currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Store the amount debited from the customer's account when the source provides it.
    debit_amount NUMERIC(20, 4) CHECK (debit_amount IS NULL OR debit_amount > 0),
    -- Identify the account currency used for the debit amount when it is supplied.
    debit_currency_code CHAR(3) REFERENCES ref.currency (currency_code),
    -- Identify the FX-rate observation used when the debit and payment currencies differ.
    debit_fx_rate_id UUID REFERENCES ref.fx_rate (fx_rate_id),
    -- Store the latest canonical payment lifecycle status.
    payment_status VARCHAR(40) NOT NULL,
    -- Record when the payment was initiated by the source business process.
    initiated_at TIMESTAMPTZ NOT NULL,
    -- Record when this canonical payment record was ingested.
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Ensure one source payment identity maps to one canonical payment.
    CONSTRAINT uq_payment_source UNIQUE (source_system, source_payment_key),
    -- Ensure a non-null idempotency key is unique within its source system.
    CONSTRAINT uq_payment_idempotency UNIQUE (source_system, idempotency_key),
    -- Require debit amount and debit currency together, with an FX reference for cross-currency debits.
    CONSTRAINT ck_payment_debit_currency CHECK (
        (debit_amount IS NULL AND debit_currency_code IS NULL AND debit_fx_rate_id IS NULL)
        OR (debit_amount IS NOT NULL AND debit_currency_code IS NOT NULL
            AND (debit_currency_code = currency_code OR debit_fx_rate_id IS NOT NULL))
    )
);

-- Preserve each observed payment lifecycle event as a separate record.
CREATE TABLE IF NOT EXISTS core.payment_event (
    -- Generate a unique identifier for the canonical event record.
    payment_event_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Link the event to its canonical payment.
    payment_id UUID NOT NULL REFERENCES core.payment (payment_id),
    -- Identify the event-producing source system.
    source_system VARCHAR(80) NOT NULL,
    -- Retain the source event identifier for event-level deduplication.
    source_event_key VARCHAR(160) NOT NULL,
    -- Store the event type, such as initiated, accepted, settled or rejected.
    event_type VARCHAR(60) NOT NULL,
    -- Record when the event occurred according to the source system.
    event_at TIMESTAMPTZ NOT NULL,
    -- Record when the platform ingested the event.
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Retain an optional source sequence number when the source guarantees its meaning.
    source_sequence_number BIGINT,
    -- Retain bounded source evidence as JSON for lineage and controlled replay.
    source_payload JSONB NOT NULL DEFAULT '{}'::JSONB,
    -- Prevent the same source event from being ingested twice.
    CONSTRAINT uq_payment_event_source UNIQUE (source_system, source_event_key)
);

-- Add an index for retrieving payment events in event-time order.
CREATE INDEX IF NOT EXISTS ix_payment_event_payment_time
    ON core.payment_event (payment_id, event_at);

-- Store a loan or credit facility approved for a customer.
CREATE TABLE IF NOT EXISTS credit.loan_facility (
    -- Generate the enterprise facility identifier.
    facility_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Link the facility to its canonical customer.
    customer_id UUID NOT NULL REFERENCES core.customer (customer_id),
    -- Identify the source lending system.
    source_system VARCHAR(80) NOT NULL,
    -- Retain the source facility key for reconciliation.
    source_facility_key VARCHAR(160) NOT NULL,
    -- Store the approved facility limit in its stated currency.
    approved_limit NUMERIC(20, 4) NOT NULL CHECK (approved_limit >= 0),
    -- Identify the currency of the approved facility limit.
    currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Record the facility start date.
    start_date DATE NOT NULL,
    -- Record the facility maturity date when known.
    maturity_date DATE,
    -- Store the governed facility status.
    facility_status VARCHAR(30) NOT NULL,
    -- Ensure the maturity date does not precede the start date.
    CONSTRAINT ck_facility_dates CHECK (maturity_date IS NULL OR maturity_date >= start_date),
    -- Prevent duplicate source facility identities.
    CONSTRAINT uq_facility_source UNIQUE (source_system, source_facility_key)
);

-- Store fraud risk alerts generated by a rule or model.
CREATE TABLE IF NOT EXISTS risk.fraud_alert (
    -- Generate a unique fraud alert identifier.
    alert_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Link the alert to a payment when payment-level context exists.
    payment_id UUID REFERENCES core.payment (payment_id),
    -- Identify the fraud rule or model that generated the alert.
    rule_or_model_id VARCHAR(120) NOT NULL,
    -- Record the model version for reproducibility.
    model_version VARCHAR(80),
    -- Store a normalized risk score between zero and one when applicable.
    risk_score NUMERIC(8, 6) CHECK (risk_score BETWEEN 0 AND 1),
    -- Store the current investigation or disposition status.
    alert_status VARCHAR(40) NOT NULL,
    -- Record when the alert was created.
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Store the final disposition code when an investigation is completed.
    disposition_code VARCHAR(60),
    -- Store the confirmed-fraud outcome when a final label exists.
    is_confirmed_fraud BOOLEAN
);

-- Store a restricted AML investigation case without duplicating sensitive evidence here.
CREATE TABLE IF NOT EXISTS risk.aml_case (
    -- Generate a unique AML case identifier.
    case_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Store the governed case reference used by authorized investigators.
    case_reference VARCHAR(100) NOT NULL UNIQUE,
    -- Store the case type or scenario classification.
    case_type VARCHAR(60) NOT NULL,
    -- Store the current case lifecycle status.
    case_status VARCHAR(40) NOT NULL,
    -- Record the case opening timestamp.
    opened_at TIMESTAMPTZ NOT NULL,
    -- Record the case closure timestamp when closed.
    closed_at TIMESTAMPTZ,
    -- Declare the sensitivity classification for access enforcement.
    confidentiality_level VARCHAR(30) NOT NULL DEFAULT 'RESTRICTED',
    -- Ensure the closure time does not precede the opening time.
    CONSTRAINT ck_aml_case_dates CHECK (closed_at IS NULL OR closed_at >= opened_at)
);

-- Associate an AML case with a payment as one piece of investigation evidence.
CREATE TABLE IF NOT EXISTS risk.aml_case_payment (
    -- Generate a unique case-payment association identifier.
    case_payment_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Link the association to the AML case.
    case_id UUID NOT NULL REFERENCES risk.aml_case (case_id),
    -- Link the association to the relevant payment.
    payment_id UUID NOT NULL REFERENCES core.payment (payment_id),
    -- Record why the payment is associated with the case.
    evidence_role VARCHAR(60) NOT NULL,
    -- Prevent duplicate case/payment/evidence-role associations.
    CONSTRAINT uq_aml_case_payment UNIQUE (case_id, payment_id, evidence_role)
);

-- Store a general-ledger journal header from the authoritative finance source.
CREATE TABLE IF NOT EXISTS finance.ledger_journal (
    -- Generate the canonical journal identifier.
    journal_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Identify the source general-ledger system.
    source_system VARCHAR(80) NOT NULL,
    -- Retain the source journal identifier for reconciliation.
    source_journal_key VARCHAR(160) NOT NULL,
    -- Identify the bank legal entity that owns the journal.
    legal_entity_code VARCHAR(40) NOT NULL,
    -- Record the accounting date assigned under the ledger policy.
    accounting_date DATE NOT NULL,
    -- Identify the source or ingestion batch for auditability.
    batch_id VARCHAR(120) NOT NULL,
    -- Store the journal lifecycle status.
    journal_status VARCHAR(30) NOT NULL,
    -- Record when the journal was ingested into the reference model.
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Prevent duplicate source journal identities.
    CONSTRAINT uq_ledger_journal_source UNIQUE (source_system, source_journal_key)
);

-- Store the debit and credit lines belonging to each ledger journal.
CREATE TABLE IF NOT EXISTS finance.ledger_journal_line (
    -- Generate a unique ledger journal line identifier.
    journal_line_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Link the line to its journal header.
    journal_id UUID NOT NULL REFERENCES finance.ledger_journal (journal_id),
    -- Store the line number within its journal.
    line_number INTEGER NOT NULL CHECK (line_number > 0),
    -- Store the chart-of-accounts code for this line.
    account_code VARCHAR(80) NOT NULL,
    -- Store the debit amount using fixed decimal precision.
    debit_amount NUMERIC(20, 4) NOT NULL DEFAULT 0 CHECK (debit_amount >= 0),
    -- Store the credit amount using fixed decimal precision.
    credit_amount NUMERIC(20, 4) NOT NULL DEFAULT 0 CHECK (credit_amount >= 0),
    -- Identify the currency in which the journal line is recorded.
    currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Require exactly one side of the line to carry a positive amount in this simplified model.
    CONSTRAINT ck_ledger_line_one_side CHECK ((debit_amount > 0 AND credit_amount = 0) OR (credit_amount > 0 AND debit_amount = 0)),
    -- Prevent duplicate line numbers within the same journal.
    CONSTRAINT uq_ledger_journal_line UNIQUE (journal_id, line_number)
);

-- Add an index to retrieve journal headers by accounting date and legal entity.
CREATE INDEX IF NOT EXISTS ix_ledger_journal_date_entity
    ON finance.ledger_journal (accounting_date, legal_entity_code);
