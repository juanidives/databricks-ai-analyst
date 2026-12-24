CREATE OR REFRESH MATERIALIZED VIEW ${gold_schema}.dim_customer (
  customer_id STRING COMMENT 'Customer record. Olist creates a new one for every order, so never count people with it',
  customer_unique_id STRING COMMENT 'The person. The same person keeps this value in every order',
  customer_state STRING COMMENT 'Brazilian state of the delivery address, two letters (SP is São Paulo)'
)
COMMENT 'One row per customer record, which means one row per order. Use customer_unique_id to count people.'
AS SELECT
  customer_id,
  customer_unique_id,
  customer_state
FROM ${silver_schema}.customers;
