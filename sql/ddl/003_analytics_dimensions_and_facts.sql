-- Create a date dimension for consistent business-date slicing in analytical queries.
CREATE TABLE IF NOT EXISTS analytics.dim_date (
    -- Store the integer date key in YYYYMMDD form.
    date_key INTEGER PRIMARY KEY,
    -- Store the actual calendar date.
    calendar_date DATE NOT NULL UNIQUE,
    -- Store the calendar year number.
    year_number SMALLINT NOT NULL,
    -- Store the calendar month number from one through twelve.
    month_number SMALLINT NOT NULL CHECK (month_number BETWEEN 1 AND 12),
    -- Store the day of month number.
    day_of_month SMALLINT NOT NULL CHECK (day_of_month BETWEEN 1 AND 31),
    -- Store the ISO day of week number from one through seven.
    iso_day_of_week SMALLINT NOT NULL CHECK (iso_day_of_week BETWEEN 1 AND 7)
);

-- Create a currency dimension for analytical grouping by currency attributes.
CREATE TABLE IF NOT EXISTS analytics.dim_currency (
    -- Generate a dimension surrogate key.
    currency_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    -- Retain the business currency code.
    currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Store the governed currency name for reporting.
    currency_name VARCHAR(120) NOT NULL,
    -- Store the effective start time for this dimension version.
    valid_from TIMESTAMPTZ NOT NULL,
    -- Store the effective end time for this dimension version.
    valid_to TIMESTAMPTZ,
    -- Mark the current version of the currency dimension row.
    is_current BOOLEAN NOT NULL DEFAULT TRUE,
    -- Ensure the effective interval is valid.
    CONSTRAINT ck_dim_currency_dates CHECK (valid_to IS NULL OR valid_to > valid_from)
);

-- Allow only one current dimension row for each currency code.
CREATE UNIQUE INDEX IF NOT EXISTS ux_dim_currency_current
    ON analytics.dim_currency (currency_code)
    WHERE is_current;

-- Create a Type 2 customer dimension to retain selected customer attribute history.
CREATE TABLE IF NOT EXISTS analytics.dim_customer (
    -- Generate the customer dimension surrogate key.
    customer_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    -- Retain the canonical customer identifier as the dimension business key.
    customer_id UUID NOT NULL REFERENCES core.customer (customer_id),
    -- Store the customer segment that was valid for this dimension version.
    segment_code VARCHAR(40),
    -- Store the risk tier that was valid for this dimension version.
    risk_tier VARCHAR(30),
    -- Record the beginning of the version's business-valid interval.
    valid_from TIMESTAMPTZ NOT NULL,
    -- Record the end of the version's business-valid interval.
    valid_to TIMESTAMPTZ,
    -- Mark whether this is the currently active dimension version.
    is_current BOOLEAN NOT NULL DEFAULT TRUE,
    -- Ensure the effective interval is valid.
    CONSTRAINT ck_dim_customer_dates CHECK (valid_to IS NULL OR valid_to > valid_from)
);

-- Enforce at most one current customer dimension version per customer.
CREATE UNIQUE INDEX IF NOT EXISTS ux_dim_customer_current
    ON analytics.dim_customer (customer_id)
    WHERE is_current;

-- Create an account dimension for descriptive account analysis.
CREATE TABLE IF NOT EXISTS analytics.dim_account (
    -- Generate the account dimension surrogate key.
    account_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    -- Retain the canonical account identifier.
    account_id UUID NOT NULL REFERENCES core.account (account_id),
    -- Store the account product code at this dimension version.
    product_code VARCHAR(40) NOT NULL,
    -- Store the account's currency code.
    currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Store the legal entity responsible for this account.
    legal_entity_code VARCHAR(40) NOT NULL,
    -- Record when this descriptive account version became effective.
    valid_from TIMESTAMPTZ NOT NULL,
    -- Record when this descriptive account version ceased to be effective.
    valid_to TIMESTAMPTZ,
    -- Mark whether this is the currently active account dimension version.
    is_current BOOLEAN NOT NULL DEFAULT TRUE,
    -- Ensure the effective interval is valid.
    CONSTRAINT ck_dim_account_dates CHECK (valid_to IS NULL OR valid_to > valid_from)
);

