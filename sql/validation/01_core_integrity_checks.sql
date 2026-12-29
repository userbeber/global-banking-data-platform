-- Find customers that have no corresponding party record; the foreign key should prevent this.
SELECT customer_id
FROM core.customer AS customer_record
LEFT JOIN core.party AS party_record
    ON party_record.party_id = customer_record.party_id
WHERE party_record.party_id IS NULL;

-- Find account-party relationships whose end time is not after their start time.
SELECT relationship_id
FROM core.account_party_relationship
WHERE valid_to IS NOT NULL
  AND valid_to <= valid_from;

-- Find payments whose supplied debit amount and currency context are incomplete.
SELECT payment_id, debit_amount, debit_currency_code, debit_fx_rate_id
FROM core.payment
WHERE (debit_amount IS NULL AND debit_currency_code IS NOT NULL)
   OR (debit_amount IS NOT NULL AND debit_currency_code IS NULL)
   OR (debit_currency_code IS NOT NULL
       AND debit_currency_code <> currency_code
       AND debit_fx_rate_id IS NULL);

-- Find duplicate current customer dimension rows; the partial unique index should prevent them.
SELECT customer_id, COUNT(*) AS current_row_count
FROM analytics.dim_customer
WHERE is_current
GROUP BY customer_id
HAVING COUNT(*) > 1;

-- Find overlapping Type 2 customer dimension intervals for the same customer.
SELECT first_version.customer_id,
       first_version.customer_sk AS first_customer_sk,
       second_version.customer_sk AS second_customer_sk
FROM analytics.dim_customer AS first_version
JOIN analytics.dim_customer AS second_version
    ON second_version.customer_id = first_version.customer_id
   AND second_version.customer_sk > first_version.customer_sk
   AND tstzrange(first_version.valid_from, first_version.valid_to, '[)')
       && tstzrange(second_version.valid_from, second_version.valid_to, '[)');
