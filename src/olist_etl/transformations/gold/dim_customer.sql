CREATE OR REFRESH MATERIALIZED VIEW ${gold_schema}.dim_customer (
  customer_id STRING COMMENT 'Customer record. Olist creates a new one for every order, so never count people with it. Masked outside the technical role' MASK ${access_schema}.mask_code,
  customer_unique_id STRING COMMENT 'The person. The same person keeps this value in every order. Masked outside the technical role' MASK ${access_schema}.mask_code,
  customer_state STRING COMMENT 'Brazilian state of the delivery address, two letters (SP is São Paulo)'
)
COMMENT 'One row per customer record, which means one row per order. Each person sees only the states they have access to.'
WITH ROW FILTER ${access_schema}.can_see_state ON (customer_state)
AS SELECT
  customer_id,
  customer_unique_id,
  customer_state
FROM ${silver_schema}.customers;