-- Enforce at most one current account dimension version per account.
CREATE UNIQUE INDEX IF NOT EXISTS ux_dim_account_current
    ON analytics.dim_account (account_id)
    WHERE is_current;

-- Store one row per canonical payment in the payment fact table.
CREATE TABLE IF NOT EXISTS analytics.fact_payment (
    -- Generate the payment fact surrogate identifier.
    payment_fact_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    -- Retain the canonical payment identifier to prevent duplicate fact loading.
    payment_id UUID NOT NULL UNIQUE REFERENCES core.payment (payment_id),
    -- Link the payment to its business date dimension row.
    date_key INTEGER NOT NULL REFERENCES analytics.dim_date (date_key),
    -- Link the payment to the relevant customer dimension version when known.
    customer_sk BIGINT REFERENCES analytics.dim_customer (customer_sk),
    -- Link the payment to the relevant debit account dimension version.
    account_sk BIGINT NOT NULL REFERENCES analytics.dim_account (account_sk),
    -- Store the payment amount in its original transaction currency.
    payment_amount NUMERIC(20, 4) NOT NULL CHECK (payment_amount > 0),
    -- Identify the original transaction currency.
    currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Store an optional reporting-currency amount after governed conversion.
    reporting_amount NUMERIC(20, 4),
    -- Identify the reporting currency when a reporting amount has been calculated.
    reporting_currency_code CHAR(3) REFERENCES ref.currency (currency_code),
    -- Identify the exact FX-rate record used for the conversion, when applicable.
    fx_rate_id UUID REFERENCES ref.fx_rate (fx_rate_id),
    -- Require reporting amount and currency together, and FX provenance for cross-currency conversion.
    CONSTRAINT ck_fact_payment_reporting_currency CHECK (
        (reporting_amount IS NULL AND reporting_currency_code IS NULL AND fx_rate_id IS NULL)
        OR (reporting_amount IS NOT NULL AND reporting_currency_code IS NOT NULL
            AND (reporting_currency_code = currency_code OR fx_rate_id IS NOT NULL))
    )
);

-- Store one row per account, business date and declared balance type.
CREATE TABLE IF NOT EXISTS analytics.fact_account_daily_balance (
    -- Generate the daily balance fact surrogate identifier.
    balance_fact_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    -- Link the balance to the account dimension version.
    account_sk BIGINT NOT NULL REFERENCES analytics.dim_account (account_sk),
    -- Link the balance to its business date.
    date_key INTEGER NOT NULL REFERENCES analytics.dim_date (date_key),
    -- Identify the balance measure, such as closing or available balance.
    balance_type VARCHAR(40) NOT NULL,
    -- Store the balance amount in the account's original currency.
    balance_amount NUMERIC(20, 4) NOT NULL,
    -- Identify the balance currency.
    currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Prevent duplicate balances for the same account/date/type grain.
    CONSTRAINT uq_account_daily_balance_grain UNIQUE (account_sk, date_key, balance_type)
);

-- Store one row per ledger journal line for accounting analytics.
CREATE TABLE IF NOT EXISTS analytics.fact_ledger_line (
    -- Generate the ledger-line fact surrogate identifier.
    ledger_fact_sk BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    -- Retain the canonical ledger journal line identifier to prevent duplicate loads.
    journal_line_id UUID NOT NULL UNIQUE REFERENCES finance.ledger_journal_line (journal_line_id),
    -- Link the journal line to its accounting date.
    date_key INTEGER NOT NULL REFERENCES analytics.dim_date (date_key),
    -- Retain the legal entity for reporting slices.
    legal_entity_code VARCHAR(40) NOT NULL,
    -- Store the debit measure in the journal line's original currency.
    debit_amount NUMERIC(20, 4) NOT NULL,
    -- Store the credit measure in the journal line's original currency.
    credit_amount NUMERIC(20, 4) NOT NULL,
    -- Identify the currency used by the ledger line.
    currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code)
);

-- Add an index for date-oriented payment fact analysis.
CREATE INDEX IF NOT EXISTS ix_fact_payment_date
    ON analytics.fact_payment (date_key);

-- Add an index for date-oriented ledger fact analysis.
CREATE INDEX IF NOT EXISTS ix_fact_ledger_line_date
    ON analytics.fact_ledger_line (date_key);
