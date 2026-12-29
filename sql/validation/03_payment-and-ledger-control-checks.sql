-- Find payment facts whose original amount or currency is inconsistent with the canonical payment.
SELECT fact.payment_id,
       fact.payment_amount AS fact_amount,
       payment.payment_amount AS canonical_amount,
       fact.currency_code AS fact_currency,
       payment.currency_code AS canonical_currency
FROM analytics.fact_payment AS fact
JOIN core.payment AS payment
    ON payment.payment_id = fact.payment_id
WHERE fact.payment_amount <> payment.payment_amount
   OR fact.currency_code <> payment.currency_code;

-- Find ledger journals whose total debits do not equal total credits by journal and currency.
SELECT journal.journal_id,
       line.currency_code,
       SUM(line.debit_amount) AS total_debits,
       SUM(line.credit_amount) AS total_credits
FROM finance.ledger_journal AS journal
JOIN finance.ledger_journal_line AS line
    ON line.journal_id = journal.journal_id
WHERE journal.journal_status = 'POSTED'
GROUP BY journal.journal_id, line.currency_code
HAVING SUM(line.debit_amount) <> SUM(line.credit_amount);

-- Find journals that have no journal lines even though they are marked as posted.
SELECT journal.journal_id,
       journal.source_journal_key
FROM finance.ledger_journal AS journal
LEFT JOIN finance.ledger_journal_line AS line
    ON line.journal_id = journal.journal_id
WHERE journal.journal_status = 'POSTED'
GROUP BY journal.journal_id, journal.source_journal_key
HAVING COUNT(line.journal_line_id) = 0;

-- Find converted payment facts that cross currencies but do not retain the FX-rate identity.
SELECT payment_fact_sk,
       payment_id,
       currency_code,
       reporting_currency_code
FROM analytics.fact_payment
WHERE reporting_amount IS NOT NULL
  AND reporting_currency_code IS NOT NULL
  AND currency_code <> reporting_currency_code
  AND fx_rate_id IS NULL;
