-- Insert a small fictional country reference set for local model validation.
INSERT INTO ref.country (country_code, country_name, region_code, is_active)
VALUES
    ('CM', 'Cameroon', 'AFRICA', TRUE),
    ('GB', 'United Kingdom', 'EUROPE', TRUE),
    ('US', 'United States', 'NORTH_AMERICA', TRUE)
ON CONFLICT (country_code) DO NOTHING;

-- Insert a small fictional currency reference set for local model validation.
INSERT INTO ref.currency (currency_code, currency_name, minor_units, is_active)
VALUES
    ('XAF', 'CFA Franc BEAC', 0, TRUE),
    ('EUR', 'Euro', 2, TRUE),
    ('USD', 'United States Dollar', 2, TRUE)
ON CONFLICT (currency_code) DO NOTHING;

-- Insert one synthetic USD-to-EUR FX observation with explicit provenance.
INSERT INTO ref.fx_rate (
    fx_rate_id,
    base_currency_code,
    quote_currency_code,
    rate_type,
    rate,
    source_provider,
    effective_at
)
VALUES (
    'aaaaaaaa-0000-4000-8000-000000000001',
    'USD',
    'EUR',
    'SYNTHETIC_SPOT',
    0.920000000000,
    'PORTFOLIO_SYNTHETIC_PROVIDER',
    '2026-12-29T12:00:00Z'
)
ON CONFLICT (fx_rate_id) DO NOTHING;

-- Insert one synthetic party without real personal information.
INSERT INTO core.party (
    party_id,
    source_system,
    source_party_key,
    party_type,
    country_code,
    party_status
)
VALUES (
    '11111111-1111-4111-8111-111111111111',
    'SYNTH_CORE',
    'SYNTH_PARTY_0001',
    'PERSON',
    'CM',
    'ACTIVE'
)
ON CONFLICT (party_id) DO NOTHING;

-- Insert one synthetic customer associated with the synthetic party.
INSERT INTO core.customer (
    customer_id,
    party_id,
    customer_since,
    segment_code,
    risk_tier,
    lifecycle_status
)
VALUES (
    '22222222-2222-4222-8222-222222222222',
    '11111111-1111-4111-8111-111111111111',
    DATE '2026-01-01',
    'RETAIL',
    'STANDARD',
    'ACTIVE'
)
ON CONFLICT (customer_id) DO NOTHING;

-- Insert a tokenized identity reference that is not a real identity number.
INSERT INTO core.customer_identifier (
    identifier_id,
    customer_id,
    identifier_type,
    issuer_country_code,
    identifier_token,
    valid_from
)
VALUES (
    '33333333-3333-4333-8333-333333333333',
    '22222222-2222-4222-8222-222222222222',
    'SYNTHETIC_ID_TOKEN',
    'CM',
    'PORTFOLIO_TOKEN_ONLY_0001',
    DATE '2026-01-01'
)
ON CONFLICT (identifier_id) DO NOTHING;

-- Insert a synthetic account with a protected example token.
INSERT INTO core.account (
    account_id,
    source_system,
    source_account_key,
    account_number_token,
    legal_entity_code,
    currency_code,
    product_code,
    account_status,
    opened_on
)
VALUES (
    '44444444-4444-4444-8444-444444444444',
    'SYNTH_CORE',
    'SYNTH_ACCOUNT_0001',
    'PORTFOLIO_ACCOUNT_TOKEN_0001',
    'BG-CM-001',
    'XAF',
    'CURRENT_ACCOUNT',
    'OPEN',
    DATE '2026-01-01'
)
ON CONFLICT (account_id) DO NOTHING;

-- Link the synthetic party to the account as its owner.
INSERT INTO core.account_party_relationship (
    relationship_id,
    account_id,
    party_id,
    relationship_role,
    valid_from
)
VALUES (
    '55555555-5555-4555-8555-555555555555',
    '44444444-4444-4444-8444-444444444444',
    '11111111-1111-4111-8111-111111111111',
    'OWNER',
    '2026-01-01T00:00:00Z'
)
ON CONFLICT (relationship_id) DO NOTHING;

-- Insert one synthetic payment in XAF with a matching debit-account currency.
INSERT INTO core.payment (
    payment_id,
    source_system,
    source_payment_key,
    idempotency_key,
    customer_id,
    debit_account_id,
    beneficiary_account_token,
    payment_amount,
    currency_code,
    debit_amount,
    debit_currency_code,
    payment_status,
    initiated_at
)
VALUES (
    '66666666-6666-4666-8666-666666666666',
    'SYNTH_PAYMENTS',
    'SYNTH_PAYMENT_0001',
    'SYNTH_IDEMPOTENCY_0001',
    '22222222-2222-4222-8222-222222222222',
    '44444444-4444-4444-8444-444444444444',
    'PORTFOLIO_BENEFICIARY_TOKEN_0001',
    25000.0000,
    'XAF',
    25000.0000,
    'XAF',
    'SETTLED',
    '2026-12-29T12:30:00Z'
)
ON CONFLICT (payment_id) DO NOTHING;

