-- Report customer business keys that do not have exactly one current dimension version.
SELECT customer_id,
       SUM(CASE WHEN is_current THEN 1 ELSE 0 END) AS current_row_count
FROM analytics.dim_customer
GROUP BY customer_id
HAVING SUM(CASE WHEN is_current THEN 1 ELSE 0 END) <> 1;

-- Report account business keys that do not have exactly one current dimension version.
SELECT account_id,
       SUM(CASE WHEN is_current THEN 1 ELSE 0 END) AS current_row_count
FROM analytics.dim_account
GROUP BY account_id
HAVING SUM(CASE WHEN is_current THEN 1 ELSE 0 END) <> 1;

-- Report invalid current rows that have an end timestamp.
SELECT customer_sk, customer_id, valid_to
FROM analytics.dim_customer
WHERE is_current
  AND valid_to IS NOT NULL;
