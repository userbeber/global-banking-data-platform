-- Create the reference-data schema for shared country and currency codes.
CREATE SCHEMA IF NOT EXISTS ref;

-- Create the canonical banking-entity schema.
CREATE SCHEMA IF NOT EXISTS core;

-- Create the financial-crime risk schema.
CREATE SCHEMA IF NOT EXISTS risk;

-- Create the lending and credit schema.
CREATE SCHEMA IF NOT EXISTS credit;

-- Create the financial accounting schema.
CREATE SCHEMA IF NOT EXISTS finance;

-- Create the analytical dimensions and facts schema.
CREATE SCHEMA IF NOT EXISTS analytics;

-- Store the approved country reference list used by banking entities.
CREATE TABLE IF NOT EXISTS ref.country (
    -- Store the two-character country code as the stable reference key.
    country_code CHAR(2) PRIMARY KEY,
    -- Store the human-readable country name.
    country_name VARCHAR(120) NOT NULL,
    -- Store the enterprise region classification.
    region_code VARCHAR(30) NOT NULL,
    -- Indicate whether the code is available for new records.
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

-- Store currencies independently from countries because one country can use multiple currencies.
CREATE TABLE IF NOT EXISTS ref.currency (
    -- Store the three-character currency code as the primary key.
    currency_code CHAR(3) PRIMARY KEY,
    -- Store the human-readable currency name.
    currency_name VARCHAR(120) NOT NULL,
    -- Store the number of minor decimal units used by the currency.
    minor_units SMALLINT NOT NULL CHECK (minor_units BETWEEN 0 AND 4),
    -- Indicate whether the currency may be used for new records.
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

-- Store FX rates with source and effective-time provenance.
CREATE TABLE IF NOT EXISTS ref.fx_rate (
    -- Generate a stable identifier for this FX-rate observation.
    fx_rate_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    -- Identify the currency being converted from.
    base_currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Identify the currency being converted to.
    quote_currency_code CHAR(3) NOT NULL REFERENCES ref.currency (currency_code),
    -- Identify the rate convention, such as spot, closing or daily average.
    rate_type VARCHAR(40) NOT NULL,
    -- Store the positive conversion rate using fixed decimal precision.
    rate NUMERIC(24, 12) NOT NULL CHECK (rate > 0),
    -- Identify the approved provider or internal source.
    source_provider VARCHAR(100) NOT NULL,
    -- Record when the rate is effective in the business domain.
    effective_at TIMESTAMPTZ NOT NULL,
    -- Record when the platform ingested the rate.
    ingested_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    -- Prevent a currency from being converted to itself in this table.
    CONSTRAINT ck_fx_rate_distinct_currencies CHECK (base_currency_code <> quote_currency_code),
    -- Prevent duplicate provider observations for the same pair, type and effective instant.
    CONSTRAINT uq_fx_rate_observation UNIQUE (base_currency_code, quote_currency_code, rate_type, source_provider, effective_at)
);

-- Add an index for retrieving the latest effective rate for a currency pair and rate type.
CREATE INDEX IF NOT EXISTS ix_fx_rate_pair_effective
    ON ref.fx_rate (base_currency_code, quote_currency_code, rate_type, effective_at DESC);