-- Insert one synthetic payment lifecycle event with separate event and ingestion times.
INSERT INTO core.payment_event (
    payment_event_id,
    payment_id,
    source_system,
    source_event_key,
    event_type,
    event_at,
    ingested_at,
    source_sequence_number,
    source_payload
)
VALUES (
    '77777777-7777-4777-8777-777777777777',
    '66666666-6666-4666-8666-666666666666',
    'SYNTH_PAYMENTS',
    'SYNTH_PAYMENT_EVENT_0001',
    'SETTLED',
    '2026-12-29T12:31:00Z',
    '2026-12-29T12:31:05Z',
    3,
    '{"fixture": true, "description": "synthetic portfolio event"}'::JSONB
)
ON CONFLICT (payment_event_id) DO NOTHING;

-- Insert a synthetic fraud alert linked to the payment.
INSERT INTO risk.fraud_alert (
    alert_id,
    payment_id,
    rule_or_model_id,
    model_version,
    risk_score,
    alert_status,
    created_at,
    disposition_code,
    is_confirmed_fraud
)
VALUES (
    '88888888-8888-4888-8888-888888888888',
    '66666666-6666-4666-8666-666666666666',
    'SYNTH_RULE_001',
    '0.1.0',
    0.120000,
    'CLOSED',
    '2026-12-29T12:32:00Z',
    'FALSE_POSITIVE',
    FALSE
)
ON CONFLICT (alert_id) DO NOTHING;

-- Insert one synthetic AML case for demonstrating a restricted investigation entity.
INSERT INTO risk.aml_case (
    case_id,
    case_reference,
    case_type,
    case_status,
    opened_at,
    confidentiality_level
)
VALUES (
    '99999999-9999-4999-8999-999999999999',
    'SYNTH_AML_CASE_0001',
    'SYNTHETIC_TRANSACTION_REVIEW',
    'OPEN',
    '2026-12-29T13:00:00Z',
    'RESTRICTED'
)
ON CONFLICT (case_id) DO NOTHING;

-- Associate the synthetic payment with the synthetic AML case as contextual evidence.
INSERT INTO risk.aml_case_payment (
    case_payment_id,
    case_id,
    payment_id,
    evidence_role
)
VALUES (
    'aaaaaaaa-1111-4111-8111-111111111111',
    '99999999-9999-4999-8999-999999999999',
    '66666666-6666-4666-8666-666666666666',
    'SYNTHETIC_CONTEXT'
)
ON CONFLICT (case_payment_id) DO NOTHING;

-- Insert one synthetic loan facility for the same customer.
INSERT INTO credit.loan_facility (
    facility_id,
    customer_id,
    source_system,
    source_facility_key,
    approved_limit,
    currency_code,
    start_date,
    maturity_date,
    facility_status
)
VALUES (
    'bbbbbbbb-1111-4111-8111-111111111111',
    '22222222-2222-4222-8222-222222222222',
    'SYNTH_LENDING',
    'SYNTH_FACILITY_0001',
    500000.0000,
    'XAF',
    DATE '2026-01-01',
    DATE '2027-12-31',
    'ACTIVE'
)
ON CONFLICT (facility_id) DO NOTHING;

-- Insert one synthetic, posted general-ledger journal header.
INSERT INTO finance.ledger_journal (
    journal_id,
    source_system,
    source_journal_key,
    legal_entity_code,
    accounting_date,
    batch_id,
    journal_status
)
VALUES (
    'cccccccc-1111-4111-8111-111111111111',
    'SYNTH_GL',
    'SYNTH_JOURNAL_0001',
    'BG-CM-001',
    DATE '2026-12-29',
    'SYNTH_BATCH_0001',
    'POSTED'
)
ON CONFLICT (journal_id) DO NOTHING;

-- Insert the debit side of the balanced synthetic journal.
INSERT INTO finance.ledger_journal_line (
    journal_line_id,
    journal_id,
    line_number,
    account_code,
    debit_amount,
    credit_amount,
    currency_code
)
VALUES (
    'dddddddd-1111-4111-8111-111111111111',
    'cccccccc-1111-4111-8111-111111111111',
    1,
    'SYNTH_CASH_ACCOUNT',
    25000.0000,
    0.0000,
    'XAF'
)
ON CONFLICT (journal_line_id) DO NOTHING;

-- Insert the credit side of the balanced synthetic journal.
INSERT INTO finance.ledger_journal_line (
    journal_line_id,
    journal_id,
    line_number,
    account_code,
    debit_amount,
    credit_amount,
    currency_code
)
VALUES (
    'eeeeeeee-1111-4111-8111-111111111111',
    'cccccccc-1111-4111-8111-111111111111',
    2,
    'SYNTH_CUSTOMER_LIABILITY',
    0.0000,
    25000.0000,
    'XAF'
)
ON CONFLICT (journal_line_id) DO NOTHING;

-- Insert the date dimension row needed by the synthetic facts.
INSERT INTO analytics.dim_date (
    date_key,
    calendar_date,
    year_number,
    month_number,
    day_of_month,
    iso_day_of_week
)
VALUES (
    20261229,
    DATE '2026-12-29',
    2026,
    12,
    29,
    2
)
ON CONFLICT (date_key) DO NOTHING;

-- Insert a current currency dimension row when it does not already exist.
INSERT INTO analytics.dim_currency (
    currency_code,
    currency_name,
    valid_from,
    is_current
)
SELECT currency.currency_code,
       currency.currency_name,
       '2026-01-01T00:00:00Z',
       TRUE
FROM ref.currency AS currency
WHERE currency.currency_code = 'XAF'
  AND NOT EXISTS (
      SELECT 1
      FROM analytics.dim_currency AS existing_currency
      WHERE existing_currency.currency_code = currency.currency_code
        AND existing_currency.is_current
  );

-- Insert a current customer dimension row when it does not already exist.
INSERT INTO analytics.dim_customer (
    customer_id,
    segment_code,
    risk_tier,
    valid_from,
    is_current
)
SELECT customer.customer_id,
       customer.segment_code,
       customer.risk_tier,
       '2026-01-01T00:00:00Z',
       TRUE
FROM core.customer AS customer
WHERE customer.customer_id = '22222222-2222-4222-8222-222222222222'
  AND NOT EXISTS (
      SELECT 1
      FROM analytics.dim_customer AS existing_customer
      WHERE existing_customer.customer_id = customer.customer_id
        AND existing_customer.is_current
  );

-- Insert a current account dimension row when it does not already exist.
INSERT INTO analytics.dim_account (
    account_id,
    product_code,
    currency_code,
    legal_entity_code,
    valid_from,
    is_current
)
SELECT account.account_id,
       account.product_code,
       account.currency_code,
       account.legal_entity_code,
       '2026-01-01T00:00:00Z',
       TRUE
FROM core.account AS account
WHERE account.account_id = '44444444-4444-4444-8444-444444444444'
  AND NOT EXISTS (
      SELECT 1
      FROM analytics.dim_account AS existing_account
      WHERE existing_account.account_id = account.account_id
        AND existing_account.is_current
  );

-- Insert one payment fact using the current customer and account dimension versions.
INSERT INTO analytics.fact_payment (
    payment_id,
    date_key,
    customer_sk,
    account_sk,
    payment_amount,
    currency_code
)
VALUES (
    '66666666-6666-4666-8666-666666666666',
    20261229,
    (SELECT customer_sk FROM analytics.dim_customer WHERE customer_id = '22222222-2222-4222-8222-222222222222' AND is_current),
    (SELECT account_sk FROM analytics.dim_account WHERE account_id = '44444444-4444-4444-8444-444444444444' AND is_current),
    25000.0000,
    'XAF'
)
ON CONFLICT (payment_id) DO NOTHING;

-- Insert one account daily closing-balance fact at the declared account/date/type grain.
INSERT INTO analytics.fact_account_daily_balance (
    account_sk,
    date_key,
    balance_type,
    balance_amount,
    currency_code
)
VALUES (
    (SELECT account_sk FROM analytics.dim_account WHERE account_id = '44444444-4444-4444-8444-444444444444' AND is_current),
    20261229,
    'SYNTHETIC_CLOSING_BALANCE',
    125000.0000,
    'XAF'
)
ON CONFLICT (account_sk, date_key, balance_type) DO NOTHING;

-- Insert fact rows for each of the two synthetic ledger journal lines.
INSERT INTO analytics.fact_ledger_line (
    journal_line_id,
    date_key,
    legal_entity_code,
    debit_amount,
    credit_amount,
    currency_code
)
SELECT line.journal_line_id,
       20261229,
       journal.legal_entity_code,
       line.debit_amount,
       line.credit_amount,
       line.currency_code
FROM finance.ledger_journal_line AS line
JOIN finance.ledger_journal AS journal
    ON journal.journal_id = line.journal_id
WHERE journal.source_journal_key = 'SYNTH_JOURNAL_0001'
ON CONFLICT (journal_line_id) DO NOTHING;
